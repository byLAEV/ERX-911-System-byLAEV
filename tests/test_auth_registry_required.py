import base64
import sqlite3
import time
import unittest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from erx_utxo.auth import Ed25519AuthorizationVerifier, canonical_claims


class BrokenRegistry:
    def consume(self, *args, **kwargs):
        raise sqlite3.OperationalError("registry unavailable")


class MandatoryReplayRegistryTests(unittest.TestCase):
    def setUp(self):
        self.private = Ed25519PrivateKey.generate()
        public = self.private.public_key().public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw,
        )
        self.roots = {"institution-A": public}

    def test_verifier_refuses_missing_registry_by_default(self):
        with self.assertRaisesRegex(ValueError, "mandatory"):
            Ed25519AuthorizationVerifier(self.roots)

    def test_registry_outage_fails_closed(self):
        verifier = Ed25519AuthorizationVerifier(self.roots, replay_registry=BrokenRegistry())
        now = int(time.time())
        claims = {
            "issuer": "institution-A", "subject": "operator-A",
            "action": "911:OPERATOR_PROTOCOL", "resource": "call-A",
            "issued_at": now - 1, "expires_at": now + 60, "jti": "jti-outage",
        }
        token = {
            "issuer": "institution-A", "claims": claims,
            "signature": base64.b64encode(self.private.sign(canonical_claims(claims))).decode("ascii"),
        }
        self.assertFalse(verifier.verify(
            token, action="911:OPERATOR_PROTOCOL",
            subject="operator-A", resource="call-A",
        ))

    def test_unsafe_registry_bypass_requires_explicit_test_flag(self):
        verifier = Ed25519AuthorizationVerifier(
            self.roots, allow_unsafe_no_replay_registry=True
        )
        self.assertIsNone(verifier.replay_registry)


if __name__ == "__main__":
    unittest.main()
