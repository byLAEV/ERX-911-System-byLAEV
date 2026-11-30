"""Direct OpenTimestamps calendar API integration.

This module uses the official python-opentimestamps protocol objects and
RemoteCalendar HTTP client. It is deliberately separate from UTXO-01: callers
must enqueue this work after the authorization transaction has committed.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed, TimeoutError as FuturesTimeoutError
from dataclasses import dataclass
import hashlib
import os
from pathlib import Path
from typing import Callable, Sequence
from urllib.parse import urlsplit


DEFAULT_CALENDARS = (
    "https://a.pool.opentimestamps.org",
    "https://b.pool.opentimestamps.org",
    "https://a.pool.eternitywall.com",
    "https://ots.btc.catallaxy.com",
)
DEFAULT_TIMEOUT_SECONDS = 12
MAX_MANIFEST_BYTES = 16 * 1024 * 1024


class OTSCalendarSubmissionError(RuntimeError):
    """No acceptable calendar response was received; no proof was persisted."""


class OTSCalendarUpgradeError(RuntimeError):
    """The detached proof could not be safely upgraded."""


@dataclass(frozen=True)
class CalendarUpgradeResult:
    source_proof_path: Path
    upgraded_proof_path: Path | None
    fetched_responses: int
    added_attestations: int
    remaining_pending: int
    failed_calendars: tuple[str, ...]
    bitcoin_attestations: int


@dataclass(frozen=True)
class CalendarSubmissionResult:
    manifest_sha256: str
    proof_path: Path
    successful_calendars: tuple[str, ...]
    failed_calendars: tuple[str, ...]


def _load_ots_api():
    try:
        from opentimestamps.calendar import (
            DEFAULT_CALENDAR_WHITELIST,
            RemoteCalendar,
        )
        from opentimestamps.core.notary import (
            BitcoinBlockHeaderAttestation,
            PendingAttestation,
        )
        from opentimestamps.core.op import OpAppend, OpSHA256
        from opentimestamps.core.serialize import (
            StreamDeserializationContext,
            StreamSerializationContext,
        )
        from opentimestamps.core.timestamp import Timestamp
        from opentimestamps.timestamp import DetachedTimestampFile
    except ImportError as exc:  # pragma: no cover - exercised without optional extra
        raise RuntimeError(
            "Direct OTS API requires the optional 'ots' dependencies; "
            "install the project with pip install -e '.[ots]'."
        ) from exc
    return (
        RemoteCalendar,
        OpAppend,
        OpSHA256,
        StreamDeserializationContext,
        StreamSerializationContext,
        DetachedTimestampFile,
        Timestamp,
        PendingAttestation,
        BitcoinBlockHeaderAttestation,
        DEFAULT_CALENDAR_WHITELIST,
    )


def stamp_manifest_via_calendars(
    manifest: Path,
    *,
    calendars: Sequence[str] = DEFAULT_CALENDARS,
    min_success: int = 1,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
    proof_path: Path | None = None,
    calendar_factory: Callable | None = None,
) -> CalendarSubmissionResult:
    """Submit an opaque, nonce-protected commitment directly to OTS calendars.

    Only the commitment is sent to calendars, never the manifest bytes. The
    generated detached proof remains bound to the exact manifest file.
    """
    manifest = Path(manifest)
    if not manifest.is_file() or manifest.is_symlink():
        raise ValueError("Manifest must be an existing regular, non-symlink file")
    urls = tuple(dict.fromkeys(calendars))
    if not urls or len(urls) > 16:
        raise ValueError("Between 1 and 16 HTTPS calendar URLs are required")
    for url in urls:
        parsed = urlsplit(url)
        if (
            parsed.scheme != "https"
            or not parsed.hostname
            or parsed.username is not None
            or parsed.password is not None
            or parsed.query
            or parsed.fragment
        ):
            raise ValueError("Calendar URLs must be HTTPS origins/paths without credentials, query or fragment")
    if not 1 <= min_success <= len(urls):
        raise ValueError("min_success must be between 1 and the number of calendars")
    if timeout <= 0:
        raise ValueError("timeout must be positive")

    (
        RemoteCalendar,
        OpAppend,
        OpSHA256,
        StreamDeserializationContext,
        StreamSerializationContext,
        DetachedTimestampFile,
        Timestamp,
        PendingAttestation,
        BitcoinBlockHeaderAttestation,
        DEFAULT_CALENDAR_WHITELIST,
    ) = _load_ots_api()
    factory = calendar_factory or RemoteCalendar
    proof_path = Path(proof_path) if proof_path else Path(str(manifest) + ".ots")
    if proof_path.exists() or proof_path.is_symlink():
        raise FileExistsError(f"Refusing to overwrite existing proof: {proof_path}")

    if manifest.stat().st_size > MAX_MANIFEST_BYTES:
        raise ValueError(f"Manifest exceeds the {MAX_MANIFEST_BYTES}-byte safety limit")
    with manifest.open("rb") as source:
        detached = DetachedTimestampFile.from_fd(OpSHA256(), source)
    # Use the digest computed by the official OTS object itself. This binds the
    # reported digest to the exact bytes consumed by the proof constructor.
    manifest_sha256 = detached.file_digest.hex()

    # Follow the official client's privacy construction: append a fresh
    # 128-bit nonce, then hash again before contacting calendars.
    nonce_branch = detached.timestamp.ops.add(OpAppend(os.urandom(16)))
    commitment_branch = nonce_branch.ops.add(OpSHA256())
    commitment = commitment_branch.msg

    successful: list[str] = []
    failed: list[str] = []

    def submit_one(url):
        calendar = factory(url, user_agent="ERX-911-System-byLAEV/0.1")
        return calendar.submit(commitment, timeout=timeout)

    pool = ThreadPoolExecutor(max_workers=len(urls))
    futures = {pool.submit(submit_one, url): url for url in urls}
    processed = set()
    try:
        for future in as_completed(futures, timeout=timeout):
            processed.add(future)
            url = futures[future]
            try:
                calendar_timestamp = future.result()
                if not isinstance(calendar_timestamp, Timestamp):
                    raise TypeError("Calendar returned an invalid OTS timestamp object")
                commitment_branch.merge(calendar_timestamp)
                successful.append(url)
            except Exception:
                failed.append(url)
    except FuturesTimeoutError:
        pass
    finally:
        for future, url in futures.items():
            if future not in processed:
                if not future.done():
                    future.cancel()
                failed.append(url)
        # A slow calendar must not hold the caller indefinitely.
        pool.shutdown(wait=False, cancel_futures=True)

    if len(successful) < min_success:
        raise OTSCalendarSubmissionError(
            f"Calendar threshold not met: {len(successful)}/{min_success}; "
            "no detached proof was written."
        )

    proof_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with proof_path.open("xb") as target:
            context = StreamSerializationContext(target)
            detached.serialize(context)
            target.flush()
            os.fsync(target.fileno())
    except Exception:
        try:
            proof_path.unlink(missing_ok=True)
        except OSError:
            pass
        raise

    return CalendarSubmissionResult(
        manifest_sha256=manifest_sha256,
        proof_path=proof_path,
        successful_calendars=tuple(sorted(successful)),
        failed_calendars=tuple(sorted(set(failed))),
    )


def upgrade_proof_via_calendars(
    proof: Path,
    *,
    output_path: Path | None = None,
    max_rounds: int = 3,
    timeout: int = DEFAULT_TIMEOUT_SECONDS,
    allowed_calendars: Sequence[str] | None = None,
    calendar_factory: Callable | None = None,
) -> CalendarUpgradeResult:
    """Fetch pending attestations through the official OTS calendar GET API.

    Pending-attestation URIs from the proof are treated as untrusted input.
    By default they must match the library's official calendar whitelist;
    tests or controlled deployments may provide an exact URI allowlist.
    The original proof is never modified.
    """
    proof = Path(proof)
    if not proof.is_file() or proof.is_symlink():
        raise ValueError("Proof must be an existing regular, non-symlink file")
    if not 1 <= max_rounds <= 10:
        raise ValueError("max_rounds must be between 1 and 10")
    if timeout <= 0:
        raise ValueError("timeout must be positive")

    (
        RemoteCalendar,
        _OpAppend,
        _OpSHA256,
        StreamDeserializationContext,
        StreamSerializationContext,
        DetachedTimestampFile,
        Timestamp,
        PendingAttestation,
        BitcoinBlockHeaderAttestation,
        DEFAULT_CALENDAR_WHITELIST,
    ) = _load_ots_api()
    factory = calendar_factory or RemoteCalendar
    exact_allowlist = set(allowed_calendars or ())
    if allowed_calendars is not None and not exact_allowlist:
        raise ValueError("allowed_calendars cannot be empty")

    with proof.open("rb") as source:
        detached = DetachedTimestampFile.deserialize(
            StreamDeserializationContext(source)
        )

    def walk(timestamp):
        yield timestamp
        for child in tuple(timestamp.ops.values()):
            yield from walk(child)

    visited = set()
    failed = set()
    fetched = 0
    added = 0

    for _round in range(max_rounds):
        pending = []
        for node in walk(detached.timestamp):
            for attestation in tuple(node.attestations):
                if isinstance(attestation, PendingAttestation):
                    key = (attestation.uri, node.msg)
                    if key not in visited:
                        pending.append((node, attestation, key))
        if not pending:
            break

        round_added = 0
        for node, attestation, key in pending:
            visited.add(key)
            uri = attestation.uri
            parsed_uri = urlsplit(uri)
            secure_uri = (
                parsed_uri.scheme == "https"
                and bool(parsed_uri.hostname)
                and parsed_uri.username is None
                and parsed_uri.password is None
                and not parsed_uri.query
                and not parsed_uri.fragment
            )
            if allowed_calendars is not None:
                permitted = secure_uri and uri in exact_allowlist
            else:
                permitted = secure_uri and uri in DEFAULT_CALENDAR_WHITELIST
            if not permitted:
                failed.add(uri)
                continue
            try:
                calendar = factory(uri, user_agent="ERX-911-System-byLAEV/0.1")
                upgraded = calendar.get_timestamp(node.msg, timeout=timeout)
                if not isinstance(upgraded, Timestamp):
                    raise TypeError("Calendar returned an invalid OTS timestamp object")
                before_attestations = set(node.attestations)
                before_ops = len(node.ops)
                node.merge(upgraded)
                fetched += 1
                if set(node.attestations) != before_attestations or len(node.ops) != before_ops:
                    round_added += 1
                    added += 1
            except Exception:
                failed.add(uri)
        if round_added == 0:
            break

    remaining = sum(
        1
        for node in walk(detached.timestamp)
        for attestation in node.attestations
        if isinstance(attestation, PendingAttestation)
    )
    bitcoin_attestations = sum(
        1
        for node in walk(detached.timestamp)
        for attestation in node.attestations
        if isinstance(attestation, BitcoinBlockHeaderAttestation)
    )
    if added == 0:
        return CalendarUpgradeResult(
            source_proof_path=proof,
            upgraded_proof_path=None,
            fetched_responses=fetched,
            added_attestations=0,
            remaining_pending=remaining,
            failed_calendars=tuple(sorted(failed)),
            bitcoin_attestations=bitcoin_attestations,
        )

    target = Path(output_path) if output_path else proof.with_name(
        proof.name[:-4] + ".upgraded.ots" if proof.name.endswith(".ots") else proof.name + ".upgraded"
    )
    if target.exists() or target.is_symlink():
        raise FileExistsError(f"Refusing to overwrite upgraded proof: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        with target.open("xb") as destination:
            detached.serialize(StreamSerializationContext(destination))
            destination.flush()
            os.fsync(destination.fileno())
    except Exception as exc:
        try:
            target.unlink(missing_ok=True)
        except OSError:
            pass
        raise OTSCalendarUpgradeError("Could not persist upgraded OTS proof") from exc

    return CalendarUpgradeResult(
        source_proof_path=proof,
        upgraded_proof_path=target,
        fetched_responses=fetched,
        added_attestations=added,
        remaining_pending=remaining,
        failed_calendars=tuple(sorted(failed)),
        bitcoin_attestations=bitcoin_attestations,
    )
