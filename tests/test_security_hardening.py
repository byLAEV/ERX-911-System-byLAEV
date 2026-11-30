import base64
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch, Mock

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from erx_utxo import ERXUTXOEngine, TransitionError
from erx_utxo.auth import Ed25519AuthorizationVerifier, canonical_claims
from erx_utxo import ots_cli


class EventProvenanceHardeningTests(unittest.TestCase):
    def setUp(self):
        self.private = Ed25519PrivateKey.generate()
        public = self.private.public_key().public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw,
        )
        self.engine = ERXUTXOEngine(
            authorization_verifier=Ed25519AuthorizationVerifier({"institution-A": public}, allow_unsafe_no_replay_registry=True),
            allow_unsafe_test_authorizations=True,
        )
        now = int(time.time())
        claims = {
            "issuer": "institution-A", "subject": "endpoint-A",
            "action": "911:INGRESS", "resource": "call-A",
            "issued_at": now - 1, "expires_at": now + 180, "jti": "ingress-A",
        }
        token = {"issuer": "institution-A", "claims": claims,
                 "signature": base64.b64encode(self.private.sign(canonical_claims(claims))).decode()}
        self.engine.receive_call(
            event_id="ingress-A", call_id="call-A", endpoint_id="endpoint-A",
            destination_id="center-A", endpoint_authorization=token,
            destination_authorization=self.grant("center-A", "911:ROUTE", "call-A", "route-A"),
        )

    def tearDown(self):
        self.engine.close()

    def grant(self, subject, action, resource, jti):
        now = int(time.time())
        claims = {"issuer": "institution-A", "subject": subject, "action": action,
                  "resource": resource, "issued_at": now - 1,
                  "expires_at": now + 180, "jti": jti}
        return {"issuer": "institution-A", "claims": claims,
                "signature": base64.b64encode(self.private.sign(canonical_claims(claims))).decode()}

    def test_unsigned_operator_claim_is_rejected_without_mutation(self):
        before = self.engine.call_events("call-A")
        with self.assertRaises(TransitionError):
            self.engine.append_call_event(
                call_id="call-A", event_id="fake-operator",
                event_type="OPERATOR_AUTHENTICATED",
                payload={"operator_id": "attacker"},
            )
        self.assertEqual(before, self.engine.call_events("call-A"))

    def test_unknown_event_type_fails_closed(self):
        before = self.engine.call_events("call-A")
        with self.assertRaises(TransitionError):
            self.engine.append_call_event(
                call_id="call-A", event_id="unknown-event",
                event_type="SOMEONE_CLAIMS_OPERATOR_AUTHENTICATED",
                payload={"operator_id": "attacker"},
            )
        self.assertEqual(before, self.engine.call_events("call-A"))

    def test_wrong_actor_scope_or_event_type_signature_is_rejected(self):
        token = self.grant("other-operator", "911:EVENT:OPERATOR_AUTHENTICATED",
                           "call-A", "wrong-actor")
        with self.assertRaises(TransitionError):
            self.engine.append_call_event(
                call_id="call-A", event_id="fake-operator-2",
                event_type="OPERATOR_AUTHENTICATED", actor_id="operator-A",
                event_authorization=token, payload={"operator_id": "operator-A"},
            )

    def test_signed_scoped_operator_event_is_accepted(self):
        token = self.grant("operator-A", "911:EVENT:OPERATOR_AUTHENTICATED",
                           "call-A", "operator-grant-A")
        result = self.engine.append_call_event(
            call_id="call-A", event_id="operator-event-A",
            event_type="OPERATOR_AUTHENTICATED", actor_id="operator-A",
            event_authorization=token, payload={"operator_id": "operator-A"},
        )
        self.assertFalse(result["duplicate"])
        self.assertEqual("OPERATOR_AUTHENTICATED",
                         self.engine.call_events("call-A")[-1]["event_type"])


class OTSExactManifestVerificationTests(unittest.TestCase):
    def test_verify_binds_proof_to_explicit_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            proof = Path(tmp) / "call.json.ots"
            manifest = Path(tmp) / "call.json"
            proof.write_bytes(b"synthetic-proof")
            manifest.write_bytes(b'{"call_id":"synthetic"}')
            completed = Mock(returncode=0)
            with patch.object(ots_cli, "_ots_binary", return_value="/usr/bin/ots"), \
                 patch.object(ots_cli.subprocess, "run", return_value=completed) as run:
                self.assertEqual(0, ots_cli.verify(proof, manifest))
            args = run.call_args.args[0]
            self.assertEqual(["/usr/bin/ots", "verify", "-f",
                              str(manifest.resolve()), str(proof.resolve())], args)

    def test_verify_rejects_missing_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            proof = Path(tmp) / "call.json.ots"
            proof.write_bytes(b"synthetic-proof")
            with self.assertRaises(SystemExit):
                ots_cli.verify(proof, Path(tmp) / "missing.json")

    def test_stamp_rejects_symlink_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            original = Path(tmp) / "original.json"
            link = Path(tmp) / "linked.json"
            original.write_text("{}", encoding="utf-8")
            link.symlink_to(original)
            with self.assertRaises(SystemExit):
                ots_cli.stamp(link)


if __name__ == "__main__":
    unittest.main()
