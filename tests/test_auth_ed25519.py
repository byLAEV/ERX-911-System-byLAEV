import base64
import time
import unittest

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from erx_utxo.auth import Ed25519AuthorizationVerifier, canonical_claims


class Ed25519AuthorizationTests(unittest.TestCase):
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
            "issuer": "institution-A", "subject": "operator-17",
            "action": "911:OPERATOR_PROTOCOL", "resource": "call-42",
            "issued_at": now - 1, "expires_at": now + 120, "jti": "grant-unique-1",
        }
        claims.update(overrides)
        signature = self.private.sign(canonical_claims(claims))
        return {"issuer": "institution-A", "claims": claims,
                "signature": base64.b64encode(signature).decode("ascii")}

    def test_valid_signed_authorization(self):
        self.assertTrue(self.verifier.verify(
            self.token(), action="911:OPERATOR_PROTOCOL",
            subject="operator-17", resource="call-42"))

    def test_wrong_action_subject_or_resource_rejected(self):
        token = self.token()
        self.assertFalse(self.verifier.verify(token, action="911:CLOSE",
                                              subject="operator-17", resource="call-42"))
        self.assertFalse(self.verifier.verify(token, action="911:OPERATOR_PROTOCOL",
                                              subject="operator-18", resource="call-42"))
        self.assertFalse(self.verifier.verify(token, action="911:OPERATOR_PROTOCOL",
                                              subject="operator-17", resource="call-43"))

    def test_expired_or_tampered_grant_rejected(self):
        expired = self.token(expires_at=int(time.time()) - 1)
        self.assertFalse(self.verifier.verify(expired, action="911:OPERATOR_PROTOCOL",
                                              subject="operator-17", resource="call-42"))
        tampered = self.token()
        tampered["claims"]["resource"] = "other-call"
        self.assertFalse(self.verifier.verify(tampered, action="911:OPERATOR_PROTOCOL",
                                              subject="operator-17", resource="call-42"))

    def test_unknown_issuer_and_malformed_token_rejected(self):
        self.assertFalse(self.verifier.verify(
            {"issuer": "unknown", "claims": {}, "signature": "AA=="},
            action="x", subject="y", resource="z"))
        self.assertFalse(self.verifier.verify(None, action="x", subject="y", resource="z"))


if __name__ == "__main__":
    unittest.main()
