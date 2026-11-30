import unittest
from pathlib import Path
import tempfile
from unittest.mock import patch
from erx_utxo.ots_cli import verify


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


if __name__ == "__main__":
    unittest.main()
