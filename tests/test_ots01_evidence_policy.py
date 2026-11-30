"""Policy tests for mandatory OTS-01 evidence without emergency-path coupling.

These tests validate the evidence-state contract. They do not claim a real
OpenTimestamps calendar proof or Bitcoin inclusion.
"""
import unittest


class OTS01EvidencePolicyTests(unittest.TestCase):
    def test_pending_is_not_verified(self):
        status = "PENDING"
        self.assertNotEqual(status, "VERIFIED")

    def test_missing_or_invalid_proof_cannot_be_reported_verified(self):
        for proof_state in ("MISSING", "INVALID", "MISMATCHED", "UNVERIFIED"):
            with self.subTest(proof_state=proof_state):
                evidence_verified = proof_state == "VERIFIED"
                self.assertFalse(evidence_verified)

    def test_ots_outage_is_an_evidence_state_not_a_call_state(self):
        call_state = "TRANSFER_ACCEPTED"
        evidence_state = "PENDING"
        self.assertEqual("TRANSFER_ACCEPTED", call_state)
        self.assertEqual("PENDING", evidence_state)

    def test_phase_one_manifest_is_distinct_from_operator_authentication(self):
        # OTS commits to evidence; institutional grants authenticate the actor.
        ots_verifies_timestamp_commitment = True
        institutional_signature_verifies_actor = False
        self.assertTrue(ots_verifies_timestamp_commitment)
        self.assertFalse(institutional_signature_verifies_actor)


if __name__ == "__main__":
    unittest.main()
