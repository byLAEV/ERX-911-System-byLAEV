"""SEC-02 adversarial tests against the real ERXUTXOEngine.

All tests use synthetic calls and isolated SQLite files. These tests distinguish
single-authority atomicity from global uniqueness across independent authorities.
"""
import os
import tempfile
import threading
import unittest

from erx_utxo import ERXUTXOEngine, TransitionError


class SEC02AdversarialTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.tmp.name, "authority.sqlite")
        self.engine = ERXUTXOEngine(self.db)
        self.call_id = "SEC02-SYNTHETIC-CALL"
        self.incoming = self.engine.receive_call(
            event_id="sec02-receive",
            call_id=self.call_id,
            endpoint_id="synthetic-911-ingress",
            destination_id="synthetic-region",
            endpoint_authorized=True,
            destination_authorized=True,
            payload={"experiment": "SEC-02"},
        )

    def tearDown(self):
        self.engine.close()
        self.tmp.cleanup()

    def attempt_spend(self, engine, event_id, outpoint, results, barrier=None):
        if barrier:
            barrier.wait()
        try:
            results.append(("ACCEPTED", engine.accept_transfer(
                event_id=event_id,
                call_id=self.call_id,
                previous=outpoint,
                destination_acceptance_authorized=True,
                payload={"experiment": "SEC-02"},
            )))
        except TransitionError as exc:
            results.append(("REJECTED", str(exc)))

    def test_01_sequential_double_spend_is_rejected(self):
        outpoint = self.incoming["utxo"]
        self.engine.accept_transfer(
            event_id="sec02-spend-first", call_id=self.call_id,
            previous=outpoint, destination_acceptance_authorized=True,
        )
        with self.assertRaises(TransitionError):
            self.engine.accept_transfer(
                event_id="sec02-spend-second", call_id=self.call_id,
                previous=outpoint, destination_acceptance_authorized=True,
            )
        self.assertEqual(1, len(self.engine.ots_status(self.call_id)))

    def test_02_thirty_two_concurrent_spenders_one_shared_database(self):
        outpoint = self.incoming["utxo"]
        barrier = threading.Barrier(32)
        results = []
        threads = [
            threading.Thread(target=self.attempt_spend,
                args=(self.engine, f"sec02-race-{i}", outpoint, results, barrier))
            for i in range(32)
        ]
        for thread in threads: thread.start()
        for thread in threads: thread.join(timeout=10)
        self.assertTrue(all(not t.is_alive() for t in threads), "worker timeout")
        self.assertEqual(1, sum(x[0] == "ACCEPTED" for x in results))
        self.assertEqual(31, sum(x[0] == "REJECTED" for x in results))

    def test_03_same_event_same_request_is_idempotent(self):
        outpoint = self.incoming["utxo"]
        kwargs = dict(event_id="sec02-idempotent", call_id=self.call_id,
                      previous=outpoint, destination_acceptance_authorized=True,
                      payload={"experiment": "SEC-02"})
        first = self.engine.accept_transfer(**kwargs)
        second = self.engine.accept_transfer(**kwargs)
        self.assertEqual(first, second)
        self.assertEqual(1, len(self.engine.ots_status(self.call_id)))

    def test_04_same_event_id_with_changed_request_is_rejected(self):
        outpoint = self.incoming["utxo"]
        self.engine.accept_transfer(
            event_id="sec02-event-collision", call_id=self.call_id,
            previous=outpoint, destination_acceptance_authorized=True,
            payload={"destination": "region-A"},
        )
        with self.assertRaises(TransitionError):
            self.engine.accept_transfer(
                event_id="sec02-event-collision", call_id=self.call_id,
                previous=outpoint, destination_acceptance_authorized=True,
                payload={"destination": "region-B"},
            )

    def test_05_independent_authorities_can_accept_same_logical_utxo(self):
        """Expected boundary demonstration, not a passing security guarantee.

        Two independent databases initialized from the same logical state have
        no shared serialization/consensus. Both may accept the same outpoint.
        This test PASSES only when it reproduces that architectural limitation.
        """
        second_path = os.path.join(self.tmp.name, "authority-replica.sqlite")
        second = ERXUTXOEngine(second_path)
        try:
            replica_incoming = second.receive_call(
                event_id="sec02-receive",
                call_id=self.call_id,
                endpoint_id="synthetic-911-ingress",
                destination_id="synthetic-region",
                endpoint_authorized=True,
                destination_authorized=True,
                payload={"experiment": "SEC-02"},
            )
            self.assertEqual(self.incoming["utxo"], replica_incoming["utxo"])
            a = self.engine.accept_transfer(
                event_id="sec02-authority-A", call_id=self.call_id,
                previous=self.incoming["utxo"], destination_acceptance_authorized=True,
            )
            b = second.accept_transfer(
                event_id="sec02-authority-B", call_id=self.call_id,
                previous=replica_incoming["utxo"], destination_acceptance_authorized=True,
            )
            self.assertTrue(a["consumed"] and b["consumed"])
        finally:
            second.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
