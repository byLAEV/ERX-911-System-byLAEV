import unittest
from pathlib import Path
import tempfile
from unittest.mock import patch
from erx_utxo.ots_cli import main, verify


class OTSExactManifestBindingTests(unittest.TestCase):
    def test_verify_requires_existing_exact_manifest_and_proof(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = Path(tmp) / "manifest.json"
            proof = Path(tmp) / "manifest.json.ots"
            manifest.write_text('{"call_id":"a"}', encoding="utf-8")
            proof.write_bytes(b"synthetic-proof")
            with patch("erx_utxo.ots_cli._ots_binary", return_value="/usr/bin/ots"), patch(
                "erx_utxo.ots_cli._run", return_value=0
            ) as run:
                self.assertEqual(0, verify(proof, manifest))
                command = run.call_args.args[0]
                self.assertEqual(["/usr/bin/ots", "verify", "-f", str(manifest.resolve()), str(proof.resolve())], command)

    def test_missing_proof_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = Path(tmp) / "manifest.json"
            manifest.write_text("{}", encoding="utf-8")
            with self.assertRaises(SystemExit):
                verify(Path(tmp) / "missing.ots", manifest)

    def test_stamp_api_command_invokes_direct_adapter(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = Path(tmp) / "manifest.json"
            manifest.write_text('{"synthetic":true}', encoding="utf-8")
            with patch(
                "erx_utxo.ots_api.stamp_manifest_via_calendars"
            ) as stamp_api:
                stamp_api.return_value.manifest_sha256 = "a" * 64
                stamp_api.return_value.proof_path = Path(tmp) / "manifest.json.ots"
                stamp_api.return_value.successful_calendars = ("https://calendar.example",)
                stamp_api.return_value.failed_calendars = ()
                self.assertEqual(
                    0,
                    main([
                        "stamp-api", str(manifest),
                        "--calendar", "https://calendar.example",
                        "--min-success", "1",
                        "--timeout", "10",
                    ]),
                )
                self.assertEqual(1, stamp_api.call_count)
                self.assertEqual(("https://calendar.example",), stamp_api.call_args.kwargs["calendars"])

    def test_upgrade_api_command_invokes_direct_get_adapter(self):
        from types import SimpleNamespace
        with tempfile.TemporaryDirectory() as tmp:
            proof = Path(tmp) / "proof.ots"
            proof.write_bytes(b"synthetic-proof")
            result = SimpleNamespace(
                fetched_responses=1,
                added_attestations=1,
                remaining_pending=1,
                bitcoin_attestations=1,
                failed_calendars=(),
                upgraded_proof_path=Path(tmp) / "proof.upgraded.ots",
            )
            with patch(
                "erx_utxo.ots_api.upgrade_proof_via_calendars",
                return_value=result,
            ) as upgrade_api:
                self.assertEqual(
                    0,
                    main([
                        "upgrade-api", str(proof),
                        "--rounds", "2",
                        "--timeout", "10",
                        "--allow-calendar", "https://calendar.example",
                    ]),
                )
                self.assertEqual(1, upgrade_api.call_count)
                self.assertEqual(2, upgrade_api.call_args.kwargs["max_rounds"])
                self.assertEqual(("https://calendar.example",), upgrade_api.call_args.kwargs["allowed_calendars"])


if __name__ == "__main__":
    unittest.main()
