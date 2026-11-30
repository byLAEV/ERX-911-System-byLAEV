"""Optional OpenTimestamps bridge with exact-file verification.

The emergency call path never waits for OTS. Verification must bind the proof
to the exact manifest file; verifying a detached .ots without its target is
not accepted by this wrapper.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

COMMAND_TIMEOUT_SECONDS = 120


def _ots_binary() -> str:
    binary = shutil.which("ots")
    if not binary:
        raise SystemExit(
            "OpenTimestamps CLI 'ots' not found. Install the optional OTS extra "
            "or opentimestamps-client and retry."
        )
    return binary


def _run(command: list[str]) -> int:
    try:
        result = subprocess.run(
            command, check=False, timeout=COMMAND_TIMEOUT_SECONDS,
            stdin=subprocess.DEVNULL,
        )
    except subprocess.TimeoutExpired:
        raise SystemExit(f"OpenTimestamps command timed out after {COMMAND_TIMEOUT_SECONDS}s")
    return result.returncode


def stamp(manifest: Path) -> int:
    if not manifest.is_file() or manifest.is_symlink():
        raise SystemExit("Manifest must be an existing regular, non-symlink file")
    return _run([_ots_binary(), "stamp", str(manifest.resolve())])


def verify(proof: Path, manifest: Path) -> int:
    if not proof.is_file() or proof.is_symlink():
        raise SystemExit("Proof must be an existing regular, non-symlink file")
    if not manifest.is_file() or manifest.is_symlink():
        raise SystemExit("Manifest must be an existing regular, non-symlink file")
    return _run([
        _ots_binary(), "verify", "-f", str(manifest.resolve()), str(proof.resolve())
    ])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="erx-ots")
    sub = parser.add_subparsers(dest="command", required=True)
    p_stamp = sub.add_parser("stamp", help="submit a manifest commitment to OTS")
    p_stamp.add_argument("manifest", type=Path)
    p_api = sub.add_parser("stamp-api", help="submit directly through the official OTS calendar API")
    p_api.add_argument("manifest", type=Path)
    p_api.add_argument("--calendar", action="append", dest="calendars",
                       help="HTTPS calendar URL; may be repeated")
    p_api.add_argument("--min-success", type=int, default=1)
    p_api.add_argument("--timeout", type=int, default=120)
    p_api.add_argument("--proof", type=Path, help="output .ots path; never overwrites")
    p_upgrade = sub.add_parser("upgrade-api", help="fetch pending attestations through the official OTS calendar API")
    p_upgrade.add_argument("proof", type=Path)
    p_upgrade.add_argument("--output", type=Path, help="new upgraded proof path; source is never modified")
    p_upgrade.add_argument("--rounds", type=int, default=3)
    p_upgrade.add_argument("--timeout", type=int, default=12)
    p_upgrade.add_argument("--allow-calendar", action="append", dest="allowed_calendars",
                           help="exact pending-attestation URI to trust; may be repeated")
    p_verify = sub.add_parser("verify", help="verify an .ots proof against its exact manifest")
    p_verify.add_argument("proof", type=Path)
    p_verify.add_argument("--manifest", required=True, type=Path,
                          help="exact original file that was stamped")
    args = parser.parse_args(argv)
    if args.command == "stamp":
        return stamp(args.manifest)
    if args.command == "stamp-api":
        from .ots_api import DEFAULT_CALENDARS, stamp_manifest_via_calendars
        result = stamp_manifest_via_calendars(
            args.manifest,
            calendars=args.calendars or DEFAULT_CALENDARS,
            min_success=args.min_success,
            timeout=args.timeout,
            proof_path=args.proof,
        )
        print("Direct OTS calendar submission complete")
        print("Manifest SHA256:", result.manifest_sha256)
        print("Proof:", result.proof_path)
        print("Successful calendars:", ", ".join(result.successful_calendars))
        print("Failed calendars:", ", ".join(result.failed_calendars) or "none")
        return 0
    if args.command == "upgrade-api":
        from .ots_api import upgrade_proof_via_calendars
        result = upgrade_proof_via_calendars(
            args.proof,
            output_path=args.output,
            max_rounds=args.rounds,
            timeout=args.timeout,
            allowed_calendars=args.allowed_calendars,
        )
        print("Fetched calendar responses:", result.fetched_responses)
        print("New attestations:", result.added_attestations)
        print("Pending calendar attestations remaining:", result.remaining_pending)
        print("Bitcoin block-header attestations:", result.bitcoin_attestations)
        print("Failed or untrusted calendars:", ", ".join(result.failed_calendars) or "none")
        if result.upgraded_proof_path is None and result.bitcoin_attestations:
            print("STATUS: BITCOIN-ATTESTED — no new upgrade required; original proof preserved")
        elif result.upgraded_proof_path is None:
            print("STATUS: PENDING — no new attestation; original proof preserved")
        else:
            print("Upgraded proof:", result.upgraded_proof_path)
        return 0
    return verify(args.proof, args.manifest)


if __name__ == "__main__":
    raise SystemExit(main())
