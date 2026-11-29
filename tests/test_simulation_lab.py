"""Acceptance tests for the reproducible ERX-911 synthetic laboratory."""
import tempfile
import threading
from pathlib import Path
import unittest
from erx_utxo import ERXUTXOEngine, TransitionError
from simulation.run_lab import run_scenario

class SimulationLabTests(unittest.TestCase):
    def test_complete_call_has_three_utxos_and_three_ots(self):
        result = run_scenario()
        self.assertEqual([1, 2, 3], result["phases"])
        self.assertEqual([1, 2, 3], result["ots_phases"])
        self.assertEqual([True, True, False], result["spent"])
        self.assertEqual(["PENDING"] * 3, result["ots_status"])
        self.assertFalse(result["ots_is_timestamped"])
        self.assertEqual("CONVERSATION_CLOSED", result["final_state"])

    def test_concurrent_consumption_has_one_winner_across_connections(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = str(Path(tmp) / "race.sqlite")
            first, second = ERXUTXOEngine(db, allow_unsafe_test_authorizations=True), ERXUTXOEngine(db, allow_unsafe_test_authorizations=True)
            try:
                incoming = first.receive_call(event_id="race-receive", call_id="RACE-CALL", endpoint_id="SIM-IN", destination_id="SIM-CENTER", endpoint_authorized=True, destination_authorized=True)
                barrier, outcomes, lock = threading.Barrier(2), [], threading.Lock()
                def attempt(engine, event_id):
                    barrier.wait()
                    try:
                        engine.accept_transfer(event_id=event_id, call_id="RACE-CALL", previous=incoming["utxo"], destination_acceptance_authorized=True)
                        value = "ACCEPTED"
                    except TransitionError:
                        value = "REJECTED"
                    with lock:
                        outcomes.append(value)
                threads = [threading.Thread(target=attempt, args=(first, "race-A")), threading.Thread(target=attempt, args=(second, "race-B"))]
                for thread in threads: thread.start()
                for thread in threads: thread.join(timeout=10)
                self.assertTrue(all(not thread.is_alive() for thread in threads))
                self.assertCountEqual(["ACCEPTED", "REJECTED"], outcomes)
                self.assertEqual(1, len(first.ots_status("RACE-CALL")))
            finally:
                first.close(); second.close()

    def test_ots_pending_does_not_block_call_progress(self):
        result = run_scenario()
        self.assertEqual("CONVERSATION_CLOSED", result["final_state"])
        self.assertEqual(["PENDING"] * 3, result["ots_status"])

if __name__ == "__main__":
    unittest.main()
