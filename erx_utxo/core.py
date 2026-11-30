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
from .auth import Ed25519AuthorizationVerifier

PHASES = {
    1: "INCOMING_911_TRANSFER",
    2: "OPERATOR_INITIAL_PROTOCOL_COMPLETED",
    3: "CONVERSATION_CLOSED",
}

# Institutional assertions must be authenticated independently of the event
# hash chain. Unrecognized event types are observations, not trusted facts.
TRUSTED_EVENT_TYPES = {
    "OPERATOR_AUTHENTICATED",
    "OPERATOR_INITIAL_PROTOCOL_COMPLETED",
    "LOCATION_CONFIRMED",
    "DISPATCH_AUTHORIZED",
    "TRANSFER_ACCEPTED",
    "INSTITUTIONAL_TRANSFER_ACCEPTED",
    "INSTITUTIONAL_IDENTITY_VERIFIED",
}

# Only explicitly classified caller/device observations may be appended
# without an institutional grant. Unknown event labels fail closed.
OBSERVATION_EVENT_TYPES = {
    "CALLER_DECLARATION",
    "LOCATION",
    "LOCATION_UPDATE",
    "LOCATION_OBSERVATION",
    "DIALOGUE_REFERENCE",
    "CALLER_AUDIO_REFERENCE",
    "CALLER_PROVIDED_DATA",
}


class TransitionError(Exception):
    """A transition failed authorization, ordering, replay or UTXO validation."""


def canonical_json(value: Any) -> bytes:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical_json(value)).hexdigest()


class ERXUTXOEngine:
    """Single-authority SQLite prototype of ERX's UTXO state transitions."""

    def __init__(self, database: str = ":memory:", *, authorization_verifier=None, allow_unsafe_test_authorizations: bool = False):
        self.authorization_verifier = authorization_verifier
        self.allow_unsafe_test_authorizations = allow_unsafe_test_authorizations
        # A verifier configured to bypass persistent JTI replay protection is
        # never accepted by a production engine. This prevents an unsafe
        # cryptographic test fixture from becoming a commercial deployment.
        if (
            authorization_verifier is not None
            and getattr(authorization_verifier, "allow_unsafe_no_replay_registry", False)
            and not allow_unsafe_test_authorizations
        ):
            raise ValueError(
                "unsafe verifier without persistent JTI registry is test-only"
            )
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

    def _authorize(self, token, legacy_test_flag: bool, *, action: str, subject: str, resource: str, idempotency_key: str | None = None):
        """Fail closed in production; booleans work only in explicit test mode."""
        if self.authorization_verifier is not None:
            if self.authorization_verifier.verify(
                token, action=action, subject=subject, resource=resource, idempotency_key=idempotency_key
            ):
                return
            raise TransitionError("institutional cryptographic authorization invalid")
        if self.allow_unsafe_test_authorizations and legacy_test_flag:
            return
        raise TransitionError("institutional cryptographic verifier/token required")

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
        body = {
            "call_id": call_id, "sequence": seq, "event_id": event_id,
            "event_type": event_type, "payload": payload,
            "previous_hash": previous,
        }
        event_hash = digest(body)
        self.db.execute(
            "INSERT INTO call_events VALUES(?,?,?,?,?,?,?,?)",
            (call_id, seq, event_id, event_type, canonical_json(payload).decode(),
             previous, event_hash, int(time.time())),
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
                     destination_id: str, endpoint_authorized: bool = False,
                     destination_authorized: bool = False, endpoint_authorization: dict | None = None,
                     destination_authorization: dict | None = None, payload: dict | None = None):
        """Create UTXO-01 for a verified institutional 911 ingress request.

        OTS-01 is deliberately not queued here: it is queued only after the
        regional destination has authenticated and accepted the transfer.
        """
        self._authorize(locals().get("endpoint_authorization"), endpoint_authorized,
                        action="911:INGRESS", idempotency_key=f"911:INGRESS:{event_id}", subject=endpoint_id, resource=call_id)
        self._authorize(locals().get("destination_authorization"), destination_authorized,
                        action="911:ROUTE", idempotency_key=f"911:ROUTE:{event_id}", subject=destination_id, resource=call_id)
        body = payload or {}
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
                {**body, "endpoint_id": endpoint_id, "destination_id": destination_id},
            )
            utxo = self._create_utxo(call_id, 1, ev["event_hash"])
            result = {
                "call_id": call_id, "phase": 1, "utxo": utxo,
                "event": ev, "ots": None, "state": PHASES[1],
                "evidence_state": "AWAITING_TRANSFER_OUTCOME",
            }
            self._save_operation(event_id, request, utxo["txid"], result)
            return result

    def accept_transfer(self, *, event_id: str, call_id: str, previous: dict,
                        destination_acceptance_authorized: bool = False,
                        destination_acceptance: dict | None = None, payload: dict | None = None):
        """Consume UTXO-01 only after the authorized regional destination accepts."""
        self._authorize(locals().get("destination_acceptance"), destination_acceptance_authorized,
                        action="911:ACCEPT_TRANSFER", idempotency_key=f"911:ACCEPT_TRANSFER:{event_id}", subject=call_id, resource=previous.get("txid", ""))
        request = {
            "call_id": call_id, "previous": previous,
            "payload": payload or {},
        }
        with self._transaction():
            old = self._existing_operation(event_id, request)
            if old is not None:
                return old
            self._spend(call_id, 1, previous, event_id)
            ev = self._event(
                call_id, event_id, "REGIONAL_TRANSFER_ACCEPTED",
                {**(payload or {}), "destination_acceptance": "AUTHENTICATED"},
            )
            initial = self.db.execute(
                "SELECT event_hash,payload FROM call_events WHERE call_id=? AND event_type='INCOMING_911_REQUEST'",
                (call_id,),
            ).fetchone()
            manifest = {
                "schema": "ERX-CALL-PHASE-MANIFEST-0.1",
                "call_id": call_id, "phase": 1,
                "state": "TRANSFER_ACCEPTED", "transfer_state": "ACCEPTED",
                "incoming_utxo": {"txid": previous["txid"], "vout": previous["vout"]},
                "incoming_event_hash": initial["event_hash"] if initial else None,
                "acceptance_event": ev,
                "transfer_payload": payload or {},
            }
            ots = self._queue_ots(call_id, 1, manifest)
            result = {
                "call_id": call_id, "phase": 1, "consumed": True,
                "event": ev, "ots": ots, "state": "TRANSFER_ACCEPTED",
            }
            self._save_operation(event_id, request, previous["txid"], result)
            return result


    def finalize_transfer_failure(self, *, event_id: str, call_id: str,
                                  previous: dict, reason_code: str,
                                  payload: dict | None = None):
        """Seal OTS-01 for a terminal failed transfer without spending UTXO-01.

        This records a final failed handoff. It does not authorize emergency
        routing or replace the institution's fallback procedure.
        """
        if not reason_code or not reason_code.strip():
            raise TransitionError("a non-empty failure reason_code is required")
        request = {"call_id": call_id, "previous": previous,
                   "reason_code": reason_code, "payload": payload or {}}
        with self._transaction():
            old = self._existing_operation(event_id, request)
            if old is not None:
                return old
            if self.db.execute(
                "SELECT 1 FROM ots_outbox WHERE call_id=? AND phase=1", (call_id,)
            ).fetchone():
                raise TransitionError("OTS-01 already sealed for this call")
            row = self.db.execute(
                "SELECT event_hash FROM call_events WHERE call_id=? AND event_type='INCOMING_911_REQUEST'",
                (call_id,),
            ).fetchone()
            if row is None:
                raise TransitionError("unknown incoming call")
            self._spend(call_id, 1, previous, event_id)
            ev = self._event(
                call_id, event_id, "REGIONAL_TRANSFER_FAILED_FINAL",
                {**(payload or {}), "reason_code": reason_code},
            )
            manifest = {
                "schema": "ERX-CALL-PHASE-MANIFEST-0.1",
                "call_id": call_id, "phase": 1,
                "state": "TRANSFER_FAILED_FINAL", "transfer_state": "FAILED",
                "incoming_utxo": {"txid": previous["txid"], "vout": previous["vout"]},
                "incoming_event_hash": row["event_hash"],
                "failure_event": ev, "reason_code": reason_code,
                "failure_payload": payload or {},
            }
            ots = self._queue_ots(call_id, 1, manifest)
            result = {"call_id": call_id, "phase": 1, "consumed": True,
                      "event": ev, "ots": ots, "state": "TRANSFER_FAILED_FINAL"}
            self._save_operation(event_id, request, previous["txid"], result)
            return result

    def complete_operator_protocol(self, *, event_id: str, call_id: str,
                                    actor_id: str, actor_authorized: bool = False,
                                    operator_authorization: dict | None = None, operator_name: str, protocol_id: str,
                                    greeting_completed: bool, intake_started: bool,
                                    payload: dict | None = None):
        """Issue UTXO-02 only after transfer acceptance and initial protocol."""
        self._authorize(locals().get("operator_authorization"), actor_authorized,
                        action="911:OPERATOR_PROTOCOL", idempotency_key=f"911:OPERATOR_PROTOCOL:{event_id}", subject=actor_id, resource=call_id)
        if not operator_name.strip() or not protocol_id.strip():
            raise TransitionError("operator name and approved protocol_id are required")
        if not greeting_completed or not intake_started:
            raise TransitionError("initial greeting and caller intake must be completed")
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
                    **(payload or {}),
                    "actor_id": actor_id, "operator_name": operator_name,
                    "protocol_id": protocol_id, "greeting_completed": True,
                    "intake_started": True,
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
                   actor_id: str, actor_authorized: bool = False,
                   closure_authorization: dict | None = None, closure_event: str, payload: dict | None = None):
        """Close any received call on disconnect, including before transfer acceptance.

        UTXO-01 is consumed either by authenticated transfer acceptance or,
        if the communication disconnects first, by the terminal cancellation/
        closure event. UTXO-02 is created only after completed operator protocol.
        OTS-02 still records NOT_REACHED when that protocol never occurred.
        """
        self._authorize(locals().get("closure_authorization"), actor_authorized,
                        action="911:CLOSE", idempotency_key=f"911:CLOSE:{event_id}", subject=actor_id, resource=call_id)
        if not closure_event.strip():
            raise TransitionError("a terminal communication event is required")
        request = {
            "call_id": call_id, "previous": previous, "actor_id": actor_id,
            "closure_event": closure_event, "payload": payload or {},
        }
        with self._transaction():
            old = self._existing_operation(event_id, request)
            if old is not None:
                return old
            if self.db.execute(
                "SELECT 1 FROM call_events WHERE call_id=? AND event_type='CONVERSATION_CLOSED'",
                (call_id,),
            ).fetchone():
                raise TransitionError("call is already terminally closed")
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
                {**(payload or {}), "actor_id": actor_id,
                 "closure_event": closure_event,
                 "phase_01": phase_one_state, "phase_02": phase_two_state},
            )
            if not accepted:
                incoming_event = self.db.execute(
                    "SELECT event_hash FROM call_events WHERE call_id=? AND event_type='INCOMING_911_REQUEST'",
                    (call_id,),
                ).fetchone()
                self._queue_ots(call_id, 1, {
                    "schema": "ERX-CALL-PHASE-MANIFEST-0.1",
                    "call_id": call_id, "phase": 1,
                    "state": "TRANSFER_FAILED_FINAL",
                    "transfer_state": "FAILED",
                    "incoming_utxo": {"txid": incoming["txid"], "vout": incoming["output_index"]},
                    "incoming_event_hash": incoming_event["event_hash"] if incoming_event else None,
                    "failure_event": ev,
                    "reason_code": "COMMUNICATION_DISCONNECTED_BEFORE_TRANSFER_ACCEPTANCE",
                })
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
                          event_type: str, payload: dict,
                          actor_id: str | None = None,
                          event_authorization: dict | None = None):
        """Append an observation or a signed institutional assertion.

        Trusted event types require a scoped Ed25519 grant. The legacy unsafe
        boolean test mode is deliberately not accepted for institutional claims.
        """
        if not isinstance(payload, dict):
            raise TransitionError("event payload must be a JSON object")
        if event_type in TRUSTED_EVENT_TYPES:
            if not actor_id:
                raise TransitionError("trusted event requires actor_id")
            self._authorize(
                event_authorization, False,
                action=f"911:EVENT:{event_type}",
                subject=actor_id, resource=call_id,
                idempotency_key=f"911:EVENT:{event_type}:{event_id}",
            )
        elif event_type not in OBSERVATION_EVENT_TYPES:
            raise TransitionError("unknown event type; explicit classification or institutional grant required")
        with self._transaction():
            old = self.db.execute(
                "SELECT call_id,event_type,payload,event_hash FROM call_events WHERE event_id=?",
                (event_id,),
            ).fetchone()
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
            if old and old["status"] == "BUSY" and online and institution_confirmed_ready:
                raise TransitionError("BUSY agent cannot become AVAILABLE without an explicit release transition")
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
