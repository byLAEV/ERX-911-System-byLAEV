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
| TR-C02 Accept destination transfer | UTXO-01 unconsumed; call RECEIVED | Authenticated receiving destination | Destination is authorized for this call; exact UTXO-01 current and unspent | Consume UTXO-01 once; append TRANSFER_ACCEPTED event; no fourth call UTXO | Transfer-acceptance event linked to phase-01 manifest | Reject wrong destination, stale outpoint, replay or duplicate acceptance; do not claim acceptance |
| TR-C03 Assign available operator | Call transferred/eligible; one AVAILABLE agent UTXO | Institution's authorized assignment function | Call assignment slot is unassigned; agent AVAILABLE output current; operator eligible for the institution/jurisdiction | Atomically consume agent AVAILABLE output and reserve one assignment for this call; no new call-phase UTXO | Assignment event links CALL_ID, SESSION_ID, AGENT_ID, assignment ID and consumed availability outpoint | Exactly one assignment wins; losing concurrent assignment has no effect and must not consume the losing agent's availability output |
| TR-C04 Complete operator initial protocol | TRANSFER_ACCEPTED; authorized assignment/operator reference; no UTXO-02 yet | Authenticated assigned human operator | Operator is the assigned operator; greeting/identification protocol completed; caller intake actually started | Append protocol-completion event; create UTXO-02 exactly once | Phase-02 manifest with operator and protocol references; OTS-02 | Reject unassigned/wrong operator, incomplete greeting/intake, duplicate or post-closure action; no UTXO-02 |
| TR-C05 Record intermediate call event | Any nonterminal call state | Authorized actor/source for event type | Event is attributable and scoped to CALL_ID; event identity unique | Append location, dialogue, routing, dispatch or other permitted event; no call UTXO created | Append-only event log; included in next relevant manifest | Mark unverified source as unverified; reject mutation or event after sealed closure except linked correction |
| TR-C06 Close before destination acceptance | UTXO-01 unconsumed; call RECEIVED | Authorized closure event source under institutional policy | Actual caller-to-center communication disconnect/terminal event is established | Consume UTXO-01; create UTXO-03 exactly once; do not create UTXO-02 | Phase-02 manifest NOT_REACHED; final phase-03 closure manifest and OTS-03 | If disconnect is uncertain, record exception and do not falsely close; no operator identity/protocol may be invented |
| TR-C07 Close after destination acceptance, before protocol completion | TRANSFER_ACCEPTED; no UTXO-02 | Authorized closure event source | Actual communication disconnect/terminal event established | Create UTXO-03; do not create UTXO-02; preserve phase-01 acceptance event | OTS-02 manifest NOT_REACHED; OTS-03 final closure | Reject fabricated protocol completion; closure is not CAD incident closure |
| TR-C08 Close after protocol completion | UTXO-02 unconsumed; call PROTOCOL_COMPLETED | Authorized closure event source | Actual communication disconnect/terminal event established | Consume UTXO-02; create UTXO-03 exactly once | OTS-03 final closure manifest | Reject stale/wrong UTXO-02, duplicate closure or post-closure activity |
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

- OTS-01: commitment for the incoming/transfer phase manifest. The manifest must distinguish request received from destination transfer accepted; it must not be silently rewritten after anchoring.
- OTS-02: commitment for protocol completion, or NOT_REACHED when closure occurs before protocol completion.
- OTS-03: final communication-closure manifest.

The exact point at which a phase-01 manifest becomes final, given that transfer acceptance occurs after initial receipt, is an explicit implementation/specification decision still requiring reconciliation. A single immutable OTS commitment cannot attest to later facts that were not present when it was created; later facts require a separately linked manifest version/commitment or a pre-defined phase-01 sealing point. This must be resolved before Phase 1 acceptance.

## 7. Cross-centre transfer boundary

Cross-centre transfer remains disabled as an ERX-authorized multi-institutional transition until the sending authority, receiving authority, jurisdiction checks, acknowledgement, responsibility handoff, failure/reversal handling, and reconciliation protocol are approved. A receiving centre's unverified message cannot consume the sending institution's output. Existing telephone/dispatch fallback continues independently.

## 8. Traceability and acceptance

- WP-1.3 of ERX-WP-PHASE-1-001.
- ERX-UTXO-ENGINE-001 and ERX-STATE-MACHINES-001.
- ERX-ADR-001 through ERX-ADR-008, within their approved scope.
- Required special scenarios in WP-1.4 and minimum invariants in WP-1.5.

WP-1.3 remains DRAFT / REVIEW REQUIRED until every Roadmap transition is cross-referenced to source clauses and LAEV resolves the phase-01 OTS sealing question and all source conflicts.

---
End of ERX-TRANSITIONS-001.
