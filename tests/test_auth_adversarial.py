import base64
import time
import unittest

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from erx_utxo.auth import Ed25519AuthorizationVerifier, canonical_claims


class AuthorizationTokenAdversarialTests(unittest.TestCase):
    def setUp(self):
        self.private = Ed25519PrivateKey.generate()
        public = self.private.public_key().public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw,
        )
        self.verifier = Ed25519AuthorizationVerifier({"institution-A": public}, allow_unsafe_no_replay_registry=True)

    def token(self, **overrides):
        now = int(time.time())
        claims = {
            "issuer": "institution-A", "subject": "operator-A",
            "action": "911:OPERATOR_PROTOCOL", "resource": "call-A",
            "issued_at": now - 1, "expires_at": now + 60, "jti": "unique-token-A",
        }
        claims.update(overrides)
        signature = self.private.sign(canonical_claims(claims))
        return {"issuer": "institution-A", "claims": claims,
                "signature": base64.b64encode(signature).decode("ascii")}

    def verify(self, token):
        return self.verifier.verify(token, action="911:OPERATOR_PROTOCOL",
                                    subject="operator-A", resource="call-A")

    def test_valid_signed_grant_is_accepted(self):
        self.assertTrue(self.verify(self.token()))

    def test_boolean_issued_at_is_rejected_even_though_bool_is_an_int_subclass(self):
        self.assertFalse(self.verify(self.token(issued_at=True)))

    def test_boolean_expiry_is_rejected(self):
        self.assertFalse(self.verify(self.token(expires_at=True)))

    def test_expired_grant_is_rejected(self):
        now = int(time.time())
        self.assertFalse(self.verify(self.token(issued_at=now - 100, expires_at=now - 1)))

    def test_future_issued_grant_is_rejected(self):
        now = int(time.time())
        self.assertFalse(self.verify(self.token(issued_at=now + 600, expires_at=now + 900)))

    def test_tampered_claim_is_rejected(self):
        token = self.token()
        token["claims"]["resource"] = "other-call"
        self.assertFalse(self.verify(token))

    def test_signature_corruption_is_rejected(self):
        token = self.token()
        raw = bytearray(base64.b64decode(token["signature"]))
        raw[0] ^= 1
        token["signature"] = base64.b64encode(raw).decode("ascii")
        self.assertFalse(self.verify(token))

    def test_unknown_issuer_is_rejected(self):
        token = self.token()
        token["issuer"] = "unknown-institution"
        self.assertFalse(self.verify(token))


if __name__ == "__main__":
    unittest.main()
