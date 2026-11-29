"""Optional OpenTimestamps command-line bridge for ERX phase manifests.

This module never puts OTS on the emergency call path. It exports an exact
canonical manifest to disk and delegates stamping/verification to the
official 'ots' executable installed by opentimestamps-client.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def _ots_binary() -> str:
    binary = shutil.which("ots")
    if not binary:
        raise SystemExit(
            "OpenTimestamps CLI 'ots' not found. Install the optional OTS extra "
            "or opentimestamps-client and retry."
        )
    return binary


def stamp(manifest: Path) -> int:
    if not manifest.is_file():
        raise SystemExit(f"Manifest does not exist: {manifest}")
    result = subprocess.run([_ots_binary(), "stamp", str(manifest)], check=False)
    return result.returncode


def verify(proof: Path) -> int:
    if not proof.is_file():
        raise SystemExit(f"Proof file does not exist: {proof}")
    result = subprocess.run([_ots_binary(), "verify", str(proof)], check=False)
    return result.returncode


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="erx-ots")
    sub = parser.add_subparsers(dest="command", required=True)
    p_stamp = sub.add_parser("stamp", help="submit a manifest commitment to OTS")
    p_stamp.add_argument("manifest", type=Path)
    p_verify = sub.add_parser("verify", help="verify an .ots proof independently")
    p_verify.add_argument("proof", type=Path)
    args = parser.parse_args(argv)
    return stamp(args.manifest) if args.command == "stamp" else verify(args.proof)


if __name__ == "__main__":
    raise SystemExit(main())
