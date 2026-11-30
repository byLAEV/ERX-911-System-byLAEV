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


DEFAULT_CALENDARS = (
    "https://a.pool.opentimestamps.org",
    "https://b.pool.opentimestamps.org",
    "https://a.pool.eternitywall.com",
    "https://ots.btc.catallaxy.com",
)
DEFAULT_TIMEOUT_SECONDS = 12


class OTSCalendarSubmissionError(RuntimeError):
    """No acceptable calendar response was received; no proof was persisted."""


@dataclass(frozen=True)
class CalendarSubmissionResult:
    manifest_sha256: str
    proof_path: Path
    successful_calendars: tuple[str, ...]
    failed_calendars: tuple[str, ...]


def _load_ots_api():
    try:
        from opentimestamps.calendar import RemoteCalendar
        from opentimestamps.core.op import OpAppend, OpSHA256
        from opentimestamps.core.serialize import StreamSerializationContext
        from opentimestamps.core.timestamp import Timestamp
        from opentimestamps.timestamp import DetachedTimestampFile
    except ImportError as exc:  # pragma: no cover - exercised without optional extra
        raise RuntimeError(
            "Direct OTS API requires the optional 'ots' dependencies; "
            "install the project with pip install -e '.[ots]'."
        ) from exc
    return RemoteCalendar, OpAppend, OpSHA256, StreamSerializationContext, DetachedTimestampFile, Timestamp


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
    if not urls or len(urls) > 16 or any(not url.startswith("https://") for url in urls):
        raise ValueError("Between 1 and 16 HTTPS calendar URLs are required")
    if not 1 <= min_success <= len(urls):
        raise ValueError("min_success must be between 1 and the number of calendars")
    if timeout <= 0:
        raise ValueError("timeout must be positive")

    (
        RemoteCalendar,
        OpAppend,
        OpSHA256,
        StreamSerializationContext,
        DetachedTimestampFile,
        Timestamp,
    ) = _load_ots_api()
    factory = calendar_factory or RemoteCalendar
    proof_path = Path(proof_path) if proof_path else Path(str(manifest) + ".ots")
    if proof_path.exists() or proof_path.is_symlink():
        raise FileExistsError(f"Refusing to overwrite existing proof: {proof_path}")

    manifest_bytes = manifest.read_bytes()
    manifest_sha256 = hashlib.sha256(manifest_bytes).hexdigest()
    with manifest.open("rb") as source:
        detached = DetachedTimestampFile.from_fd(OpSHA256(), source)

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
    try:
        for future in as_completed(futures, timeout=timeout):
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
