import base64
import time
import unittest

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from erx_utxo import ERXUTXOEngine, TransitionError
from erx_utxo.auth import Ed25519AuthorizationVerifier, canonical_claims


class SignedGrantEngineIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.private = Ed25519PrivateKey.generate()
        public = self.private.public_key().public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw,
        )
        self.engine = ERXUTXOEngine(
            authorization_verifier=Ed25519AuthorizationVerifier({"911-authority": public}, allow_unsafe_no_replay_registry=True),
            allow_unsafe_test_authorizations=True,
        )

    def tearDown(self):
        self.engine.close()

    def grant(self, subject, action, resource, jti):
        now = int(time.time())
        claims = {
            "issuer": "911-authority", "subject": subject, "action": action,
            "resource": resource, "issued_at": now - 1,
            "expires_at": now + 180, "jti": jti,
        }
        signature = self.private.sign(canonical_claims(claims))
        return {"issuer": "911-authority", "claims": claims,
                "signature": base64.b64encode(signature).decode("ascii")}

    def test_engine_consumes_signed_scoped_grants_not_boolean_flags(self):
        incoming = self.engine.receive_call(
            event_id="signed-ingress", call_id="signed-call",
            endpoint_id="endpoint-911", destination_id="regional-center",
            endpoint_authorization=self.grant("endpoint-911", "911:INGRESS", "signed-call", "grant-1"),
            destination_authorization=self.grant("regional-center", "911:ROUTE", "signed-call", "grant-2"),
        )
        accepted = self.engine.accept_transfer(
            event_id="signed-accept", call_id="signed-call",
            previous=incoming["utxo"],
            destination_acceptance=self.grant("signed-call", "911:ACCEPT_TRANSFER",
                                               incoming["utxo"]["txid"], "grant-3"),
        )
        self.assertTrue(accepted["consumed"])
        self.assertEqual("TRANSFER_ACCEPTED", accepted["state"])

    def test_production_engine_rejects_verifier_without_persistent_jti(self):
        with self.assertRaisesRegex(ValueError, "test-only"):
            ERXUTXOEngine(
                authorization_verifier=Ed25519AuthorizationVerifier(
                    {"911-authority": self.private.public_key().public_bytes(
                        encoding=serialization.Encoding.Raw,
                        format=serialization.PublicFormat.Raw,
                    )},
                    allow_unsafe_no_replay_registry=True,
                )
            )

    def test_engine_rejects_wrong_scope_signed_grant(self):
        with self.assertRaises(TransitionError):
            self.engine.receive_call(
                event_id="wrong-scope", call_id="scope-call",
                endpoint_id="endpoint-911", destination_id="regional-center",
                endpoint_authorization=self.grant("endpoint-911", "911:ROUTE", "scope-call", "grant-4"),
                destination_authorization=self.grant("regional-center", "911:ROUTE", "scope-call", "grant-5"),
            )
        self.assertEqual([], self.engine.call_utxos("scope-call"))


if __name__ == "__main__":
    unittest.main()
