"""Persistent, fail-closed JTI replay registry for ERX institutional grants.

A registry database must be shared by every process/centre that is expected to
share a replay domain. SQLite is suitable for a same-host/shared-filesystem
prototype, not a multi-host consensus system.

The optional external witness detects rollback of the SQLite database alone.
It must live outside the database backup/restore set. If both are rolled back,
use a remote append-only witness or a replicated consensus-backed registry.
"""
from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import tempfile
import time
from pathlib import Path
from typing import Any


class ReplayDetected(Exception):
    """A JTI was already consumed or the registry failed its integrity checks."""


def _canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


class SQLiteJTIReplayRegistry:
    """Atomic issuer/JTI consumption with optional out-of-database rollback witness."""

    def __init__(self, database: str, *, witness_file: str | None = None):
        self.database = str(database)
        self.witness_file = Path(witness_file).resolve() if witness_file else None
        if self.witness_file and self.witness_file == Path(self.database).resolve():
            raise ValueError("witness must be stored separately from registry database")
        Path(self.database).parent.mkdir(parents=True, exist_ok=True)
        if self.witness_file:
            self.witness_file.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.database, timeout=30, isolation_level=None)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA busy_timeout=30000")
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=FULL")
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS jti_registry_meta(
                singleton INTEGER PRIMARY KEY CHECK(singleton=1),
                sequence INTEGER NOT NULL,
                head_hash TEXT NOT NULL
            )
        """)
        self.db.execute("""
            INSERT OR IGNORE INTO jti_registry_meta(singleton, sequence, head_hash)
            VALUES(1, 0, ?)
        """, ("0" * 64,))
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS consumed_jtis(
                issuer TEXT NOT NULL,
                jti TEXT NOT NULL,
                claims_hash TEXT NOT NULL,
                consumed_at INTEGER NOT NULL,
                registry_sequence INTEGER NOT NULL UNIQUE,
                previous_hash TEXT NOT NULL,
                entry_hash TEXT NOT NULL,
                idempotency_key TEXT,
                PRIMARY KEY(issuer, jti)
            )
        """)
        columns = {row['name'] for row in self.db.execute('PRAGMA table_info(consumed_jtis)')}
        if 'idempotency_key' not in columns:
            self.db.execute('ALTER TABLE consumed_jtis ADD COLUMN idempotency_key TEXT')
        self._check_witness()

    def close(self) -> None:
        self.db.close()

    def _state(self) -> tuple[int, str]:
        row = self.db.execute(
            "SELECT sequence, head_hash FROM jti_registry_meta WHERE singleton=1"
        ).fetchone()
        return int(row["sequence"]), str(row["head_hash"])

    def _check_witness(self) -> None:
        if not self.witness_file:
            return
        seq, head = self._state()
        if not self.witness_file.exists():
            if seq != 0:
                raise ReplayDetected("rollback witness missing for non-empty JTI registry")
            self._write_witness(seq, head)
            return
        try:
            witness = json.loads(self.witness_file.read_text(encoding="utf-8"))
            wseq, whead = witness["sequence"], witness["head_hash"]
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise ReplayDetected("rollback witness is unreadable or malformed") from exc
        if type(wseq) is not int or not isinstance(whead, str):
            raise ReplayDetected("rollback witness fields are invalid")
        if wseq != seq or whead != head:
            raise ReplayDetected("JTI registry differs from external rollback witness")

    def _write_witness(self, sequence: int, head_hash: str) -> None:
        assert self.witness_file is not None
        payload = _canonical({"version": 1, "sequence": sequence, "head_hash": head_hash}) + b"\n"
        fd, tmp_name = tempfile.mkstemp(prefix=".jti-witness-", dir=str(self.witness_file.parent))
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(tmp_name, self.witness_file)
            dir_fd = os.open(str(self.witness_file.parent), os.O_RDONLY)
            try:
                os.fsync(dir_fd)
            finally:
                os.close(dir_fd)
        finally:
            if os.path.exists(tmp_name):
                os.unlink(tmp_name)

    def consume(self, issuer: str, jti: str, claims: dict, *, idempotency_key: str | None = None) -> bool:
        """Consume a grant once. Raises ReplayDetected on reuse or rollback."""
        if not isinstance(issuer, str) or not issuer or not isinstance(jti, str) or not jti:
            raise ReplayDetected("issuer and JTI must be non-empty strings")
        claims_hash = hashlib.sha256(_canonical(claims)).hexdigest()
        self.db.execute("BEGIN IMMEDIATE")
        try:
            # Re-check under the SQLite write lock: serializes independent processes.
            seq, head = self._state()
            if self.witness_file:
                if not self.witness_file.exists():
                    if seq != 0:
                        raise ReplayDetected("rollback witness missing")
                else:
                    try:
                        witness = json.loads(self.witness_file.read_text(encoding="utf-8"))
                    except (OSError, ValueError) as exc:
                        raise ReplayDetected("rollback witness unreadable") from exc
                    if witness.get("sequence") != seq or witness.get("head_hash") != head:
                        raise ReplayDetected("registry rollback or concurrent witness inconsistency")
            next_seq = seq + 1
            entry = {
                "issuer": issuer, "jti": jti, "claims_hash": claims_hash,
                "consumed_at": int(time.time()), "sequence": next_seq,
                "previous_hash": head,
            }
            entry_hash = hashlib.sha256(_canonical(entry)).hexdigest()
            existing = self.db.execute(
                'SELECT claims_hash,idempotency_key FROM consumed_jtis WHERE issuer=? AND jti=?',
                (issuer, jti),
            ).fetchone()
            if existing is not None:
                if existing['claims_hash'] == claims_hash and idempotency_key is not None and existing['idempotency_key'] == idempotency_key:
                    self.db.execute('ROLLBACK')
                    return True
                raise ReplayDetected('authorization JTI has already been consumed')
            self.db.execute('''
                INSERT INTO consumed_jtis(
                    issuer,jti,claims_hash,consumed_at,registry_sequence,previous_hash,entry_hash,idempotency_key
                ) VALUES(?,?,?,?,?,?,?,?)
            ''', (issuer, jti, claims_hash, entry['consumed_at'], next_seq, head, entry_hash, idempotency_key))
            self.db.execute(
                "UPDATE jti_registry_meta SET sequence=?, head_hash=? WHERE singleton=1",
                (next_seq, entry_hash),
            )
            self.db.execute("COMMIT")
        except Exception:
            if self.db.in_transaction:
                self.db.execute("ROLLBACK")
            raise
        # Commit first, then advance witness. A crash here fails closed on next use.
        if self.witness_file:
            self._write_witness(next_seq, entry_hash)
        return True
