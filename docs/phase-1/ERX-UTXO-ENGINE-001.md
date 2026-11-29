# ERX-UTXO-ENGINE-001
## Institutional UTXO Record and Consumption Model

| Control field | Value |
|---|---|
| Document ID | ERX-UTXO-ENGINE-001 |
| Version | 0.1.3 |
| Status | WORKING DRAFT — WP-1.1 — REVIEW REQUIRED |
| Project | ERX byLAEV — 911 Double-Spend System |
| Phase / Work Package | Phase 1 — WP-1.1 |
| Draft preparation | AI-assisted drafting using the controlled project sources |
| Design and approval authority | LAEV / byLAEV |
| Prepared | 2026-11-29 |
| Governing plan | ERX-WP-PHASE-1-001 v1.0.0 |
| Predecessor | Phase 0 — COMPLETED / ACCEPTED WITH CONTROLLED DEFERRALS |

## 1. Purpose

This document defines the institutional meaning and minimum record structure of an ERX UTXO before ERX Core implementation. It separates (a) an event or phase-evidence document from (b) the transactional output record that authorizes a single-use state transition.

The model is intended for a non-monetary institutional workflow. An ERX UTXO is not a coin, balance, monetary token, proof-of-work reward or claim of ownership over money. It represents a uniquely identified operational authorization/state output that may be consumed no more than once within its authorized transactional domain.

This is a Phase 1 specification draft. It does not select a production database, wire format, cryptographic algorithm, key-management scheme, JSON canonicalization profile or institutional credential technology.

## 2. Governing source set and interpretation

The specification is derived from the following controlled sources:

| Source | Version / status | Use in this document |
|---|---|---|
| ERX-ROADMAP-001 | v1.0 | Phase 1, sections 1.1–1.5: required UTXO fields, two state machines, transitions, exceptions and invariants |
| ERX-PROT-001 | v1.1 | Institutional actors, call sequence, uniqueness, atomicity, idempotency, history, corrections and verification |
| ERX-ATLAS-001 | v1.1 | Visual process representation and separation of UTXO state from OTS evidence |
| UTXO-911-001 | v1.0 | Three-stage 911 communication concept and separate availability lifecycle |
| Technical Response to ERX-ROADMAP-001 | Version not stated | Local atomic transactions, asynchronous evidence and no unnecessary distributed consensus |
| ERX-ADR-001 | v0.6.0, adopted by LAEV, scope-limited | Three call UTXO stages, early closure and NOT_REACHED outcomes |
| ERX-ADR-002 | v0.4.0, adopted by LAEV, scope-limited | Separate agent-availability UTXO lifecycle |
| ERX-ADR-003 | v0.5.0, adopted by LAEV, scope-limited | Three phase manifests, ordered call log and three OTS commitments |
| ERX-ADR-004 | v0.4.0, adopted by LAEV, scope-limited | Institutional endpoint, region, agent and workstation trust requirements |
| ERX-ADR-005 | v0.4.0, adopted by LAEV, scope-limited | Authorized call transfer and inter-center authority boundaries |
| ERX-ADR-006 | v0.4.0, adopted by LAEV, scope-limited | Atomicity, idempotency, append-only records and recovery constraints |
| ERX-ADR-008 | v0.4.0, adopted by LAEV, scope-limited | Initial single-institution authority and deferred consensus |
| ERX-WP-0.8-CLARIFICATION-001 | v1.1.0 | Three call UTXO / three OTS boundary |
| UTXO-911-001-ERRATA-001 | v1.0.0 | Clarifies that transfer acceptance is not a fourth call-stage UTXO |

Where earlier conceptual wording suggests a separate acceptance UTXO, the later LAEV-adopted clarification and errata govern the three-stage interpretation: transfer acceptance is an authenticated event within phase 01, not a fourth call UTXO. Original source documents remain preserved and are not silently rewritten.

The ADRs above are scope-limited architectural decisions. Their adoption does not approve the unresolved details identified in this draft or imply institutional authorization, certification or production readiness.

## 3. Core UTXO semantics

### 3.1 Output and consumption

An institutional UTXO is a uniquely addressable output in the authoritative ERX transaction store. At creation it is unspent. A valid authorized transition may consume it once. The consumption operation must be conditional on the output still being unspent and must be committed atomically with all state effects required by that transition.

A consumed output remains in the historical record. It is no longer eligible to authorize another transition. A failed or rejected attempt must not mark the input as consumed.

For the initial single-institution evaluation model, the authoritative institution-controlled ERX Core serializes competing spends through its transactional store. This is a local uniqueness guarantee within that authority boundary; it is not a claim of global uniqueness between independent databases or network partitions.

### 3.2 Call-stage output types

Each individual 911 communication uses the following three defined call-stage output types:

| Stage | Output type | Creation meaning | Consumption / terminal meaning |
|---|---|---|---|
| 01 | CALL_INGRESS | A unique incoming request has been admitted by a genuine institution-authorized receiving endpoint. It remains the active call output while routing/transfer and initial operator protocol are pending | Consumed once by the next actual call-stage transition: creation of CALL_PROTOCOL when the required initial operator protocol is established, or creation of CALL_CLOSURE if the authoritative communication disconnect occurs first |
| 02 | CALL_PROTOCOL | The real authorized operator has completed the required initial presentation/protocol and has begun intake of the caller's declaration | Created by consuming CALL_INGRESS; remains the active call output during the communication and is consumed once by the terminal disconnect event |
| 03 | CALL_CLOSURE | The device-to-center communication has disconnected and its terminal event and actual event history are recorded | Created by consuming whichever call-stage output is active at disconnect (CALL_INGRESS if protocol was never reached, otherwise CALL_PROTOCOL); terminal output; no reopening |

UTXO-02 is not created for a protocol that was not reached or completed. If the authoritative disconnect occurs before UTXO-02 exists, UTXO-01 remains the active unspent output and is consumed directly to create UTXO-03. If UTXO-02 exists, that output is consumed to create UTXO-03. The closure manifest records earlier phase outcomes as COMPLETED or NOT_REACHED. No operator, greeting, declaration, dialogue or action may be fabricated.

Transfer acceptance does not itself consume CALL_INGRESS and does not create an additional call-stage output. It is an authenticated event within phase 01. CALL_INGRESS remains active until the required operator protocol creates CALL_PROTOCOL, or the authoritative disconnect creates CALL_CLOSURE. Assignment, location updates, declaration, dialogue, dispatch references, individual screen inputs, retries, OTS updates and complementary events are events/references in the call log, not extra call UTXOs.

### 3.3 Three OTS phase commitments

The call format has three evidence slots: OTS-01, OTS-02 and OTS-03. Each anchors a commitment to its corresponding phase manifest after that manifest and the relevant event are durably recorded. OTS confirmation is asynchronous and is never a precondition for receiving, transferring, answering, dispatching, communicating or closing an emergency call.

OTS-02 exists even when the protocol was NOT_REACHED: it timestamps the phase-02 manifest that truthfully records NOT_REACHED. That does not create UTXO-02. OTS status is an evidence status, not a call state. A pending or unavailable OTS proof must not be reported as proof that the call or UTXO transition is invalid.

### 3.4 Separate agent-availability outputs

An agent-availability UTXO belongs to the agent lifecycle, not the call lifecycle. It is not a fourth call UTXO and does not consume one of the three call-phase OTS slots.

A fresh AVAILABLE output may be issued only when the agent remains or becomes eligible and available and the institution confirms current readiness. When a call closes, the call's UTXO-03 terminates that communication. If the assigned operator is still available for another call, the availability lifecycle issues a new AGENT_AVAILABLE output (the next waiting-for-assignment cycle); if the operator is not available, no such output is issued. Assignment of the next call consumes that fresh AVAILABLE output once. BUSY, OFFLINE, PAUSED, signed-out, stale or unknown conditions must not leave a spendable AVAILABLE output. The call closure itself does not prove operator readiness; the availability condition must be confirmed separately.

## 4. Required UTXO fields and record allocation

The Roadmap requires the following fields. This draft proposes the semantic allocation below; exact encodings and schema constraints remain for later approval.

| Required field | Proposed meaning | Primary record location | Notes / unresolved detail |
|---|---|---|---|
| UTXO_ID | Stable unique identifier for one output | Transactional UTXO record | Whether this is directly represented as a transaction ID plus output index, or by a separate ERX identifier, remains OPEN |
| CALL_ID or entity identifier | Identifier of the call or other entity whose lifecycle the output governs | Transactional record and linked event/manifest | Agent availability uses an agent/entity identifier and a separate namespace/type; it must not be misrepresented as a call ID |
| STAGE_ID | Identifier of the lifecycle stage | Transactional record | Call stages 01, 02 and 03; agent availability has its own lifecycle stage/type |
| OUTPUT_TYPE | Semantic class of the output | Transactional record | Proposed call values: CALL_INGRESS, CALL_PROTOCOL, CALL_CLOSURE; proposed availability value: AGENT_AVAILABLE |
| PREVIOUS_UTXO_ID | Reference to the consumed predecessor, when a transition has one | Transactional transition record | Exact predecessor mapping for early closure after UTXO-01 has already been consumed and UTXO-02 was never created remains OPEN; see section 7 |
| DOCUMENT_HASH | Cryptographic commitment to the applicable event/phase document | Transactional record, referencing the manifest | The document itself is kept in institution-controlled evidence storage. Hash algorithm and canonical byte representation are not fixed here |
| ISSUER_ID | Institutional system or authorized actor identity that issued the output | Transactional record; detailed credential evidence in protected trust records | Must resolve to an authority valid at event time; do not treat a text label as proof of identity |
| AUTHORIZATION_REFERENCE | Reference to the credential, policy decision or authorization evidence permitting issuance/transition | Transactional record referencing protected authorization evidence | Specific credential format, revocation and signature envelope remain outside this WP |
| CREATION_EVENT | Unique event identifier that caused the output to be created | Transactional record with a link to the ordered event log | The event document carries the event facts; the output record links to it |
| CONSUMPTION_STATUS | Whether the output is currently spendable or has been consumed | Transactional record | Proposed values: UNSPENT and SPENT. State changes must be monotonic; a consumed output is never reset to UNSPENT |
| CREATION_TIME | Time at which the output was committed to the authoritative store | Transactional record | The event/manifest separately retains source-observed, received, processed, signed and OTS-related times where available |
| CONSUMPTION_REFERENCE | Unique reference to the transition/event that consumed the output | Transactional record | Null while UNSPENT; populated atomically on SPENT. The exact reference key is OPEN pending the transition envelope |

### 4.1 Event document versus UTXO transaction record

The event document and the UTXO record serve different purposes.

**Event document / phase manifest**
- Describes what was observed or occurred, who or what reported it, the relevant call/session/entity, event sequence, timestamps and evidence references.
- Records the phase result, including COMPLETED or NOT_REACHED where applicable.
- References source records, audio, location or transcript by protected institutional identifiers and commitments where appropriate.
- Contains the document metadata and the digest input that will be committed by the UTXO record.
- Must not expose raw caller identity, precise location, medical information, audio or transcript to public timestamp infrastructure.

**Transactional UTXO record**
- Identifies the output and its lifecycle stage/type.
- Identifies the governed entity and, where applicable, the predecessor output.
- References the issuer, authorization and creation event.
- Stores the document commitment/hash.
- Stores the spend status and the unique consumption reference.
- Preserves creation and consumption history.

The UTXO record should not be used as a substitute for the event narrative. Conversely, a JSON manifest, event log entry, hash or OTS proof alone does not create or consume a valid UTXO.

### 4.2 Proposed minimum supplementary transaction metadata

The Roadmap's twelve required fields do not fully describe a spend operation. For the transition catalogue and implementation design, the following supplementary references are proposed for review:

- TRANSACTION_ID — identity of the operation that creates/consumes output(s).
- OUTPUT_INDEX — index of an output within a transaction, if the chosen representation uses outpoints.
- INPUT_SET — the exact predecessor output reference(s), if any.
- OPERATION_ID / IDEMPOTENCY_KEY — stable reference used to recognize a retry of the same requested operation.
- EVENT_SEQUENCE / PREVIOUS_EVENT_HASH — ordered append-only event linkage.
- TRANSACTION_RESULT — committed, rejected or rolled back result for audit.

These are proposed additions, not yet adopted normative fields. WP-1.3 must settle the transaction-envelope relationship and WP-2 must settle the exact schema and storage representation.

## 5. Required transition properties

The following properties are required by the adopted architecture and must be preserved by any implementation:

1. **Single consumption:** a UTXO can authorize no more than one successful spend.
2. **Current-input validation:** a transition requires the correct output to exist and remain unspent at commit time.
3. **Atomicity:** consumption and the required successor/state effects commit together, or none of them commit.
4. **Idempotency:** a retry with the same operation identity and identical request returns the original result; reuse of the identity with different request content is rejected.
5. **Concurrency safety:** competing requests cannot both commit a successful spend of the same output.
6. **Historical retention:** spent outputs and their consuming references remain auditable.
7. **Authority validation:** an unauthorized endpoint, destination, operator or system actor cannot issue a valid output or consume one.
8. **Provenance:** every output and transition is traceable to an event, issuer, authorization reference and source record.
9. **No resurrection:** recovery or backup restoration cannot make a spent output spendable again.
10. **Non-interference:** ERX, storage, identity checks and OTS failures cannot block official emergency call handling.

These are protocol-level requirements. This document does not claim that every requirement has been independently tested or that production credentials, cryptographic proofs or recovery controls are already implemented.

## 6. Reference prototype observations — not normative approval

The existing repository prototype in `erx_utxo/core.py` is a bounded Python/SQLite single-authority reference implementation. Its code and tests provide useful evidence of the current model, but they do not replace this specification or certify production suitability.

Observed correspondences include:
- Conditional SQLite spend update requiring an unspent row.
- `BEGIN IMMEDIATE` transactional scope for local atomicity.
- Stable operation IDs and request hashes for idempotent retry handling.
- A call event log with sequence and hash linkage.
- A durable local OTS outbox, separate from call progress.
- Three defined call UTXO stage types and a separate agent availability record/output.
- Tests for duplicate spending, idempotency, concurrent attempts, early disconnect, closure and availability assignment.

Observed limitations / items requiring alignment:
- The prototype's phase-01 OTS manifest is queued at initial reception with transfer state PENDING; the adopted phase decision describes the phase-01 manifest as documenting the transfer result. WP-1.3/Phase 2 must reconcile the exact commitment timing and manifest content without delaying the call.
- The prototype uses boolean authorization parameters as test stand-ins, not production institutional credentials or signatures.
- The prototype does not implement live OTS submission/verification.
- The prototype's availability lifecycle currently represents a reduced AVAILABLE/BUSY/OFFLINE model; the full Roadmap lifecycle is still to be specified.
- The prototype's exact UTXO-03 predecessor/transaction envelope for early closure after successful transfer but before protocol completion remains a normative design issue, not a solved property.
- Backup/restore monotonic checkpoint verification and institutional interoperability are not established by the prototype.

The observations above are intentionally recorded as gaps. They must not be represented as production defects already solved or as evidence of institutional readiness.

## 7. Open normative decisions and WP routing

| ID | Issue requiring a decision | Significance | Receiving work package / gate | Status |
|---|---|---|---|---|
| UTXO-OPEN-01 | Define whether UTXO_ID is an ERX identifier, transaction outpoint, or a pair with an explicit mapping | Output identity and spend references must be unambiguous | WP-1.3, then Phase 2 schema | OPEN |
| UTXO-OPEN-02 | Formalize and test the conditional predecessor for UTXO-03: consume UTXO-01 if protocol was never reached, otherwise consume UTXO-02 | Closure must consume exactly the last active call output; no fourth call output or spent-output reuse | WP-1.3 — event authority, atomic transition and tests | CLARIFIED BY LAEV — IMPLEMENTATION RULES / TESTS PENDING |
| UTXO-OPEN-03 | Define the immutable document bytes and the hash/canonicalization profile used by DOCUMENT_HASH | A hash is meaningful only against a reproducible byte representation | Phase 2 | OPEN |
| UTXO-OPEN-04 | Define the signed authorization envelope, issuer identity resolution and event-time credential validity/revocation check | Prevents an untrusted system/actor from minting or consuming institutional state | WP-1.3 for authority per transition; Phase 2/5 for profiles | OPEN |
| UTXO-OPEN-05 | Define the event time versus committed creation time fields and trusted clock/source semantics | Preserves chronology without conflating observation, processing and timestamp anchoring | WP-1.3 and Phase 2 | OPEN |
| UTXO-OPEN-06 | Define linked correction-record semantics after a phase manifest or call log is sealed | Historical evidence must remain immutable while legitimate corrections remain possible | WP-1.3 / WP-1.4 | OPEN |
| UTXO-OPEN-07 | Define how multiple institutional installations coordinate one authoritative spend/transfer and what happens during a partition | A local database cannot claim global uniqueness by itself | WP-1.4 and later multi-center gates; no multi-center enablement now | OPEN / DEFERRED |
| UTXO-OPEN-08 | Define the complete agent-availability output identity, renewal, expiry/revocation and recovery rules | Prevents duplicate assignment and stale availability resurrection | WP-1.2 / WP-1.3, then Phase 2 | OPEN |
| UTXO-OPEN-09 | Define when the phase-01 manifest is finalized and OTS-01 is queued: at initial ingress or after the authorized transfer result is known | The adopted phase-01 evidence purpose includes the transfer result; the current prototype queues a PENDING manifest at ingress and does not replace it after acceptance | WP-1.3, with Phase 2 implementation alignment | OPEN |

LAEV has clarified the intended predecessor rule: UTXO-01 remains active through transfer acceptance until UTXO-02 is actually created by the required operator protocol. If protocol is never reached, the authoritative disconnect consumes UTXO-01 directly to create UTXO-03. If protocol was reached, disconnect consumes UTXO-02. WP-1.3 must formalize the authenticated disconnect source, atomic transaction, idempotency and concurrency behavior, and acceptance tests. No fourth call UTXO is introduced.

## 8. Scope exclusions

This document does not authorize or specify:
- A cryptocurrency, token, monetary balance, mining or a new blockchain.
- Distributed consensus for the initial single-institution demonstrator.
- Production cryptographic algorithms, key custody, certificates or signature envelopes.
- Final JSON Schema or canonical serialization profile.
- Telephone, CAD, location-provider or dispatch integration.
- Multi-center live transfer or global finality.
- Pilot operation, production deployment, institutional or regulatory approval.
- OTS availability as a condition for emergency handling.

## 9. Review and acceptance

WP-1.1 may be considered ready for LAEV review only after the required fields, record allocation, three-call-UTXO boundary, agent-availability separation, reference-code limitations and open decisions are checked against the governing sources.

Acceptance of this document requires explicit LAEV disposition of the field semantics and the critical open issue UTXO-OPEN-02. A repository commit or the existence of this draft does not constitute approval.

## 10. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-11-29 | Initial Phase 1 WP-1.1 draft prepared from the Roadmap, foundational sources, adopted ADRs and existing reference code |
| 0.1.1 | 2026-11-29 | Added drafting provenance and explicit OTS-01 phase-manifest finalization issue for WP-1.3 |
| 0.1.2 | 2026-11-29 | Clarified the next agent-availability cycle as a separate conditional output |
| 0.1.3 | 2026-11-29 | Corrected the normative call-stage predecessor rule: transfer acceptance does not spend UTXO-01; automatic disconnect consumes the actual last active call output to create UTXO-03 |

---
End of ERX-UTXO-ENGINE-001.
