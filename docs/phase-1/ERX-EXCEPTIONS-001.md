# ERX-EXCEPTIONS-001
## Special, Adversarial and Failure Scenarios

| Field | Value |
|---|---|
| Document ID | ERX-EXCEPTIONS-001 |
| Version | 0.1.0 |
| Status | DRAFT — REVIEW REQUIRED |
| Phase | 1 — Normative Closure and State Model |
| Work package | WP-1.4 |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Purpose

Define deterministic dispositions for the minimum special scenarios required by ERX-WP-PHASE-1-001. This document separates (a) the normative behavior adopted for the draft model, (b) prototype observations, and (c) decisions that remain open for LAEV. It does not claim production security or authorize live 911 integration.

## 2. Governing safety boundary

Emergency answering, dispatch and institutional fallback must continue independently of ERX, OTS and repository availability. ERX records and validates its own authorization/state transitions; it must never delay a caller's access to the institution's existing emergency process.

Unknown, stale, conflicting or unauthenticated state is not positive authorization. Where ERX cannot establish a valid transition, it must reject or quarantine the ERX operation and leave the institution's approved fallback in control.

## 3. Scenario disposition register

| ID | Scenario | Required disposition | UTXO / evidence effect | Status |
|---|---|---|---|---|
| EX-01 | Two agents attempt to accept the same call | Institution serializes assignment against the call's single active-assignment slot. Exactly one authorized assignment can win. | Winning agent availability output consumed once; losing agent output remains unconsumed unless a separate valid event changes it. Append winner and rejected-attempt audit records as policy permits. | Draft disposition |
| EX-02 | One agent receives two simultaneous assignments | Conditional consume of one AVAILABLE output and unique active assignment per AGENT_ID. First committed assignment wins; second is rejected. | One availability output consumed once; no second assignment or new call UTXO. | Draft disposition |
| EX-03 | One call is offered to multiple agents | Call assignment slot must be reserved atomically with the winning agent's availability consumption. No fan-out may create multiple active assignments. | Exactly one active assignment for CALL_ID; one agent output consumed. | Draft disposition |
| EX-04 | Call is transferred to another centre | ERX multi-centre transfer is DISABLED until sender/receiver authority, jurisdiction, acceptance, responsibility handoff, failure/reversal and reconciliation are approved. Institutional telephone/dispatch procedures remain available. | No receiving-centre UTXO is accepted as authoritative under ERX until the cross-centre protocol is approved. Do not consume sender state on an unauthenticated acknowledgement. | Controlled deferral |
| EX-05 | Caller-device connection is interrupted before operator acceptance | Record terminal disconnect only when supported by the institution's trusted event source; close the communication lifecycle. | Consume UTXO-01; issue UTXO-03; OTS-02 NOT_REACHED; OTS-03 closure. | Draft disposition |
| EX-06 | Connection is interrupted after operator acceptance but before initial protocol completion | Preserve the authenticated transfer event; do not fabricate operator protocol. | UTXO-01 was consumed and UTXO-02 created on acceptance; consume UTXO-02 and create UTXO-03; OTS-02 ACCEPTED_PROTOCOL_INCOMPLETE; OTS-03 closure. | Draft disposition |
| EX-07 | Connection is interrupted during development after initial protocol | Close the communication exactly once. | Consume UTXO-02; create UTXO-03; OTS-03 closure. | Draft disposition |
| EX-08 | No operator answers / contact attempt has no response | Do not invent an operator or conversation. The institution's routing, timeout and retry policy applies. Under SC-01 Option A, UTXO-01 remains current until an operator accepts or the call closes. Under Option B, record NO_RESPONSE in JSON 02, consume UTXO-01 and create UTXO-02; subsequent retry/reroute must follow the approved rule. | OTS-02 must accurately represent the actual outcome; no false human response. | OPEN — LAEV decision SC-01 |
| EX-09 | Operator does not answer | Do not issue UTXO-02 or identify an operator as having completed the protocol. Continue institution's approved queue/overflow process. If communication disconnects, close as NOT_REACHED. | Phase-02 manifest NOT_REACHED and OTS-02; UTXO-03 only on actual communication closure. | Queue/overflow policy open |
| EX-10 | ERX service or database becomes unavailable | Immediately continue the institution's existing emergency handling path. Do not wait for ERX recovery. Reconcile later from authoritative institutional records; do not infer missing transitions. | No ERX output may be invented during outage. Reconciliation appends linked records and must not resurrect consumed outputs. OTS remains asynchronous. | Draft disposition |
| EX-11 | OTS service unavailable | Continue call and operator transitions. Keep durable outbox entries pending and retry submission under bounded operational policy. | No change to UTXO validity; pending timestamp evidence is explicitly marked PENDING, not CONFIRMED. | Draft disposition |
| EX-12 | Old backup is restored | Restore must be reconciled against a monotonic/authoritative event history or trusted external checkpoint before authorizing spends. A stale snapshot cannot be treated as current. | Consumed UTXOs and revoked availability outputs must not reappear as spendable. If freshness cannot be established, quarantine ERX authorization and use fallback. | Recovery mechanism open |
| EX-13 | Message/event is retransmitted | Same idempotency identity and same canonical request returns original result. Same identity with different content is rejected. Different identity cannot bypass one-time semantic uniqueness constraints. | No second UTXO, assignment, closure or OTS phase record. | Draft disposition |
| EX-14 | Two simultaneous spends target one output | Authoritative conditional update/unique constraint ensures at most one commit, including across separate DB connections/processes. | One consume wins; all other spends fail without partial event, successor or outbox side effects. | Prototype has partial tests; multi-host scope open |
| EX-15 | Several complementary corrections are received | Each correction must reference the original event/hash, carry authority/reason and be append-only. Corrections do not reopen a closed communication. | No original event rewrite, UTXO resurrection or extra call-phase UTXO. | Correction authority/format open |
| EX-16 | Location evidence is unavailable or contradictory | Record source, time, quality and uncertainty; do not represent an unverified estimate as confirmed caller location. Emergency institution applies its own location protocol. | Location is an event/evidence attribute, not an extra UTXO. | Location provenance schema open |
| EX-17 | Operator credential expires or is revoked mid-session | Institution decides whether handling continues under emergency procedure; ERX must not falsely authorize a new transition. Preserve the credential state and time of validation. | No new UTXO-02 from an unauthorized actor; do not rewrite prior valid evidence. | Credential lifecycle deferred to Phase 2 |
| EX-18 | Conflicting institutional sources report different call states | Mark conflict, preserve both source records and quarantine the disputed ERX transition pending authoritative institutional reconciliation. | Do not choose a state by arrival order alone; do not create or consume a UTXO from unresolved conflict. | Authority precedence open |
| EX-19 | Process crashes during transition | Transaction must commit all relevant effects or none. On restart, inspect durable transaction result/idempotency record before retrying. | No half-consumed output, orphan successor, missing event or duplicate OTS outbox item. | Draft disposition |
| EX-20 | Call closes but CAD/emergency incident remains active | Communication closure and incident closure are separate lifecycles. | UTXO-03 closes only the communication. CAD/dispatch incident remains under institutional system of record. | Draft disposition |

## 4. Prototype inspection findings (not normative approval)

The current Python/SQLite prototype was inspected at erx_utxo/core.py and tests/test_utxo_core.py. It contains a conditional spend (UPDATE ... WHERE spent_by IS NULL), SQLite BEGIN IMMEDIATE, idempotency records, append-only call events, an OTS outbox, and separate agent availability records. Tests in the repository cover several replay, double-spend, concurrent SQLite connection, early closure, and availability cases.

The following gaps remain visible and must not be treated as passed merely because the current tests pass:

1. The current assign_agent(agent_id, assignment_id) API consumes an agent availability output but does not bind the assignment to a CALL_ID or atomically reserve the call's single assignment slot. It therefore does not yet demonstrate the full EX-01/EX-03 rule.
2. The current receive_call queues OTS-01 on receipt, which matches UTXO-911-001 section 2. The later operator acceptance and initial-protocol evidence belongs to OTS-02. The prototype's accept_transfer method currently consumes UTXO-01 but does not create UTXO-02 at that transition; this is a direct mismatch with the Roadmap's simulator sequence (consume UTXO-01, create UTXO-02 when the operator accepts).
3. The current prototype stores only SQLite-local state. The two-connection test demonstrates serialized writers against one shared SQLite database, not multi-host consensus, replicated failover, distributed transactions or production durability.
4. The current authorization booleans are test stubs, not credential verification. They do not prove real operator identity, ingress authenticity, jurisdiction or institutional authority.
5. Cross-centre transfer, backup rollback with an independent monotonic checkpoint, institutional source conflict, operator no-answer queue policy, credential revocation and formal correction authority are not fully implemented by the current prototype.\n6. In the accepted-transfer / no-phase-02 branch, close_call can create UTXO-03 without a predecessor reference because accept_transfer has consumed UTXO-01 but has not created UTXO-02. The same branch does not visibly enforce one UTXO-03 per CALL_ID; a second closure request with a new event ID may therefore create another closure output. This requires a regression test and a corrected atomic transition after SC-01 is resolved.

## 5. Open decisions requiring LAEV

| Decision ID | Question | Safe default until decision |
|---|---|---|
| ERX-D-01 | What is the normative issuance condition for UTXO-02 when no operator answers (SC-01)? | Do not claim the no-answer path is settled; preserve actual contact attempts without inventing a human response. |
| ERX-D-02 | What institutional identity/credential and event source are authoritative for operator acceptance? | Until implemented and verified, do not claim the prototype fully authenticates acceptance. |
| ERX-D-03 | What is the authoritative assignment transaction binding CALL_ID to AGENT_ID and availability outpoint? | Do not claim call-to-agent single assignment is proven by agent-only reservation. |
| ERX-D-04 | Which institutional source is authoritative for disconnect, location, operator identity and destination acceptance? | Mark unverified/conflicting source data; do not authorize from it. |
| ERX-D-05 | What is the centre's approved no-answer/queue/overflow timeout and retry/rerouting policy? | Do not fabricate operator acceptance or response; follow institutional fallback. |
| ERX-D-06 | What monotonic external checkpoint/freshness mechanism protects against stale backup restore? | Quarantine ERX spends when freshness cannot be proven. |
| ERX-D-07 | What is the cross-centre authority and reconciliation protocol? | Cross-centre ERX transfer remains disabled. |\n| ERX-D-08 | Who can authorize corrections and what evidence must accompany them? | Append-only linked correction; no overwrite or reopening. |

## 6. Acceptance status

WP-1.4 is DRAFT / REVIEW REQUIRED. All minimum scenarios are documented, but SC-01 and multiple institutional/implementation dependencies remain open. No production readiness or Phase 1 acceptance is claimed.

---
End of ERX-EXCEPTIONS-001.
