"""ERX-911 three-phase UTXO reference prototype.

UTXO authorizes single-use operational transitions. OTS commitments are queued
only after their phase event is durable; no OTS network operation is on the
emergency path. Institutional credential verification is injected separately
and is represented by explicit booleans only in this non-production prototype.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
import threading
import time
import uuid
from contextlib import contextmanager
from typing import Any

PHASES = {
    1: "INCOMING_911_TRANSFER",
    2: "OPERATOR_INITIAL_PROTOCOL_COMPLETED",
    3: "CONVERSATION_CLOSED",
}


class TransitionError(Exception):
    """A transition failed authorization, ordering, replay or UTXO validation."""


def canonical_json(value: Any) -> bytes:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical_json(value)).hexdigest()


class ERXUTXOEngine:
    """Single-authority SQLite prototype of ERX's UTXO state transitions."""

    def __init__(self, database: str = ":memory:"):
        self.db = sqlite3.connect(
            str(database), isolation_level=None, check_same_thread=False, timeout=30
        )
        self.db.row_factory = sqlite3.Row
        self._lock = threading.RLock()
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.execute("PRAGMA busy_timeout=30000")
        self.db.executescript(
            """
            CREATE TABLE IF NOT EXISTS utxos(
                txid TEXT NOT NULL, output_index INTEGER NOT NULL,
                call_id TEXT NOT NULL, phase INTEGER NOT NULL, payload TEXT NOT NULL,
                created_at INTEGER NOT NULL, spent_by TEXT,
                PRIMARY KEY(txid, output_index)
            );
            CREATE INDEX IF NOT EXISTS idx_utxos_call_phase
                ON utxos(call_id, phase);
            CREATE TABLE IF NOT EXISTS operations(
                event_id TEXT PRIMARY KEY, request_hash TEXT NOT NULL,
                txid TEXT NOT NULL, result_json TEXT NOT NULL,
                created_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS call_events(
                call_id TEXT NOT NULL, sequence INTEGER NOT NULL,
                event_id TEXT NOT NULL UNIQUE, event_type TEXT NOT NULL,
                payload TEXT NOT NULL, previous_hash TEXT,
                event_hash TEXT NOT NULL, created_at INTEGER NOT NULL,
                PRIMARY KEY(call_id, sequence)
            );
            CREATE TABLE IF NOT EXISTS ots_outbox(
                commitment_id TEXT PRIMARY KEY, call_id TEXT NOT NULL,
                phase INTEGER NOT NULL, manifest_hash TEXT NOT NULL,
                manifest_json TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'PENDING',
                created_at INTEGER NOT NULL, UNIQUE(call_id, phase)
            );
            CREATE TABLE IF NOT EXISTS agents(
                agent_id TEXT PRIMARY KEY, status TEXT NOT NULL,
                utxo_txid TEXT, utxo_index INTEGER, updated_at INTEGER NOT NULL
            );
            """
        )
        # Forward-compatible migration for an earlier prototype database.
        cols = {r["name"] for r in self.db.execute("PRAGMA table_info(ots_outbox)")}
        if "manifest_json" not in cols:
            self.db.execute(
                "ALTER TABLE ots_outbox ADD COLUMN manifest_json TEXT NOT NULL DEFAULT '{}'"
            )

    def close(self) -> None:
        with self._lock:
            self.db.close()

    @contextmanager
    def _transaction(self):
        with self._lock:
            self.db.execute("BEGIN IMMEDIATE")
            try:
                yield
                self.db.execute("COMMIT")
            except Exception:
                self.db.execute("ROLLBACK")
                raise

    @staticmethod
    def _safe_payload(payload: dict | None, reserved: set[str] | None = None) -> dict:
        if payload is None:
            return {}
        if not isinstance(payload, dict):
            raise TransitionError("payload must be a JSON object")
        if reserved and reserved.intersection(payload):
            raise TransitionError("payload attempts to override protected protocol fields")
        try:
            canonical_json(payload)
        except (TypeError, ValueError) as exc:
            raise TransitionError("payload is not valid canonical JSON") from exc
        return payload

    def _event(self, call_id: str, event_id: str, event_type: str, payload: dict):
        if self.db.execute("SELECT 1 FROM operations WHERE event_id=?", (event_id,)).fetchone():
            raise TransitionError("event_id already used by a transition operation")
        row = self.db.execute(
            "SELECT sequence,event_hash FROM call_events WHERE call_id=? "
            "ORDER BY sequence DESC LIMIT 1",
            (call_id,),
        ).fetchone()
        seq = 1 if row is None else row["sequence"] + 1
        previous = None if row is None else row["event_hash"]
        created_at = int(time.time())
        body = {
            "call_id": call_id, "sequence": seq, "event_id": event_id,
            "event_type": event_type, "payload": payload,
            "previous_hash": previous, "created_at": created_at,
        }
        event_hash = digest(body)
        self.db.execute(
            "INSERT INTO call_events VALUES(?,?,?,?,?,?,?,?)",
            (call_id, seq, event_id, event_type, canonical_json(payload).decode(),
             previous, event_hash, created_at),
        )
        return {"sequence": seq, "event_hash": event_hash}

    def _existing_operation(self, event_id: str, request: dict):
        old = self.db.execute(
            "SELECT request_hash,result_json FROM operations WHERE event_id=?",
            (event_id,),
        ).fetchone()
        if old is None:
            return None
        if old["request_hash"] != digest(request):
            raise TransitionError("event_id reused with a different request")
        return json.loads(old["result_json"])

    def _save_operation(self, event_id: str, request: dict, txid: str, result: dict):
        self.db.execute(
            "INSERT INTO operations VALUES(?,?,?,?,?)",
            (event_id, digest(request), txid, canonical_json(result).decode(),
             int(time.time())),
        )

    def _create_utxo(self, call_id: str, phase: int, event_hash: str,
                     predecessor: dict | None = None):
        payload = {
            "call_id": call_id, "phase": phase, "state": PHASES[phase],
            "event_hash": event_hash,
        }
        txid = digest({
            "call_id": call_id, "phase": phase, "event_hash": event_hash,
            "predecessor": predecessor, "output": payload,
        })
        self.db.execute(
            "INSERT INTO utxos VALUES(?,?,?,?,?,?,NULL)",
            (txid, 0, call_id, phase, canonical_json(payload).decode(), int(time.time())),
        )
        return {"txid": txid, "vout": 0, "call_id": call_id, "phase": phase}

    def _spend(self, call_id: str, phase: int, outpoint: dict, event_id: str):
        cur = self.db.execute(
            "UPDATE utxos SET spent_by=? WHERE txid=? AND output_index=? "
            "AND call_id=? AND phase=? AND spent_by IS NULL",
            (event_id, outpoint["txid"], int(outpoint["vout"]), call_id, phase),
        )
        if cur.rowcount != 1:
            raise TransitionError("UTXO absent, wrong call/phase, or already consumed")

    def _queue_ots(self, call_id: str, phase: int, manifest: dict):
        manifest_hash = digest(manifest)
        commitment_id = digest({
            "call_id": call_id, "phase": phase, "manifest_hash": manifest_hash,
        })
        self.db.execute(
            "INSERT INTO ots_outbox(commitment_id,call_id,phase,manifest_hash,"
            "manifest_json,created_at) VALUES(?,?,?,?,?,?)",
            (commitment_id, call_id, phase, manifest_hash,
             canonical_json(manifest).decode(), int(time.time())),
        )
        return {
            "commitment_id": commitment_id, "manifest_hash": manifest_hash,
            "status": "PENDING",
        }

    def receive_call(self, *, event_id: str, call_id: str, endpoint_id: str,
                     destination_id: str, endpoint_authorized: bool,
                     destination_authorized: bool, payload: dict | None = None):
        """Create UTXO-01 for a verified institutional 911 ingress request.

        OTS-01 is deliberately not queued here: it is queued only after the
        regional destination has authenticated and accepted the transfer.
        """
        if not endpoint_authorized or not destination_authorized:
            raise TransitionError("911 endpoint or regional destination not authorized")
        body = self._safe_payload(payload, {"endpoint_id", "destination_id"})
        request = {
            "call_id": call_id, "endpoint_id": endpoint_id,
            "destination_id": destination_id, "payload": body,
        }
        with self._transaction():
            old = self._existing_operation(event_id, request)
            if old is not None:
                return old
            if self.db.execute(
                "SELECT 1 FROM utxos WHERE call_id=? AND phase=1", (call_id,)
            ).fetchone():
                raise TransitionError("call_id already has an incoming-call UTXO")
            ev = self._event(
                call_id, event_id, "INCOMING_911_REQUEST",
                {"endpoint_id": endpoint_id, "destination_id": destination_id, **body},
            )
            utxo = self._create_utxo(call_id, 1, ev["event_hash"])
            manifest = {
                "schema": "ERX-CALL-PHASE-MANIFEST-0.1",
                "call_id": call_id, "phase": 1,
                "state": "INCOMING_REQUEST_RECEIVED",
                "transfer_state": "PENDING",
                "incoming_utxo": {"txid": utxo["txid"], "vout": utxo["vout"]},
                "event": ev,
            }
            ots = self._queue_ots(call_id, 1, manifest)
            result = {
                "call_id": call_id, "phase": 1, "utxo": utxo,
                "event": ev, "ots": ots, "state": PHASES[1],
            }
            self._save_operation(event_id, request, utxo["txid"], result)
            return result

    def accept_transfer(self, *, event_id: str, call_id: str, previous: dict,
                        destination_acceptance_authorized: bool,
                        payload: dict | None = None):
        """Consume UTXO-01 only after the authorized regional destination accepts."""
        if not destination_acceptance_authorized:
            raise TransitionError("regional destination has not authenticated acceptance")
        body = self._safe_payload(payload, {"destination_acceptance"})
        request = {
            "call_id": call_id, "previous": previous,
            "payload": body,
        }
        with self._transaction():
            old = self._existing_operation(event_id, request)
            if old is not None:
                return old
            self._spend(call_id, 1, previous, event_id)
            ev = self._event(
                call_id, event_id, "REGIONAL_TRANSFER_ACCEPTED",
                {**body, "destination_acceptance": "AUTHENTICATED"},
            )
            ots_row = self.db.execute(
                "SELECT commitment_id,manifest_hash,status FROM ots_outbox WHERE call_id=? AND phase=1",
                (call_id,),
            ).fetchone()
            ots = None if ots_row is None else {
                "commitment_id": ots_row["commitment_id"],
                "manifest_hash": ots_row["manifest_hash"],
                "status": ots_row["status"],
            }
            result = {
                "call_id": call_id, "phase": 1, "consumed": True,
                "event": ev, "ots": ots, "state": "TRANSFER_ACCEPTED",
            }
            self._save_operation(event_id, request, previous["txid"], result)
            return result

    def complete_operator_protocol(self, *, event_id: str, call_id: str,
                                    actor_id: str, actor_authorized: bool,
                                    operator_name: str, protocol_id: str,
                                    greeting_completed: bool, intake_started: bool,
                                    payload: dict | None = None):
        """Issue UTXO-02 only after transfer acceptance and initial protocol."""
        if not actor_authorized:
            raise TransitionError("operator is not institutionally authorized")
        if not operator_name.strip() or not protocol_id.strip():
            raise TransitionError("operator name and approved protocol_id are required")
        if not greeting_completed or not intake_started:
            raise TransitionError("initial greeting and caller intake must be completed")
        body = self._safe_payload(payload, {
            "actor_id", "operator_name", "protocol_id", "greeting_completed", "intake_started"
        })
        request = {
            "call_id": call_id, "actor_id": actor_id, "operator_name": operator_name,
            "protocol_id": protocol_id, "greeting_completed": greeting_completed,
            "intake_started": intake_started, "payload": payload or {},
        }
        with self._transaction():
            old = self._existing_operation(event_id, request)
            if old is not None:
                return old
            accepted = self.db.execute(
                "SELECT 1 FROM call_events WHERE call_id=? "
                "AND event_type='REGIONAL_TRANSFER_ACCEPTED'",
                (call_id,),
            ).fetchone()
            if not accepted:
                raise TransitionError("UTXO-01 transfer must be accepted before protocol completion")
            if self.db.execute(
                "SELECT 1 FROM utxos WHERE call_id=? AND phase=2", (call_id,)
            ).fetchone():
                raise TransitionError("UTXO-02 already exists for this call")
            ev = self._event(
                call_id, event_id, "OPERATOR_INITIAL_PROTOCOL_COMPLETED",
                {
                    "actor_id": actor_id, "operator_name": operator_name,
                    "protocol_id": protocol_id, "greeting_completed": True,
                    "intake_started": True, **body,
                },
            )
            utxo = self._create_utxo(call_id, 2, ev["event_hash"])
            manifest = {
                "schema": "ERX-CALL-PHASE-MANIFEST-0.1",
                "call_id": call_id, "phase": 2, "state": "COMPLETED",
                "operator_id": actor_id, "operator_name": operator_name,
                "protocol_id": protocol_id, "greeting_completed": True,
                "intake_started": True, "event": ev,
            }
            ots = self._queue_ots(call_id, 2, manifest)
            result = {
                "call_id": call_id, "phase": 2, "utxo": utxo,
                "event": ev, "ots": ots, "state": PHASES[2],
            }
            self._save_operation(event_id, request, utxo["txid"], result)
            return result

    def close_call(self, *, event_id: str, call_id: str, previous: dict | None = None,
                   actor_id: str, actor_authorized: bool,
                   closure_event: str, payload: dict | None = None):
        """Close any received call on disconnect, including before transfer acceptance.

        UTXO-01 is consumed either by authenticated transfer acceptance or,
        if the communication disconnects first, by the terminal cancellation/
        closure event. UTXO-02 is created only after completed operator protocol.
        OTS-02 still records NOT_REACHED when that protocol never occurred.
        """
        if not actor_authorized:
            raise TransitionError("closing actor is not institutionally authorized")
        if not closure_event.strip():
            raise TransitionError("a terminal communication event is required")
        body = self._safe_payload(payload, {"actor_id", "closure_event", "phase_01", "phase_02"})
        request = {
            "call_id": call_id, "previous": previous, "actor_id": actor_id,
            "closure_event": closure_event, "payload": payload or {},
        }
        with self._transaction():
            old = self._existing_operation(event_id, request)
            if old is not None:
                return old
            incoming = self.db.execute(
                "SELECT txid,output_index,spent_by FROM utxos WHERE call_id=? AND phase=1",
                (call_id,),
            ).fetchone()
            if incoming is None:
                raise TransitionError("unknown call; incoming UTXO-01 is required")
            accepted = self.db.execute(
                "SELECT 1 FROM call_events WHERE call_id=? AND event_type='REGIONAL_TRANSFER_ACCEPTED'",
                (call_id,),
            ).fetchone()
            phase_two = self.db.execute(
                "SELECT txid,output_index FROM utxos WHERE call_id=? AND phase=2",
                (call_id,),
            ).fetchone()
            predecessor = None
            if phase_two is not None:
                if previous is None:
                    raise TransitionError("UTXO-02 outpoint is required after protocol completion")
                self._spend(call_id, 2, previous, event_id)
                predecessor = {"txid": previous["txid"], "vout": previous["vout"]}
            elif accepted:
                if previous is not None:
                    raise TransitionError("UTXO-02 does not exist; early closure must not invent its outpoint")
            else:
                if previous is not None:
                    raise TransitionError("UTXO-02 does not exist before transfer acceptance")
                if incoming["spent_by"] is not None:
                    raise TransitionError("incoming UTXO-01 already consumed without an accepted transfer")
                incoming_outpoint = {
                    "txid": incoming["txid"], "vout": incoming["output_index"]
                }
                self._spend(call_id, 1, incoming_outpoint, event_id)
                predecessor = incoming_outpoint

            phase_two_state = "COMPLETED" if phase_two is not None else "NOT_REACHED"
            phase_one_state = "TRANSFER_ACCEPTED" if accepted else "RECEIVED_NOT_TRANSFERRED"
            if phase_two is None:
                phase_two_manifest = {
                    "schema": "ERX-CALL-PHASE-MANIFEST-0.1",
                    "call_id": call_id, "phase": 2,
                    "state": "NOT_REACHED",
                    "reason": "COMMUNICATION_DISCONNECTED_BEFORE_OPERATOR_PROTOCOL",
                    "operator_id": None,
                    "phase_01": phase_one_state,
                    "events_before_closure": [
                        {"sequence": row["sequence"], "event_hash": row["event_hash"]}
                        for row in self.db.execute(
                            "SELECT sequence,event_hash FROM call_events WHERE call_id=? ORDER BY sequence",
                            (call_id,),
                        ).fetchall()
                    ],
                }
                self._queue_ots(call_id, 2, phase_two_manifest)
            ev = self._event(
                call_id, event_id, "CONVERSATION_CLOSED",
                {"actor_id": actor_id, "closure_event": closure_event,
                 "phase_01": phase_one_state, "phase_02": phase_two_state,
                 **body},
            )
            log_rows = self.db.execute(
                "SELECT sequence,event_hash FROM call_events WHERE call_id=? ORDER BY sequence",
                (call_id,),
            ).fetchall()
            log_commitment = digest([
                {"sequence": row["sequence"], "event_hash": row["event_hash"]}
                for row in log_rows
            ])
            utxo = self._create_utxo(call_id, 3, ev["event_hash"], predecessor)
            manifest = {
                "schema": "ERX-CALL-PHASE-MANIFEST-0.1",
                "call_id": call_id, "phase": 3, "state": PHASES[3],
                "operator_id": actor_id, "closure_event": closure_event,
                "phase_01": phase_one_state, "phase_02": phase_two_state,
                "event": ev, "ordered_call_log_hash": log_commitment,
                "event_count": len(log_rows),
            }
            ots = self._queue_ots(call_id, 3, manifest)
            result = {
                "call_id": call_id, "phase": 3, "utxo": utxo,
                "event": ev, "ots": ots, "state": PHASES[3],
                "phase_01": phase_one_state, "phase_02": phase_two_state,
                "ordered_call_log_hash": log_commitment,
            }
            self._save_operation(event_id, request, utxo["txid"], result)
            return result

    def append_call_event(self, *, call_id: str, event_id: str,
                          event_type: str, payload: dict):
        """Append location/dialogue/dispatch references without minting UTXOs."""
        with self._transaction():
            old = self.db.execute(
                "SELECT call_id,event_type,payload,event_hash FROM call_events WHERE event_id=?",
                (event_id,),
            ).fetchone()
            payload = self._safe_payload(payload)
            encoded = canonical_json(payload).decode()
            if old:
                if (old["call_id"] != call_id or old["event_type"] != event_type
                        or old["payload"] != encoded):
                    raise TransitionError("event_id reused with a different event")
                return {"event_hash": old["event_hash"], "duplicate": True}
            if not self.db.execute(
                "SELECT 1 FROM utxos WHERE call_id=? AND phase=1", (call_id,)
            ).fetchone():
                raise TransitionError("unknown call_id")
            if self.db.execute(
                "SELECT 1 FROM call_events WHERE call_id=? AND event_type='CONVERSATION_CLOSED'",
                (call_id,),
            ).fetchone():
                raise TransitionError("call log is closed; append a linked correction record separately")
            ref = self._event(call_id, event_id, event_type, payload)
            return {**ref, "duplicate": False}

    def set_agent_availability(self, *, agent_id: str, online: bool,
                               institution_confirmed_ready: bool):
        """Issue/revoke a separate agent-availability UTXO; never a call UTXO."""
        with self._transaction():
            old = self.db.execute(
                "SELECT * FROM agents WHERE agent_id=?", (agent_id,)
            ).fetchone()
            status = "AVAILABLE" if online and institution_confirmed_ready else "OFFLINE"
            if old and old["utxo_txid"]:
                self.db.execute(
                    "UPDATE utxos SET spent_by=? WHERE txid=? AND output_index=? "
                    "AND spent_by IS NULL",
                    ("availability-revoke:" + uuid.uuid4().hex,
                     old["utxo_txid"], old["utxo_index"]),
                )
            txid = None
            index = None
            if status == "AVAILABLE":
                txid = digest({
                    "agent_id": agent_id, "nonce": uuid.uuid4().hex,
                    "state": status,
                })
                index = 0
                self.db.execute(
                    "INSERT INTO utxos VALUES(?,?,?,?,?,?,NULL)",
                    (txid, index, "AGENT:" + agent_id, 1,
                     canonical_json({"agent_id": agent_id, "state": status}).decode(),
                     int(time.time())),
                )
            self.db.execute(
                "INSERT INTO agents VALUES(?,?,?,?,?) "
                "ON CONFLICT(agent_id) DO UPDATE SET status=excluded.status,"
                "utxo_txid=excluded.utxo_txid,utxo_index=excluded.utxo_index,"
                "updated_at=excluded.updated_at",
                (agent_id, status, txid, index, int(time.time())),
            )
            return {
                "agent_id": agent_id, "status": status,
                "utxo": None if txid is None else {"txid": txid, "vout": index},
            }

    def assign_agent(self, *, agent_id: str, assignment_id: str):
        """Consume AVAILABLE once; assigned operator becomes BUSY."""
        request = {"agent_id": agent_id}
        with self._transaction():
            old = self._existing_operation(assignment_id, request)
            if old is not None:
                return old
            agent = self.db.execute(
                "SELECT * FROM agents WHERE agent_id=?", (agent_id,)
            ).fetchone()
            if not agent or agent["status"] != "AVAILABLE" or not agent["utxo_txid"]:
                raise TransitionError("agent has no AVAILABLE UTXO")
            cur = self.db.execute(
                "UPDATE utxos SET spent_by=? WHERE txid=? AND output_index=? "
                "AND call_id=? AND spent_by IS NULL",
                (assignment_id, agent["utxo_txid"], agent["utxo_index"],
                 "AGENT:" + agent_id),
            )
            if cur.rowcount != 1:
                raise TransitionError("availability UTXO already consumed")
            self.db.execute(
                "UPDATE agents SET status='BUSY',utxo_txid=NULL,utxo_index=NULL,"
                "updated_at=? WHERE agent_id=?",
                (int(time.time()), agent_id),
            )
            result = {
                "agent_id": agent_id, "status": "BUSY",
                "assignment_id": assignment_id,
            }
            self._save_operation(
                assignment_id, request, "AGENT-ASSIGNMENT", result
            )
            return result

    def verify_call_event_chain(self, call_id: str) -> dict:
        """Recompute persisted event hashes; never trust stored hashes."""
        with self._lock:
            rows = self.db.execute(
                "SELECT call_id,sequence,event_id,event_type,payload,previous_hash,event_hash,created_at "
                "FROM call_events WHERE call_id=? ORDER BY sequence", (call_id,)
            ).fetchall()
        previous = None
        checked = 0
        for expected_sequence, row in enumerate(rows, start=1):
            if row["sequence"] != expected_sequence or row["previous_hash"] != previous:
                return {"valid": False, "checked": checked, "reason": "SEQUENCE_OR_LINK_MISMATCH"}
            try:
                body = {
                    "call_id": row["call_id"], "sequence": row["sequence"],
                    "event_id": row["event_id"], "event_type": row["event_type"],
                    "payload": json.loads(row["payload"]),
                    "previous_hash": row["previous_hash"], "created_at": row["created_at"],
                }
                calculated = digest(body)
            except (TypeError, ValueError, json.JSONDecodeError):
                return {"valid": False, "checked": checked, "reason": "INVALID_EVENT_ENCODING"}
            if calculated != row["event_hash"]:
                # Legacy v1 records did not include created_at in the hash.
                legacy_body = {
                    "call_id": row["call_id"], "sequence": row["sequence"],
                    "event_id": row["event_id"], "event_type": row["event_type"],
                    "payload": body["payload"], "previous_hash": row["previous_hash"],
                }
                if digest(legacy_body) != row["event_hash"]:
                    return {"valid": False, "checked": checked, "reason": "EVENT_HASH_MISMATCH"}
                calculated = row["event_hash"]
            previous = calculated
            checked += 1
        return {"valid": True, "checked": checked, "head": previous}

    def call_utxos(self, call_id: str):
        with self._lock:
            return [dict(row) for row in self.db.execute(
                "SELECT txid,output_index,phase,payload,spent_by FROM utxos "
                "WHERE call_id=? ORDER BY phase", (call_id,)
            )]

    def call_events(self, call_id: str):
        with self._lock:
            return [dict(row) for row in self.db.execute(
                "SELECT sequence,event_id,event_type,payload,previous_hash,event_hash "
                "FROM call_events WHERE call_id=? ORDER BY sequence", (call_id,)
            )]

    def ots_status(self, call_id: str):
        with self._lock:
            return [dict(row) for row in self.db.execute(
                "SELECT phase,manifest_hash,manifest_json,status FROM ots_outbox "
                "WHERE call_id=? ORDER BY phase", (call_id,)
            )]
