# ERX-TRANSITIONS-001
## Normative Catalogue of Valid Transitions

| Field | Value |
|---|---|
| Document ID | ERX-TRANSITIONS-001 |
| Version | 0.1.0 |
| Status | DRAFT — REVIEW REQUIRED |
| Phase | 1 — Normative Closure and State Model |
| Work package | WP-1.3 |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Purpose and scope

This catalogue gives each primary ERX transition an explicit input state, authority, preconditions, action, output/evidence and failure behavior. It is governed by ERX-WP-PHASE-1-001 and must be read with ERX-UTXO-ENGINE-001 and ERX-STATE-MACHINES-001.

This is a normative draft, not a production implementation, cryptographic profile, institutional authorization or permission to connect to live emergency infrastructure.

## 2. Transition contract

Every transition MUST be evaluated as one institutional operation with:
- a unique operation/event identity and canonical request fingerprint;
- the relevant current state and exact UTXO outpoint, where one exists;
- authenticated actor and institution-level authorization;
- explicit preconditions and jurisdiction/endpoint checks;
- atomic state effect, append-only event, and durable evidence-outbox record;
- a deterministic result or deterministic rejection;
- a failure path that does not fabricate an event or block emergency handling.

A repeated operation with the same event identity and identical request returns its original result. Reuse of that identity with different content is rejected. A different event identity must not bypass semantic uniqueness constraints for the same one-time action.

## 3. Communication-call transitions

| ID | Input state / UTXO | Authorized actor | Preconditions | Action and output | Evidence | Failure behavior |
|---|---|---|---|---|---|---|
| TR-C01 Receive incoming call | No ERX call record | Configured institutional ingress; destination configuration authority | Endpoint and intended destination are valid for the institution/jurisdiction; unique CALL_ID | Record incoming request; create UTXO-01 exactly once | Phase-01 event and manifest; OTS-01 commitment slot | Reject unauthorized/invalid ingress; do not issue UTXO-01; preserve external 911 process |
| TR-C02 Record contact outcome (SC-01) | UTXO-01 unconsumed; call RECEIVED | Authorized contact/routing subsystem and, when applicable, authenticated operator | Outcome follows the LAEV-approved SC-01 rule: Option A requires identified operator acceptance; Option B allows VERIFIED_CONTACT, UNVERIFIED_CONTACT or NO_RESPONSE as a completed attempt result | Atomically consume UTXO-01 and create UTXO-02; record actual outcome and operator identity only when verified | JSON 02; OTS-02 commits the recorded contact result and initial-protocol evidence | Reject duplicate/contradictory outcomes, stale input or false human identity; retries/reroutes follow the approved SC-01 policy |
| TR-C03 Assign available operator | Call transferred/eligible; one AVAILABLE agent UTXO | Institution's authorized assignment function | Call assignment slot is unassigned; agent AVAILABLE output current; operator eligible for the institution/jurisdiction | Atomically consume agent AVAILABLE output and reserve one assignment for this call; no new call-phase UTXO | Assignment event links CALL_ID, SESSION_ID, AGENT_ID, assignment ID and consumed availability outpoint | Exactly one assignment wins; losing concurrent assignment has no effect and must not consume the losing agent's availability output |
| TR-C04 Record initial protocol | UTXO-02 unconsumed; call CONTACT_ACCEPTED | Same authenticated operator assigned to the call | Initial greeting/identification and caller intake events actually occur | Keep UTXO-02 active; append protocol events; no new call UTXO | OTS-02 manifest commits acceptance and initial-protocol evidence | Record ACCEPTED_PROTOCOL_INCOMPLETE if interrupted; never fabricate completion |
| TR-C05 Record intermediate call event | Any nonterminal call state | Authorized actor/source for event type | Event is attributable and scoped to CALL_ID; event identity unique | Append location, dialogue, routing, dispatch or other permitted event; no call UTXO created | Append-only event log; included in next relevant manifest | Mark unverified source as unverified; reject mutation or event after sealed closure except linked correction |
| TR-C06 Close before operator acceptance | UTXO-01 unconsumed; call RECEIVED | Authorized closure event source under institutional policy | Actual caller-to-center communication disconnect/terminal event is established | Consume UTXO-01; create UTXO-03 exactly once; do not create UTXO-02 | OTS-02 NOT_REACHED; final phase-03 closure manifest and OTS-03 | If disconnect is uncertain, record exception and do not falsely close; no operator identity/protocol may be invented |
| TR-C07 Close after operator acceptance, before initial protocol completion | UTXO-02 unconsumed; call CONTACT_ACCEPTED | Authorized closure event source | Actual communication disconnect/terminal event established | Consume UTXO-02; create UTXO-03 | OTS-02 ACCEPTED_PROTOCOL_INCOMPLETE; OTS-03 final closure | Reject fabricated protocol completion; closure is not CAD incident closure |
| TR-C08 Close after development | UTXO-02 unconsumed; call DEVELOPMENT | Authorized closure event source | Actual communication disconnect/terminal event established | Consume UTXO-02; create UTXO-03 exactly once | OTS-03 final closure manifest | Reject stale/wrong UTXO-02, duplicate closure or post-closure activity |
| TR-C09 Record exception | Any nonterminal state | Authenticated source or explicitly unverified observation | Exception has timestamp/source and CALL_ID; no claim of successful transition | Append exception without changing UTXO state unless a separately defined transition applies | Exception event; included in phase manifest | Unverifiable observation is labelled UNVERIFIED; do not promote it to a valid state |
| TR-C10 Record complementary correction | Any state, including CLOSED | Institutionally authorized correction authority | Correction references original event/hash and reason; sealed source retained | Append correction/addendum; no UTXO resurrection, replacement or call reopening | New correction record linked to original and authorizing authority | Reject silent overwrite, unlinkable correction or unauthorized edit |

## 4. Agent-availability transitions

| ID | Input state / UTXO | Authorized actor | Preconditions | Action and output | Evidence | Failure behavior |
|---|---|---|---|---|---|---|
| TR-A01 Set ONLINE | OFFLINE, PAUSED or reconciled UNKNOWN | Operator plus institutional readiness authority | Explicit ONLINE action; valid credentials; readiness and eligibility confirmed | Create one fresh AGENT_AVAILABILITY output | Availability event and output record | No output if readiness, identity or freshness is not verified |
| TR-A02 Reserve call | AVAILABLE output unconsumed | Institution's assignment authority | Call is eligible and unassigned; agent is eligible; both current state checks pass | Consume AVAILABLE output once and create assignment reservation atomically | Assignment event linked to both entities | Concurrent loser leaves its output unconsumed; reject if either side already changed |
| TR-A03 Accept assignment | RESERVED | Assigned operator | Assignment ID and AGENT_ID match; reservation current | Append acceptance; transition agent to ACCEPTED | Authenticated acknowledgement event | Reject acknowledgement by another operator or stale assignment |
| TR-A04 Begin handling | ACCEPTED | Institution/operator | Handling actually begins | Transition agent to OCCUPIED | Handling-start event | Do not infer OCCUPIED from mere call assignment |
| TR-A05 Release after handling | OCCUPIED | Operator and institution | Call/task handling ended and release conditions checked | Transition to RELEASE_PENDING | Release-request event | No automatic AVAILABLE output |
| TR-A06 Return ONLINE | RELEASE_PENDING | Operator plus institution | Explicit ONLINE selection and fresh readiness confirmation | Create a new AVAILABLE output | New availability output and event | Reject if operator remains busy, paused, signed out or unknown |
| TR-A07 Return OFFLINE/PAUSED | AVAILABLE or RELEASE_PENDING | Operator/institutional authority | Explicit state change; if AVAILABLE, output is current | Consume/revoke AVAILABLE output and record OFFLINE/PAUSED | Revocation event and consumed output reference | If output state is uncertain, quarantine and do not assign |

## 5. Atomic assignment rule

An assignment links two separate single-use domains: one eligible call's assignment slot and one agent's AVAILABLE output. It is not a fourth call UTXO and does not change the three-call-UTXO model.

The authoritative institution MUST commit the following as one logical transaction:
1. verify that the call has no active assignment;
2. verify that the agent's AVAILABLE output exists and is unconsumed;
3. verify institution/jurisdiction eligibility and actor authority;
4. consume the agent output;
5. reserve the call assignment slot and append the assignment event;
6. commit all effects or none.

A unique constraint on active assignment per CALL_ID (or equivalent compare-and-set) and a conditional consume of the availability outpoint are required. Process-local locking alone is insufficient across processes or database connections.

## 6. OTS evidence rule

OTS is a timestamp evidence channel, not a transition authority. The phase commitment is created durably with its manifest/outbox record; submission and confirmation occur asynchronously.

- OTS-01: commitment for receipt of the incoming request only.
- OTS-02: commitment for operator acceptance and initial-protocol evidence. It records COMPLETED, ACCEPTED_PROTOCOL_INCOMPLETE or NOT_REACHED as applicable.
- OTS-03: final communication-closure manifest.

The phase boundaries are specified by the source documents: OTS-01 timestamps receipt; OTS-02 timestamps operator acceptance plus initial protocol; OTS-03 timestamps the development/closure record. A committed manifest is immutable. Any later manifest must be linked and must not rewrite a prior commitment.

## 7. Cross-centre transfer boundary

Cross-centre transfer remains disabled as an ERX-authorized multi-institutional transition until the sending authority, receiving authority, jurisdiction checks, acknowledgement, responsibility handoff, failure/reversal handling, and reconciliation protocol are approved.

The no-answer/contact-outcome issuance rule is also unresolved under ERX-SOURCE-CONFLICTS-001 / SC-01. The transition catalogue's TR-C02 must be finalized only after LAEV selects Option A or Option B and the corresponding retry/rerouting semantics. A receiving centre's unverified message cannot consume the sending institution's output. Existing telephone/dispatch fallback continues independently.

## 8. Traceability and acceptance

- WP-1.3 of ERX-WP-PHASE-1-001.
- ERX-UTXO-ENGINE-001 and ERX-STATE-MACHINES-001.
- ERX-ADR-001 through ERX-ADR-008, within their approved scope.
- Required special scenarios in WP-1.4 and minimum invariants in WP-1.5.

WP-1.3 remains DRAFT / REVIEW REQUIRED until every Roadmap transition is cross-referenced to source clauses and LAEV resolves SC-01 (UTXO-02 no-response semantics), retry/rerouting, assignment binding and remaining authority decisions.

---
End of ERX-TRANSITIONS-001.
