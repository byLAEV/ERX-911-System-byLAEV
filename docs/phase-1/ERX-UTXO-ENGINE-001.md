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

1. Each call follows the adopted three-output model: UTXO-01 records receipt of the request; authenticated acceptance by an identified authorized operator consumes UTXO-01 and creates UTXO-02; UTXO-02 remains the active call output through initial protocol and development; communication closure consumes the active call output and creates UTXO-03. If the call disconnects before acceptance, the early-closure path consumes UTXO-01 and creates UTXO-03 without inventing UTXO-02.
2. OTS-01, OTS-02 and OTS-03 are phase evidence commitments. OTS-02 commits the acceptance and initial-protocol evidence; its manifest status distinguishes COMPLETED, ACCEPTED_PROTOCOL_INCOMPLETE and NOT_REACHED. OTS submission and confirmation are asynchronous and never gate emergency handling.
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
| OUTPUT_TYPE | CALL_REQUEST, CALL_ACCEPTANCE, CALL_CLOSURE, or AGENT_AVAILABILITY | Yes |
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

### 5.1 UTXO-01 — Incoming request / receipt

A unique incoming request creates UTXO-01 after the configured institutional ingress checks. It identifies the call as received and awaiting the contact outcome. The event that consumes UTXO-01 and creates UTXO-02 is governed by SC-01 and must not be implemented as an assumed operator acceptance until LAEV resolves the conflict.

OTS-01 commits the receipt manifest only. Operator acceptance and initial protocol are committed in OTS-02; development and closure are committed in OTS-03.

### 5.2 UTXO-02 — Contact and initial-protocol outcome (SC-01 OPEN)

The governing source set contains two descriptions of the issuance condition for UTXO-02. ERX-ROADMAP-001 v1.0 section 4.3 and UTXO-911-001 v1.0 sections 2.5/3 describe UTXO-02 as the output created when an identified operator accepts the call. ERX-ATLAS-001 v1.0 LÁMINA 03 and ERX byLAEV v1.0 section 7 also describe JSON 02/UTXO-02 for a contact-attempt outcome that may include NO_RESPONSE or UNVERIFIED_CONTACT.

Until LAEV resolves SC-01 in ERX-SOURCE-CONFLICTS-001, this document records both interpretations without selecting one as approved:
- Option A: create UTXO-02 when an identified, institutionally authorized operator accepts the call; consume UTXO-01 and create UTXO-02 atomically.
- Option B: create UTXO-02 when the institutional contact attempt reaches a recorded outcome, including VERIFIED_CONTACT, UNVERIFIED_CONTACT or NO_RESPONSE; consume UTXO-01 and create UTXO-02 atomically.

Under either option, UTXO-02 represents the contact outcome and remains the active call output through initial protocol and development. JSON 02 links CALL_ID, SESSION_ID, institution/centre, operator identity when actually available, authentication result, protocol result, timestamps, incidents and the consumed UTXO-01. It must never invent an operator or conversation.

OTS-02 commits JSON 02 and the selected contact outcome. Retry/rerouting after NO_RESPONSE must be specified consistently with the selected option; it must not duplicate an acceptance or create multiple simultaneously spendable outputs.

### 5.3 UTXO-03 — Development and communication closure

UTXO-03 is created when the communication ends and consumes the active call output: UTXO-02 if a contact outcome has been recorded under the LAEV-approved SC-01 rule, or UTXO-01 if closure occurs before any UTXO-02 outcome exists. It consolidates the development and closure record for the call. The closure manifest records only events that occurred and marks uncompleted stages explicitly (NOT_REACHED or ACCEPTED_PROTOCOL_INCOMPLETE). It must never invent an operator, protocol, dialogue, declaration or action.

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
- Failed routing or unaccepted call: record the actual attempt outcome; create UTXO-02 only if the selected SC-01 policy requires it.
- Disconnect before any UTXO-02 contact outcome: close the received request using UTXO-03; mark later phases NOT_REACHED.
- Disconnect after operator acceptance but before initial protocol completion: consume UTXO-02 and create UTXO-03; OTS-02 records ACCEPTED_PROTOCOL_INCOMPLETE.
- Disconnect after initial protocol/development: consume UTXO-02 and create UTXO-03.
- OTS outage: keep the durable commitment pending; do not block call progress or closure.
- ERX unavailable: institutional emergency handling continues independently; recovery reconciles records without resurrecting consumed outputs.
- Unknown/stale state: fail closed for new ERX authorization and use institutional fallback; never infer AVAILABLE or unconsumed from missing evidence.

## 9. Implementation alignment requirement and source conflict (SC-01)

The current prototype creates UTXO-02 only in complete_operator_protocol, after the initial protocol checks pass. The source documents differ on whether UTXO-02 is issued at operator acceptance or at the recorded contact-attempt outcome, including no response (SC-01). After LAEV resolves SC-01, the implementation must issue UTXO-02 at the approved point and consume it at closure to create UTXO-03. No fourth call UTXO is introduced.

## 10. Traceability

- ERX-ROADMAP-001 v1.0 — Phase 1, sections 1.1–1.5.
- UTXO-911-001 v1.0 and UTXO-911-001-ERRATA-001.
- ERX-ADR-001 through ERX-ADR-008, adopted scope-limited.
- ERX-WP-PHASE-1-001 v1.0.0.
- ERX-WP-0.8-CLARIFICATION-001 — three call UTXOs, three OTS commitments, early-disconnect closure and separate agent availability.

## 11. Acceptance status

WP-1.1 remains DRAFT / REVIEW REQUIRED. The data model is defined, but field-level traceability, source cross-checking and consistency review remain before acceptance.

---
End of ERX-UTXO-ENGINE-001.
