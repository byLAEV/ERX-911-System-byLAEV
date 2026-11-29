# ERX-STATE-MACHINES-001
## Independent Communication and Agent-Availability State Machines

| Control field | Value |
|---|---|
| Document ID | ERX-STATE-MACHINES-001 |
| Version | 0.1.2 |
| Status | WORKING DRAFT — WP-1.2 — REVIEW REQUIRED |
| Project | ERX byLAEV — 911 Double-Spend System |
| Phase / Work Package | Phase 1 — WP-1.2 |
| Draft preparation | AI-assisted drafting using the controlled project sources |
| Design and approval authority | LAEV / byLAEV |
| Prepared | 2026-11-29 |
| Governing plan | ERX-WP-PHASE-1-001 v1.0.0 |
| Predecessor | Phase 0 — COMPLETED / ACCEPTED WITH CONTROLLED DEFERRALS |

## 1. Purpose

This document defines the draft state vocabulary and lifecycle boundaries for the two independent ERX state machines required by ERX-ROADMAP-001:

1. The lifecycle of an individual emergency communication.
2. The availability lifecycle of an individual human operator/agent.

The separation is mandatory. The call lifecycle and agent availability lifecycle are related by authenticated assignment events, but neither machine substitutes for the other. A call UTXO is not an agent-availability UTXO, and an availability UTXO is not a call-stage UTXO.

This is a normative-model draft for WP-1.2. It does not claim that every state name below has received final approval. Proposed detailed transitions and failure rules are completed in WP-1.3 and WP-1.4.

## 2. Governing sources and decision boundary

This draft applies:
- ERX-ROADMAP-001 v1.0, Phase 1, sections 1.2–1.5.
- ERX-PROT-001 v1.1, especially the three-stage call lifecycle, uniqueness, history, correction and exception rules.
- ERX-ATLAS-001 v1.1, Plates 01–04.
- UTXO-911-001 v1.0, sections 1–8.
- Technical Response to ERX-ROADMAP-001 (version not stated).
- ERX-ADR-001 v0.6.0, ERX-ADR-002 v0.4.0, ERX-ADR-003 v0.5.0, ERX-ADR-004 v0.4.0, ERX-ADR-005 v0.4.0 and ERX-ADR-006 v0.4.0, all adopted by LAEV with stated scope limitations.
- ERX-WP-0.8-CLARIFICATION-001 v1.1.0 and UTXO-911-001-ERRATA-001 v1.0.0.

The adopted decisions control the three call-stage output count and the separate availability lifecycle. The Roadmap's richer availability vocabulary is retained in this draft for explicit disposition; it must not be collapsed into the prototype's reduced AVAILABLE/BUSY/OFFLINE fields without approval.

## 3. Machine A — 911 communication lifecycle

### 3.1 Governing model

Each admitted communication is represented by one CALL_ID and SESSION_ID, one append-only ordered event log, three fixed phase-manifest/evidence slots and no more than three call-stage UTXO output types:

- UTXO-01 — CALL_INGRESS: incoming request and authorized transfer.
- UTXO-02 — CALL_PROTOCOL: the operator's initial protocol actually completed.
- UTXO-03 — CALL_CLOSURE: mandatory terminal communication closure on device-to-center disconnect.

The state labels in this section describe the communication's operational progression. They do not each create a UTXO. Events such as routing attempts, location updates, agent assignment, declaration, dialogue, dispatch references, reconnect attempts and technical incidents are recorded in the ordered call log; they do not mint additional call UTXOs.

### 3.2 Draft state definitions

| State / condition | Meaning | UTXO relationship | Exit condition |
|---|---|---|---|
| RECEIVED | A unique incoming request has reached an authorized ERX ingress and has been admitted | UTXO-01 is created and initially unspent | Authorized transfer is accepted, or communication terminates before acceptance |
| TRANSFER_PENDING | ERX is awaiting an authenticated result from the authorized regional destination | UTXO-01 remains unspent unless a terminal closure consumes it | Authenticated acceptance, failed/timeout attempt with retry/fallback, or terminal disconnect |
| TRANSFER_ACCEPTED | The authorized receiving destination has successfully accepted the call transfer | UTXO-01 is consumed once; transfer acceptance is an event, not a fourth UTXO | Actual operator contact/protocol, or terminal disconnect |
| CONTACT / OPERATOR_PROTOCOL | The authorized operator answers and performs the prescribed initial presentation and protocol | UTXO-02 is created only after the defined protocol completion criteria are met | Protocol completion; if not completed, the phase outcome is NOT_REACHED at closure |
| PROTOCOL_COMPLETED | The operator has completed the required greeting/presentation and begun the caller's declaration/intake | UTXO-02 exists and is unspent | Development events continue until communication disconnect |
| DEVELOPMENT | The communication is in progress; the log records declaration, dialogue, questions, responses, location updates, actions, transfer events and other authorized details | No additional call UTXOs are created for development sub-events; UTXO-02 remains the phase state where created | Communication disconnect |
| CLOSURE | A device-to-center disconnect/terminal communication event has occurred | UTXO-03 is created once; prior stages are recorded COMPLETED or NOT_REACHED | Terminal |
| CLOSED | The communication session is terminal and cannot be reactivated | UTXO-03 is the terminal call-stage output | No reopening; any later factual correction is a linked complementary record |

The exact transaction/input mapping behind the state changes is not fully specified by the existing adopted decisions. In particular, the closure after successful transfer but before operator protocol must be resolved by WP-1.3: UTXO-01 has already been consumed, UTXO-02 was never created, and UTXO-03 must still be created without inventing a fourth call UTXO or fabricating a predecessor.

### 3.3 Phase outcomes and terminal closure

The closure record must truthfully express whether each earlier stage occurred:

| Closure circumstance | Phase 01 outcome | Phase 02 outcome | Required terminal result |
|---|---|---|---|
| Disconnect before authorized transfer acceptance | RECEIVED_NOT_TRANSFERRED | NOT_REACHED | UTXO-03 and OTS-03; UTXO-01 is consumed by the authorized terminal closure/cancellation path |
| Transfer accepted, disconnect before operator answers or completes protocol | TRANSFER_ACCEPTED | NOT_REACHED | UTXO-03 and OTS-03; no UTXO-02 is created; OTS-02 timestamps the NOT_REACHED manifest |
| Operator completes protocol, then disconnects | TRANSFER_ACCEPTED | COMPLETED | UTXO-03 and OTS-03; UTXO-02 is consumed once |
| Disconnect during an incomplete protocol | TRANSFER_ACCEPTED | NOT_REACHED unless the adopted completion conditions were actually met | UTXO-03 and OTS-03; record only milestones that actually occurred |

A call's telephone communication closure is not equivalent to closure of the emergency incident, dispatch event or CAD case. The operational incident may continue after the communication session has ended.

### 3.4 Exceptions and complementary corrections

Exceptions are recorded as event outcomes or operational conditions unless an approved transition explicitly changes a UTXO. They must not silently introduce extra call outputs.

- **Transfer failed / timeout:** record the attempt and outcome. Do not mark transfer accepted or spend UTXO-01 as a successful transfer. Preserve institution-approved emergency fallback. A retry of the same request is idempotent.
- **No operator response:** do not create UTXO-02. The call remains in its actual communication condition until a terminal disconnect or a separately authorized operational action. Never fabricate a protocol event.
- **ERX unavailable:** official telephone reception, answering, dispatch and emergency fallback remain independent. ERX unavailability must not reject or delay the emergency call. Later reconciliation must not fabricate timestamps or replay an already consumed state.
- **Disconnect:** create one terminal UTXO-03 when ERX has received sufficient authenticated evidence of the device-to-center disconnect. If ERX did not receive the incoming request/event at all, the system cannot claim to have recorded it; the observability limitation must be explicit.
- **Retransmission:** same event identity plus same request returns the original result; reuse of the identity with different content is rejected and preserved for investigation.
- **Multiple complementary events:** append each event with its own stable identity and sequence/hash linkage. They do not create new call-stage UTXOs.
- **Correction after closure:** never edit or replace a sealed manifest or historical event. Append a linked correction/complementary record with its reason, author/issuer, time and reference to the original. Exact correction packaging is a WP-1.3/WP-1.4 decision.
- **Inter-center transfer:** no independent center may assume authoritative handling merely by receiving a message. Cross-center transfer requires authenticated origin and destination, authority to transfer, destination acceptance and reconciliation. If those conditions are not available, multi-center finality remains disabled; native emergency handling/fallback remains authoritative.

## 4. Machine B — agent availability lifecycle

### 4.1 Governing model

Agent availability is an independent lifecycle. A fresh single-use AGENT_AVAILABLE output is issued only after an explicit ONLINE choice by the operator and institutional confirmation that the agent is eligible and ready to receive a new call. Assignment consumes that availability output exactly once.

UTXO-03 closes the preceding communication. The system then checks the separate agent-availability lifecycle. If the operator remains available and the institution confirms readiness, a fresh AGENT_AVAILABLE output starts the next waiting-for-call cycle. If the operator is busy, paused, offline or otherwise not ready, no new availability output is issued. A new call is assigned only by consuming that fresh availability output once.

Only AVAILABLE represents a spendable availability output. Other availability states describe operational conditions and do not imply that an AVAILABLE UTXO exists.

### 4.2 Draft state definitions

| State | Meaning | Availability UTXO condition | Exit condition |
|---|---|---|---|
| UNKNOWN / PENDING | Status is absent, stale, inconsistent or cannot be confirmed | No spendable AVAILABLE output | Reconcile with authoritative institutional status; otherwise remain unavailable to ERX assignment |
| AVAILABLE | Agent has explicitly selected ONLINE and the institution confirms eligibility/readiness | One fresh unspent AGENT_AVAILABLE output exists | Assignment/reservation consumes it once, or authorized pause/offline/revocation removes eligibility |
| RESERVED / ASSIGNED | A specific assignment has claimed the agent | The AVAILABLE output has been consumed; no second assignment may use it | Assignment accepted/rejected/expired according to rules still to be specified |
| ACCEPTED | The agent has acknowledged the assignment | No AVAILABLE output for another call | Operator begins handling or the assignment is safely cancelled/released under authority |
| OCCUPIED | Agent is actively handling a call | No AVAILABLE output | Communication/session ends and operational release begins |
| RELEASE_PENDING | Call communication has ended; the system checks the operator's current availability/readiness independently of the call closure | No AVAILABLE output until readiness is confirmed | If still available and institutionally ready, issue a fresh AGENT_AVAILABLE output and enter AVAILABLE_AGAIN; otherwise remain unavailable/paused as appropriate |
| AVAILABLE_AGAIN | The prior call is closed and the operator remains available, or has explicitly returned ONLINE, with institutional readiness confirmed | A new single-use AGENT_AVAILABLE output is issued for the next waiting-for-call cycle; it is a new authorization, not a restored spent output | Next assignment consumes the new output |
| PAUSED / UNAVAILABLE | Operator or institution has paused/disabled eligibility | No spendable AVAILABLE output | Explicit return to service and institutional confirmation |

The state names RESERVED/ASSIGNED, ACCEPTED, OCCUPIED, RELEASE_PENDING and AVAILABLE_AGAIN preserve the Roadmap's required vocabulary. Their exact operational separation, lease/expiry semantics and transition authority remain subject to the transition catalogue and LAEV disposition. The adopted ERX-ADR-002 defines the core requirement: AVAILABLE is single-use; assignment consumes it; BUSY/OFFLINE/PAUSED/UNKNOWN/STALE must not produce spendable availability; and call closure alone does not reissue it.

### 4.3 Availability output rules

1. The output belongs to the agent identity and the institution that controls the availability decision.
2. It is not linked as a successor call UTXO and is not included in the three call OTS phase slots.
3. One AVAILABLE output authorizes at most one assignment.
4. An assignment attempt that loses a concurrency race must fail without changing the winner's assignment or issuing a second AVAILABLE output.
5. Explicit OFFLINE, PAUSED, BUSY, signed-out, stale or unknown status means no spendable AVAILABLE output.
6. Re-entry into AVAILABLE requires a new issuance after explicit ONLINE choice and institutional readiness; a consumed output is never unspent/revived.
7. A stale backup cannot restore an already consumed/revoked availability output.
8. If status cannot be established, ERX fails closed for its own new assignment authorization while official emergency dispatch/routing remains available.

## 5. Relationship between the two machines

The machines are independent but interact through a controlled assignment event:

- The call machine records an incoming call and its authorized institutional destination.
- The agent machine identifies whether an individual operator has a current AVAILABLE output.
- An assignment must consume the selected operator's AVAILABLE output once.
- The assignment and operator identity are recorded as events linked to the relevant CALL_ID/SESSION_ID; assignment does not create a fourth call-stage UTXO.
- The operator moves through assignment/acceptance/occupation/release states independently of the call's three UTXO stages.
- On communication closure, UTXO-03 terminates the communication. The agent lifecycle independently evaluates whether the operator remains available and institutionally ready.
- If readiness is confirmed and the operator remains available, a fresh AGENT_AVAILABLE output is issued and the operator returns to the waiting-for-next-call cycle. If not, no spendable availability output exists.
- The next incoming call assignment consumes that fresh availability output once.

The exact transaction that associates a call with an agent, and the authority that serializes competing assignments, must be specified in WP-1.3. This draft does not assert that a call-stage UTXO is used for an assignment if the adopted three-call-UTXO model does not provide such an output.

## 6. State-machine safety principles

The following rules apply across both state machines:

1. A transition is valid only when its current state and required authorization are verified.
2. One spendable UTXO can be consumed once only.
3. A terminal communication state is never reopened.
4. A consumed availability output cannot authorize a second or simultaneous assignment.
5. State transitions and related durable event records are atomic within the authoritative transaction boundary.
6. Retries are idempotent; a duplicate event cannot create a second transition.
7. Historical states and events remain auditable.
8. Corrections append a linked record and never mutate a sealed event or phase manifest.
9. Unknown or stale agent availability does not authorize assignment.
10. OTS submission, OTS confirmation and Bitcoin anchoring are asynchronous evidence processes, not state-machine gates.
11. ERX failure cannot block official 911 telephone reception, answering, dispatch or institutional fallback.
12. A local single-institution state machine does not imply global finality across disconnected institutions.

## 7. Open items for WP-1.3 and WP-1.4

| ID | Open item | Required disposition |
|---|---|---|
| STATE-OPEN-01 | Exact UTXO transaction/input mapping for UTXO-03 after UTXO-01 has been consumed by transfer acceptance and UTXO-02 was never created | WP-1.3 — critical; preserve exactly three call outputs and truthful NOT_REACHED phase |
| STATE-OPEN-02 | Exact event that qualifies as successful destination acceptance and consumes UTXO-01 | WP-1.3; map authority, preconditions, evidence and failure behavior |
| STATE-OPEN-03 | Whether RESERVED and ASSIGNED are one state or distinct states | WP-1.3 and explicit LAEV review |
| STATE-OPEN-04 | Meaning of ACCEPTED in the agent cycle: operator acknowledgement, receiving-center acceptance or both as distinct events | WP-1.3; prevent semantic collision with transfer acceptance |
| STATE-OPEN-05 | Conditions and authority for assignment cancellation, timeout, release and re-issuance | WP-1.3 / WP-1.4 |
| STATE-OPEN-06 | Lease/expiry and status refresh rules for AVAILABLE outputs | WP-1.3; do not infer timeouts |
| STATE-OPEN-07 | Cross-center transfer authority, ownership handoff, partition behavior and reconciliation | WP-1.4 and later institutional gates; no multi-center finality yet |
| STATE-OPEN-08 | Recovery after stale backup and monotonic journal/checkpoint reconciliation | WP-1.4; no resurrection of consumed states |
| STATE-OPEN-09 | Formal correction-record structure after call closure | WP-1.3 / WP-1.4; preserve sealed history |
| STATE-OPEN-10 | Exact condition when ERX never observes an ingress or disconnect event | WP-1.4; state the observability limit and fallback responsibility |

## 8. Scope exclusions

This state-machine draft does not authorize:
- Production ERX Core implementation or database schema deployment.
- Live telephone, CAD, location or dispatch integration.
- Multi-institutional finality, distributed consensus or a shared global UTXO database.
- Production credentials, certificates or cryptographic signature profiles.
- OTS/Bitcoin availability as a condition for call handling.
- Pilot, shadow operation, homologation or production deployment.

## 9. Review and acceptance

WP-1.2 requires LAEV review of the state names, state meanings, terminal behavior and separation of the two machines. The open items in section 7 must be carried into WP-1.3/WP-1.4 and must not be treated as settled merely because they appear in this draft.

This document becomes an accepted normative baseline only after explicit LAEV approval of its exact version and disposition of any open item that affects the state model. A commit or checklist completion alone is not acceptance.

## 10. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-11-29 | Initial Phase 1 WP-1.2 draft based on the Roadmap, foundational protocol/atlas, adopted ADRs and existing prototype boundaries |
| 0.1.1 | 2026-11-29 | Added drafting provenance and clarified that agent-state vocabulary remains subject to LAEV disposition |
| 0.1.2 | 2026-11-29 | Incorporated automatic disconnect-triggered closure and conditional issuance of a fresh agent-availability output for the next waiting-for-call cycle |

---
End of ERX-STATE-MACHINES-001.
