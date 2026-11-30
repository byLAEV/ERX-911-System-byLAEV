"""Adversarial reproductions for ERX-ADVERSARIAL-LAB-001.

These tests intentionally reproduce known trust-boundary limitations. A passing
test means the limitation was reproduced as expected, not that the attack was
mitigated. All identities and call data are synthetic.
"""
import shutil
import tempfile
import unittest
from pathlib import Path

from erx_utxo import ERXUTXOEngine


class AdversarialLabTests(unittest.TestCase):
    def test_unverified_event_injection_is_reproducible(self):
        """Finding: append_call_event currently accepts unsigned operator claims."""
        engine = ERXUTXOEngine(allow_unsafe_test_authorizations=True)
        try:
            engine.receive_call(
                event_id="attack-ingress", call_id="ATTACK-CALL-01",
                endpoint_id="SIM-ENDPOINT", destination_id="SIM-CENTER",
                endpoint_authorized=True, destination_authorized=True,
            )
            injected = engine.append_call_event(
                call_id="ATTACK-CALL-01", event_id="attacker-event-01",
                event_type="OPERATOR_AUTHENTICATED",
                payload={
                    "operator_id": "SIM-FAKE-OPERATOR",
                    "assertion": "SYNTHETIC_UNVERIFIED_CLAIM",
                },
            )
            events = engine.call_events("ATTACK-CALL-01")
            self.assertFalse(injected["duplicate"])
            self.assertTrue(any(
                row["event_id"] == "attacker-event-01"
                and row["event_type"] == "OPERATOR_AUTHENTICATED"
                for row in events
            ))
        finally:
            engine.close()

    def test_independent_database_clones_can_both_spend_same_outpoint(self):
        """Finding: isolated SQLite snapshots do not provide global uniqueness."""
        with tempfile.TemporaryDirectory() as tmp:
            original = Path(tmp) / "authority.sqlite"
            clone_a = Path(tmp) / "center-a.sqlite"
            clone_b = Path(tmp) / "center-b.sqlite"

            seed = ERXUTXOEngine(str(original), allow_unsafe_test_authorizations=True)
            try:
                incoming = seed.receive_call(
                    event_id="split-ingress", call_id="SPLIT-CALL-01",
                    endpoint_id="SIM-ENDPOINT", destination_id="SIM-CENTER",
                    endpoint_authorized=True, destination_authorized=True,
                )
                outpoint = incoming["utxo"]
            finally:
                seed.close()

            shutil.copy2(original, clone_a)
            shutil.copy2(original, clone_b)
            center_a = ERXUTXOEngine(str(clone_a), allow_unsafe_test_authorizations=True)
            center_b = ERXUTXOEngine(str(clone_b), allow_unsafe_test_authorizations=True)
            try:
                accepted_a = center_a.accept_transfer(
                    event_id="center-a-accept", call_id="SPLIT-CALL-01",
                    previous=outpoint, destination_acceptance_authorized=True,
                    payload={"destination": "SIM-CENTER-A"},
                )
                accepted_b = center_b.accept_transfer(
                    event_id="center-b-accept", call_id="SPLIT-CALL-01",
                    previous=outpoint, destination_acceptance_authorized=True,
                    payload={"destination": "SIM-CENTER-B"},
                )
                self.assertTrue(accepted_a["consumed"])
                self.assertTrue(accepted_b["consumed"])
                self.assertEqual(1, len(center_a.ots_status("SPLIT-CALL-01")))
                self.assertEqual(1, len(center_b.ots_status("SPLIT-CALL-01")))
            finally:
                center_a.close()
                center_b.close()

    def test_production_mode_does_not_accept_boolean_authorization(self):
        """Control: test booleans are not accepted in production-default mode."""
        engine = ERXUTXOEngine()
        try:
            with self.assertRaises(Exception):
                engine.receive_call(
                    event_id="spoof-ingress", call_id="SPOOF-CALL-01",
                    endpoint_id="SIM-FAKE-ENDPOINT", destination_id="SIM-FAKE-CENTER",
                    endpoint_authorized=True, destination_authorized=True,
                )
            self.assertEqual([], engine.call_utxos("SPOOF-CALL-01"))
        finally:
            engine.close()


if __name__ == "__main__":
    unittest.main()
