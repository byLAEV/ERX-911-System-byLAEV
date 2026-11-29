# ERX-UTXO-ENGINE-001
## Institutional UTXO — Normative Data and Consumption Model

| Field | Value |
|---|---|
| Document ID | ERX-UTXO-ENGINE-001 |
| Version | 0.1.0 |
| Status | DRAFT — FOR LAEV REVIEW |
| Phase | 1 — Normative Closure and State Model |
| Work package | WP-1.1 |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Purpose and scope

This document defines the institutional meaning of a UTXO as a uniquely consumable authorization/state output. It is not a coin, monetary balance, Bitcoin transaction or proof of truth. It specifies the logical record, its relationship to event evidence, and the minimum consumption rules needed to prevent replay and double use.

This is a normative model draft. It does not authorize production code, live 911 integration, cryptographic profile selection, institutional deployment or Phase 2.

## 2. Controlling boundaries

1. Each call follows the adopted three-stage call model: UTXO-01 incoming request/authorized transfer; UTXO-02 only after the authorized operator completes the initial protocol; UTXO-03 communication closure on any disconnect.
2. OTS-01, OTS-02 and OTS-03 are phase evidence commitments. OTS-02 must timestamp a COMPLETED or NOT_REACHED phase-02 manifest. OTS submission and confirmation are asynchronous and never gate emergency handling.
3. Agent availability is a separate UTXO lifecycle, not a fourth call UTXO.
4. Call UTXOs and agent-availability UTXOs are different output types and cannot substitute for one another.
5. Consumption and successor creation are one atomic logical operation in the authoritative institutional store.
6. A consumed output remains in immutable history and cannot be restored by retry, backup rollback or message replay.
7. The institution's authorized telephone/CAD/emergency process remains operational if ERX or OTS is unavailable.

## 3. UTXO record

A UTXO record MUST contain the following logical fields:

| Field | Meaning | Required |
|---|---|---|
| UTXO_ID | Unique output identifier, derived from the transaction identity and output index or an equivalent collision-resistant identifier | Yes |
| CALL_ID / ENTITY_ID | Call or agent entity to which the output belongs | Yes |
| STAGE_ID | Normative phase/state stage | Yes |
| OUTPUT_TYPE | CALL_PHASE_01, CALL_PHASE_02, CALL_PHASE_03, or AGENT_AVAILABILITY | Yes |
| PREVIOUS_UTXO_ID | Consumed predecessor, where the transition has one | Conditional |
| DOCUMENT_HASH | Commitment to the associated event document/manifest; not the document itself | Yes |
| ISSUER_ID | Institutional authority or authorized actor issuing the output | Yes |
| AUTHORIZATION_REFERENCE | Verifiable reference to the authority/credential decision | Yes |
| CREATION_EVENT | Unique event identifier that caused creation | Yes |
| CONSUMPTION_STATUS | UNCONSUMED or CONSUMED; UNKNOWN is a fail-closed operational observation, not a valid spendable state | Yes |
| CREATION_TIME | Trusted institutional creation time and its clock/source metadata | Yes |
| CONSUMPTION_REFERENCE | Unique event/transaction reference that consumed this output | Conditional |

The record SHOULD additionally carry schema version, institution ID, jurisdiction ID, transaction ID, output index, creation-event hash, predecessor reference, and audit metadata. These fields do not replace the required fields above.

## 4. Event document versus transactional record

The event document records what the institution asserts happened: event type, call/session references, actor, institution, time, routing/endpoint references, available location provenance, protocol result, closure reason and evidence references.

The transactional UTXO record records the authority/state effect: output identity, type/stage, predecessor, issuer, authorization reference, creation event, consumption state and consumption reference.

The event document MUST NOT be treated as a spendable UTXO. A UTXO MUST NOT be treated as proof that the event's substantive contents are true. Identity/authentication, source evidence, event-log integrity and UTXO validity are separate verification dimensions.

## 5. Three call stages and evidence slots

### 5.1 UTXO-01 — Incoming request / authorized transfer

A unique incoming request creates the initial call output after the configured institutional ingress and destination authorization checks. It identifies the call and its pending transfer state. Authenticated acceptance by the authorized destination is an event within phase 1 and consumes UTXO-01 exactly once. It does not create a fourth call output.

OTS-01 commits the phase-01 manifest. The precise manifest update/commitment timing relative to transfer acceptance is an implementation detail requiring Phase 2 specification; the evidence record must not claim acceptance before it occurs.

### 5.2 UTXO-02 — Operator initial protocol completed

UTXO-02 exists only after the authorized human operator actually answers, identifies themselves, completes the prescribed introduction and begins caller intake. The event document and UTXO output must refer to the same call/session and authenticated operator. No operator protocol output may be fabricated for no-answer or early-disconnect cases.

OTS-02 always commits a phase-02 manifest. Its state is COMPLETED if the protocol occurred, or NOT_REACHED if it did not.

### 5.3 UTXO-03 — Communication closure

Any disconnect between caller device and 911 center triggers the unique closure output UTXO-03, including a disconnect before destination acceptance or before operator answer. The closure manifest records only events that occurred and marks uncompleted stages NOT_REACHED. It must never invent an operator, protocol, dialogue, declaration or action.

OTS-03 commits the final closure manifest. Communication closure is distinct from closure of the emergency incident/CAD case.

## 6. Agent-availability output

Agent availability is an independent lifecycle. An AVAILABLE output may be created only after the operator selects ONLINE and the institution confirms the agent is eligible and ready. Assignment consumes that availability output once. BUSY, OFFLINE, PAUSED, signed-out, stale or UNKNOWN must not produce an AVAILABLE output. This output is not counted among the three call UTXOs and does not add a call-phase OTS commitment.

## 7. Consumption and atomicity rules

A transition MUST:

1. identify the exact predecessor output, if applicable;
2. verify that the predecessor exists and belongs to the expected entity and output type;
3. verify that it is current and unconsumed;
4. authenticate the issuing actor and check institutional authority;
5. validate transition preconditions and the unique event/idempotency key;
6. consume the predecessor and create the successor, append the event, and persist the evidence-outbox entry in one atomic transaction where those effects belong to the same transition;
7. commit once, or roll back all effects;
8. return the prior result for an identical idempotent retry; reject reuse of the same event ID with different content;
9. retain consumed output and event history permanently according to institutional retention policy.

A compare-and-set/conditional update or equivalent database constraint MUST ensure that concurrent spend attempts have at most one winner. A process-local mutex alone is insufficient across multiple processes or database connections.

## 8. Failure and uncertainty

- Unauthorized ingress: do not issue a valid call UTXO; record a controlled rejection/observation through the institution's policy.
- Failed or unaccepted transfer: do not claim transfer completion.
- Disconnect before transfer acceptance: close the received request using UTXO-03; mark later phases NOT_REACHED.
- Disconnect after transfer acceptance but before operator protocol: create UTXO-03; do not create UTXO-02; OTS-02 records NOT_REACHED.
- Disconnect after protocol completion: consume UTXO-02 and create UTXO-03.
- OTS outage: keep the durable commitment pending; do not block call progress or closure.
- ERX unavailable: institutional emergency handling continues independently; recovery reconciles records without resurrecting consumed outputs.
- Unknown/stale state: fail closed for new ERX authorization and use institutional fallback; never infer AVAILABLE or unconsumed from missing evidence.

## 9. Open normative issue — transfer acceptance to operator protocol

The adopted three-output model consumes UTXO-01 on authenticated transfer acceptance, while UTXO-02 is created only after the operator completes the initial protocol. The interval between those events therefore has no spendable call output under the adopted model. The current prototype represents the accepted transfer as an append-only event and permits closure without inventing UTXO-02.

This is recorded as an explicit design boundary, not silently repaired. LAEV must confirm whether the interval is represented solely by the authenticated event/session record and institutional call state, or whether the normative three-output model requires a different transition interpretation. A fourth call UTXO MUST NOT be introduced without a new explicit LAEV decision.

## 10. Traceability

- ERX-ROADMAP-001 v1.0 — Phase 1, sections 1.1–1.5.
- UTXO-911-001 v1.0 and UTXO-911-001-ERRATA-001.
- ERX-ADR-001 through ERX-ADR-008, adopted scope-limited.
- ERX-WP-PHASE-1-001 v1.0.0.
- ERX-WP-0.8-CLARIFICATION-001 — three call UTXOs, three OTS commitments, early-disconnect closure and separate agent availability.

## 11. Acceptance status

WP-1.1 remains IN_PROGRESS. This draft defines the UTXO record and its boundaries but requires LAEV disposition of the open interval issue, field-level traceability completion and consistency review before acceptance.

---
End of ERX-UTXO-ENGINE-001.
