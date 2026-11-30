#!/usr/bin/env python3
"""Verify SHA256SUMS files in security evidence case directories."""
from __future__ import annotations
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "security" / "evidence"

def verify_manifest(manifest: Path) -> list[str]:
    errors: list[str] = []
    base = manifest.parent
    try:
        lines = manifest.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        return [f"{manifest}: cannot read manifest: {exc}"]
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        # sha256sum format: <64 hex chars><two spaces><relative path>
        if len(line) < 67 or line[64:66] != "  ":
            errors.append(f"{manifest}:{number}: malformed SHA-256 line")
            continue
        expected, rel = line[:64].lower(), line[66:]
        if any(c not in "0123456789abcdef" for c in expected):
            errors.append(f"{manifest}:{number}: invalid digest")
            continue
        target = (base / rel).resolve()
        if not target.is_relative_to(base.resolve()):
            errors.append(f"{manifest}:{number}: path escapes evidence directory")
            continue
        if target == manifest.resolve():
            errors.append(f"{manifest}:{number}: manifest must not hash itself")
            continue
        if not target.is_file():
            errors.append(f"{manifest}:{number}: missing artifact {rel}")
            continue
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual != expected:
            errors.append(f"{manifest}:{number}: digest mismatch for {rel}")
    return errors

def main() -> int:
    manifests = sorted(EVIDENCE.glob("*/SHA256SUMS"))
    errors = [error for manifest in manifests for error in verify_manifest(manifest)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Security evidence manifests verified: {len(manifests)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
