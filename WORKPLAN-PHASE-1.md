# ERX-WP-PHASE-1-001
## Phase 1 Workplan — Normative Closure and State Model

| Field | Value |
|---|---|
| Document ID | ERX-WP-PHASE-1-001 |
| Version | 1.0.0 |
| Status | APPROVED TO START / IN_PROGRESS |
| Project | ERX byLAEV — 911 Double-Spend System |
| Phase | 1 — Normative Closure and State Model |
| Design and approval authority | LAEV |
| Governing source | `docs/### ERX-ROADMAP-001.pdf` v1.0, Phase 1 |
| Authorization | LAEV's explicit instruction to proceed to Phase 1, 2026-11-29 |
| Predecessor | Phase 0 — COMPLETED / ACCEPTED WITH CONTROLLED DEFERRALS |

## 1. Purpose

Define ERX's institutional single-use state model unambiguously before implementation of ERX Core. This workplan converts the five Phase 1 activities in ERX-ROADMAP-001 into controlled work, deliverables, evidence and acceptance gates.

This phase is normative and model-defining. It does not authorize production code, live 911 integration, operational deployment, multi-institutional finality, or Phase 2.

## 2. Governing architecture boundaries

1. ERX is not a coin or monetary ledger in this project. UTXO denotes a uniquely consumable authorization/state output.
2. The communication-call lifecycle and agent-availability lifecycle are separate state machines.
3. A call UTXO must never be used as a substitute for an agent-availability UTXO.
4. Consumption and creation must be logically atomic; retries must be idempotent.
5. Historical consumed states and event records remain auditable.
6. OTS, external timestamping and synchronization are asynchronous evidence processes; they must not delay emergency handling or call closure.
7. ERX must not interfere with telephone routing, emergency answering or dispatch.
8. Institutional authority remains local to each institution. Cross-centre transfer is not enabled until its authority, acceptance and reconciliation rules are defined.
9. No distributed consensus or blockchain infrastructure is presumed necessary; the technical response to the Roadmap explicitly recommends local atomic transactions for institutional operations.

## 3. Work packages and deliverables

### WP-1.1 — Institutional UTXO definition
**Status:** IN_PROGRESS

Define every Roadmap field and distinguish the event document from the transactional UTXO record.

Required fields:
- UTXO_ID
- CALL_ID or corresponding entity identifier
- STAGE_ID
- OUTPUT_TYPE
- PREVIOUS_UTXO_ID, when applicable
- DOCUMENT_HASH
- ISSUER_ID
- AUTHORIZATION_REFERENCE
- CREATION_EVENT
- CONSUMPTION_STATUS
- CREATION_TIME
- CONSUMPTION_REFERENCE

Deliverable: `docs/phase-1/ERX-UTXO-ENGINE-001.md` (normative data/consumption model; not software implementation).

### WP-1.2 — Independent state machines
**Status:** IN_PROGRESS

Specify two distinct machines.

**Communication:** Reception, Contact, Development, Closure, Exceptions, Complementary Corrections.

**Agent availability:** Available, Reserved/Assigned, Accepted, Occupied, Release Pending, Available Again, Paused/Unavailable, Unknown/Pending.

Names, state meanings, terminal states and transition rules require explicit normative disposition.

Deliverable: `docs/phase-1/ERX-STATE-MACHINES-001.md`.

### WP-1.3 — Valid transition catalogue
**Status:** NOT_STARTED

For each transition specify: input state consumed, authorized actor, preconditions, event/action, output UTXO, evidence document, and failure behavior.

Deliverable: `docs/phase-1/ERX-TRANSITIONS-001.md`.

### WP-1.4 — Special and failure scenarios
**Status:** NOT_STARTED

At minimum resolve:
- Two agents attempt to accept the same call.
- One agent receives two simultaneous assignments.
- A call is transferred to another centre.
- Connectivity is interrupted.
- The centre does not respond.
- ERX becomes unavailable.
- An old backup is restored.
- Messages/events are retransmitted.
- A call receives multiple complementary events.

Deliverable: `docs/phase-1/ERX-EXCEPTIONS-001.md`.

### WP-1.5 — Formal invariants
**Status:** NOT_STARTED

At minimum specify and test the normative meaning of:
- A state can be consumed only once.
- A valid transition requires a current unconsumed input.
- Consumed state remains in history.
- Repeated operation does not create a second transition.
- A closed session cannot become active again.
- An agent availability output cannot support incompatible assignments.
- A correction cannot mutate a sealed historical event.
- Every transition preserves provenance.
- An unauthorized actor cannot create a valid state.
- Recovery cannot resurrect consumed states or revoked credentials.

Deliverable: `docs/phase-1/ERX-INVARIANTS-001.md`.

## 4. Required traceability

Every normative rule must link to:
1. its Roadmap clause;
2. the relevant supplied source (ERX-PROT-001, ERX-ATLAS-001, UTXO-911-001) or an explicitly marked new LAEV decision;
3. its state/transition/invariant identifier;
4. its exception and failure behavior;
5. its acceptance test or evidence requirement.

No source conflict may be silently resolved. Record the competing source statements, impact, and proposed disposition for LAEV approval. The Phase 1 conflict register is docs/phase-1/ERX-SOURCE-CONFLICTS-001.md; SC-01 (UTXO-02 issuance when no operator answers) is OPEN and requires LAEV decision.

## 5. Acceptance gate for Phase 1

Phase 1 is complete only when:
- all required UTXO fields are defined and assigned to event document vs transaction record;
- both independent state machines have complete state definitions and terminal/exception behavior;
- every critical transition has input, authority, conditions, action, output, evidence and failure handling;
- all Roadmap special scenarios have explicit deterministic dispositions;
- all minimum invariants have unambiguous definitions and verification criteria;
- normative conflicts and open decisions are recorded and explicitly dispositioned;
- the complete Phase 1 package is cross-referenced and accepted by LAEV.

A draft, repository commit or completed checklist alone is not acceptance. Independent institutional/legal approval is not implied.

## 6. Out of scope

- ERX Core implementation and database schema deployment (Phase 2/4 as sequenced by Roadmap).
- Production cryptographic selection, canonical JSON profiles and key lifecycle (Phase 2).
- Institutional adapters, telephone/CAD integration and live emergency routing.
- Operational multi-centre transfer until its institutional authority protocol is accepted.
- Distributed consensus, token issuance, mining or monetary behavior.
- OTS availability as a precondition to call handling.
- Pilot, shadow operation, homologation or production deployment.

## 7. Current execution status

| Activity | Status | Exit evidence |
|---|---|---|
| Phase 1 authorization and initiation | COMPLETED | Initiation record |
| WP-1.1 UTXO definition | DRAFTED — REVIEW REQUIRED | ERX-UTXO-ENGINE-001 v0.1.0 |
| WP-1.2 State machines | DRAFTED — REVIEW REQUIRED | ERX-STATE-MACHINES-001 v0.1.0 |
| WP-1.3 Transition catalogue | DRAFTED — REVIEW REQUIRED | ERX-TRANSITIONS-001 v0.1.0 |
| WP-1.4 Special scenarios | DRAFTED — REVIEW REQUIRED | ERX-EXCEPTIONS-001 v0.1.0 |
| WP-1.5 Invariants | DRAFTED — REVIEW REQUIRED | ERX-INVARIANTS-001 v0.1.0 |\n| Source conflict SC-01 | OPEN — LAEV DECISION REQUIRED | ERX-SOURCE-CONFLICTS-001 v0.1.0 |

**Phase 1 status: IN_PROGRESS.** WP-1.1 through WP-1.5 have draft documents, not accepted deliverables. SC-01 is an open source conflict; assignment binding, institutional authority, no-answer/retry policy, recovery freshness and cross-centre rules remain open. No Phase 1 completion or Phase 2 authorization is claimed.
