import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class SecurityRegisterTests(unittest.TestCase):
    def test_policy_and_register_exist(self):
        self.assertTrue((ROOT / "docs/security/ERX-SECURITY-001-POLICY.md").is_file())
        register = (ROOT / "security/ATTACK-REGISTER.md").read_text(encoding="utf-8")
        self.assertIn("NO_CASE_RECORDED", register)
        self.assertIn("no reproduced vulnerabilities", register)

    def test_case_template_preserves_original_evidence(self):
        template = (ROOT / "security/ATTACK-CASE-TEMPLATE.md").read_text(encoding="utf-8")
        self.assertIn("Original evidence (preserve unchanged)", template)
        self.assertIn("Regression verification", template)
        self.assertIn("Append-only history", template)

    def test_evidence_manifest_verifier_runs(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/verify_security_evidence.py")],
            cwd=ROOT, text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

if __name__ == "__main__":
    unittest.main()
