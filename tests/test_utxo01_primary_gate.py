"""UTXO-01 is the primary transfer gate; OTS and later stages are non-blocking."""
import unittest

from erx_utxo import ERXUTXOEngine, TransitionError


class UTXO01PrimaryGateTests(unittest.TestCase):
    def test_utxo01_transfer_does_not_require_utxo02_or_utxo03(self):
        engine = ERXUTXOEngine(allow_unsafe_test_authorizations=True)
        try:
            incoming = engine.receive_call(
                event_id="primary-ingress", call_id="primary-call",
                endpoint_id="authorized-test-ingress",
                destination_id="authorized-test-center",
                endpoint_authorized=True, destination_authorized=True,
            )
            accepted = engine.accept_transfer(
                event_id="primary-transfer-accepted", call_id="primary-call",
                previous=incoming["utxo"],
                destination_acceptance_authorized=True,
                payload={"route_id": "test-route"},
            )
            self.assertTrue(accepted["consumed"])
            self.assertEqual([1], [row["phase"] for row in engine.call_utxos("primary-call")])
            self.assertEqual([1], [row["phase"] for row in engine.ots_status("primary-call")])
            self.assertEqual("PENDING", engine.ots_status("primary-call")[0]["status"])
        finally:
            engine.close()

    def test_failed_primary_authorization_creates_no_transfer_or_ots(self):
        engine = ERXUTXOEngine()
        try:
            with self.assertRaises(TransitionError):
                engine.receive_call(
                    event_id="forged-ingress", call_id="forged-call",
                    endpoint_id="spoofed-ingress", destination_id="untrusted-center",
                    endpoint_authorized=True, destination_authorized=True,
                )
            self.assertEqual([], engine.call_utxos("forged-call"))
            self.assertEqual([], engine.ots_status("forged-call"))
        finally:
            engine.close()


if __name__ == "__main__":
    unittest.main()
