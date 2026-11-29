# ERX-ADR-003 — JSON manifests, UTXO references and OTS evidence boundary

| Field | Value |
|---|---|
| Version | 0.2.0 |
| Status | PENDING — SCHEMA DESIGN REQUIRED; NOT APPROVED |
| Authority | LAEV |
| Date | 2026-11-29 |

## 1. Controlling requirement
Each of the three call UTXO stages has one corresponding JSON evidence manifest and OTS commitment:
- **OTS-01:** receipt/waiting and authorized 911 receiving/routing evidence.
- **OTS-02:** authenticated operator acceptance, self-identification and initial protocol evidence.
- **OTS-03:** conversation closure and final call manifest.

UTXO controls operational transitions. OTS is a subsequent evidence seal for the manifest commitment. OTS alone does not authenticate the endpoint/operator or prove the manifest's claims.

## 2. Decision problem
Define manifest structure, canonical serialization, unique identifiers, UTXO references, signature coverage, hash calculation, privacy boundary and OTS linkage without circular dependencies.

## 3. Proposed manifest families
| Manifest | Minimum evidence purpose | UTXO | OTS |
|---|---|---|---|
| call-reception.json | Unique call/session ID; receiving institution/endpoint identity reference; routing evidence reference; reception/waiting timestamps; location-resolution status/reference; schema version | UTXO-01 | OTS-01 |
| operator-protocol.json | Same call/session reference; operator/workstation credential references; acceptance event; self-identification/protocol milestone references; ordered declaration/intake-start events | UTXO-02 | OTS-02 |
| call-closure.json | Same call/session reference; terminal conversation event; closure time; final event-sequence reference; prior manifest commitments and UTXO transition references | UTXO-03 | OTS-03 |

This is a minimum proposal, not a finalized JSON Schema. Field names, required/optional status, timestamp source, canonicalization, signature envelope and privacy policy remain undecided.

## 4. Alternatives
1. Event manifests contain operational evidence; UTXO records contain transaction identity/state and commitments/references.
2. Duplicate selected fields in manifest and UTXO record.
3. One canonical envelope with typed transaction and evidence sub-objects.

## 5. Required data/integrity constraints
- A unique call/session ID links all three manifests and UTXO stages.
- Each manifest identifies schema version and evidence stage.
- Canonical bytes are fixed before hashing/signing/OTS submission.
- Exact signed bytes and commitment order must avoid circularity.
- UTXO transition identity and predecessor/successor references are independently verifiable.
- OTS proof references the exact manifest commitment; it is not an input to the emergency call transition.
- Corrections create new linked manifests; prior commitments remain preserved.
- Caller identity, exact location, medical data, audio and transcript remain under institutional access/retention controls. Public OTS metadata contains commitments, not raw sensitive content.
- OTS pending/retrying/unavailable is an evidence status separate from call state.

## 6. Evidence sequence and non-interference
1. Authorized endpoint records reception and establishes UTXO-01 under institutional rules.
2. Receipt JSON commitment is queued for OTS-01 without waiting for confirmation.
3. Authenticated operator answers and performs initial protocol; UTXO-02 and operator evidence are recorded.
4. Operator JSON commitment is queued for OTS-02 asynchronously.
5. Dialogue and screen inputs are ordered protected events within the active call record.
6. Conversation ends; UTXO-03 closure and final manifest are recorded.
7. Final JSON commitment is queued for OTS-03 asynchronously.

No OTS submission/confirmation may delay, block, reject, disconnect or deprioritize the emergency call.

## 7. Decision
**PENDING — schema not approved.** The three manifest purposes and OTS correspondence are requirements. Canonical JSON, serialization/hash/signature profile, field names and verifier contract require design and explicit approval.

## 8. Rationale
Separating operational state from evidence documents makes the call's UTXO transitions independently understandable while retaining detailed evidence. OTS supplies a timestamped commitment verifiable later; source authenticity and event truth require institutional credentials, signatures and controlled records.

## 9. Consequences and dependencies
- ADR-001 defines three call stages and event ordering.
- ADR-002 defines independent operator availability, not a fourth call manifest/UTXO.
- ADR-004 defines signing identities, algorithms and credential references.
- ADR-007 defines independent verification of UTXO chain, signatures, schema, hashes and OTS separately.
- A later schema deliverable needs JSON Schema, canonicalization test vectors, valid/invalid examples, privacy tests and OTS linkage tests.

## 10. Sources
- ERX-WP-0.8-CLARIFICATION-001.
- ERX-ROADMAP-001, Phase 2.
- UTXO DE COMUNICACIÓN 911 byLAEV.
- ERX-DEC-CAND-003.

## 11. History
- 2026-11-29 — v0.1.0 initial draft.
- 2026-11-29 — v0.2.0 aligned to three UTXO purposes and three asynchronous OTS commitments; schema remains pending.

---
