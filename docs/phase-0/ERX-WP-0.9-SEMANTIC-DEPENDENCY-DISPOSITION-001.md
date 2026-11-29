# ERX-WP-0.9-SEMANTIC-DEPENDENCY-DISPOSITION-001

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Date | 2026-11-29 |
| Status | 146 DISPOSITIONS APPROVED BY LAEV — RECEIVING-GATE EVIDENCE PENDING |
| Work package | WP-0.9 — Risk and Dependency Register |
| Source baseline | WP-0.7 accepted requirement population; 79 parent requirements |
| Canonical register | `registers/wp-0.9-dependency-map.csv` |

## 1. Purpose and decision boundary

This record completes the first semantic analysis of every source-declared dependency token in the 152-row map. It classifies the relationship actually expressed by the source requirements, identifies the receiving-phase gate and states the evidence needed before that relationship can be treated as satisfied.

This design-authority work product was approved by LAEV on 2026-11-29 for the 146 tokens outside the three previously dispositioned cycle pairs. The approval does not silently amend an approved requirement, appoint an institution or person, accept operational risk, prove implementation, or authorize a later phase. The canonical CSV records this approval separately from receiving-gate evidence and satisfaction.

The six cycle-pair tokens retain their previously recorded LAEV-directed joint-specification dispositions. No source token has been deleted, rewritten, or reversed.

## 2. Population reconciliation

| Population | Count | Treatment |
|---|---:|---|
| Source dependency tokens | 152 | Preserved one-to-one in canonical CSV |
| Previously dispositioned cycle tokens | 6 | Three joint specification/contract pairs; retained |
| Remaining tokens | 146 | Individually assigned proposed semantic class and receiving-gate rationale |
| Remaining cross-phase candidates | 59 | Proposed implementation, interface, normative, verification, release, safety or homologation relationship |
| Remaining same-phase relationships | 71 | Proposed co-specification/traceability; no intra-phase order inferred |
| Remaining external/non-gap references | 16 | Proposed satisfied documentary reference, deferred reference or external prerequisite |

The 146 total is therefore 59 + 71 + 16. The full 152-token map still contains 61 cross-phase and 75 same-phase direct requirement references plus 16 external references; six of those direct references belong to the already dispositioned cycle pairs.

## 3. Semantic classification rules

| Class | Meaning | Required evidence before release |
|---|---|---|
| SAME_PHASE_CO_SPECIFICATION | Mutual or supporting requirements within one phase are a shared specification/acceptance contract, not an implied sequence | Receiving-phase lead confirms shared definitions, no contradiction, common acceptance criteria and linked tests |
| IMPLEMENTATION_REALIZATION / IMPLEMENTATION_PRECONDITION | A normative outcome is realized by a later implementation component or storage mechanism | Approved normative contract, interface, atomicity/concurrency/recovery tests and receiving-phase sign-off |
| NORMATIVE_* / ARCHITECTURAL_* / SECURITY_* CONSTRAINT | A later component must preserve a prior invariant or authority boundary | Explicit conformance rule and tests demonstrating the constraint cannot be bypassed |
| INTERFACE_* / KEY_* / CRYPTOGRAPHIC_* CONTRACT | Two components or phases exchange identity, key, transfer, serialization or state-binding data | Versioned interface/profile, authority, error/retry behavior, key lifecycle and interoperable test vectors |
| VERIFICATION_DEPENDENCY / RECOVERY_VERIFICATION_DEPENDENCY | A later test/verifier provides evidence for an earlier requirement | Reproducible test oracle, test cases, expected result and independently inspectable output |
| *_RELEASE_GATE / HOMOLOGATION_GATE | Later pilot or institutional activity is prohibited until prerequisite evidence exists | Explicit release checklist and approval by the competent authority |
| NON_BLOCKING_* | OTS or identity checks must not interrupt emergency reception/attention | Fault-injection and continuity tests prove the emergency path remains independent |
| EXTERNAL_PREREQUISITE | A source, policy, specification, authority or interface is required but is not a gap requirement ID | Exact controlled deliverable/version, accountable supplier/owner, fallback and approval evidence |
| DOCUMENTARY_REFERENCE_SATISFIED | The dependency is a provenance/traceability reference already satisfied by accepted WP-0.7 or located source material | Preserve exact accepted source record; do not interpret as operational approval |
| DEFERRED_REFERENCE | The source issue has an approved bounded deferral | Receiving WP, scope boundary and no-use condition remain visible |

## 4. Critical semantic findings

1. **No global topological order is approved by this register.** The source field is a traceability/dependency declaration, not necessarily a strict "must complete before" relation.
2. **The Phase 1 single-consumption invariant is normative.** Phase 3 storage/atomicity and Phase 4 core behavior implement it; Phase 9 tests it. Implementation and test references do not reverse the normative authority.
3. **OTS is asynchronous.** Timestamp submission, confirmation and proof update cannot gate call intake, operator contact, dispatch or emergency attention.
4. **The communication lifecycle and agent-availability lifecycle remain independent.** Availability is not a substitute for a communication UTXO. DOC-ISS-010 remains a bounded deferred specification item.
5. **Institutional transfer is a controlled interface.** Multi-center operation remains gated on transfer authority, receiving acknowledgement, state continuity and reconciliation.
6. **The verifier must remain sufficiently independent from the producer.** A producer-side failure must not automatically compromise the verification result.
7. **Privacy and custody constrain evidence export.** Original audio and sensitive content remain in protected institutional custody; OTS/Bitcoin receive commitments, not call content.
8. **Recovery cannot resurrect consumed states or revoked credentials.** Restored backups must reconcile against authoritative history and preserve spent/consumed state.

## 5. External-reference disposition

| Dependency IDs | Proposed disposition | Required controlled evidence / boundary |
|---|---|---|
| ERX-DEP-002, 023, 065 | DOCUMENTARY_REFERENCE_SATISFIED | Accepted WP-0.7 source/requirement review. This satisfies provenance only, not institutional approval or final schema approval. |
| ERX-DEP-007, 034 | DEFERRED_REFERENCE | DOC-ISS-010: independent agent-availability lifecycle detailed specification is deferred to Phase 1. It does not block the single-center communication lifecycle. |
| ERX-DEP-009 | EXTERNAL_PREREQUISITE | Phase 2 cryptography/serialization ADR and versioned schema/canonicalization/signature profile with test vectors. |
| ERX-DEP-012 | EXTERNAL_PREREQUISITE | Phase 6 OTS interface: asynchronous submit, retry, persistence, update, verification and failure states. |
| ERX-DEP-022 | EXTERNAL_PREREQUISITE | Phase 8 adapter contract: inputs, outputs, authentication, errors, retries, idempotency and fallback. |
| ERX-DEP-026 | EXTERNAL_PREREQUISITE | Phase 5 key-management decision: institutional custody, authorization, rotation, revocation and historical verification. |
| ERX-DEP-031 | EXTERNAL_PREREQUISITE | Institutional recording/retention policy: authority, access, retention, deletion, legal hold and audit. |
| ERX-DEP-035 | DOCUMENTARY_REFERENCE_SATISFIED | UTXO-911-001 v1.0 §3.1 and ERX-PROT-001 v1.1 Step 15 located; final normative closure enum remains Phase 1 work. |
| ERX-DEP-037 | EXTERNAL_PREREQUISITE | Phase 7 verifier specification: independent inputs/outputs, trust model, failure behavior and offline export verification. |
| ERX-DEP-048 | EXTERNAL_PREREQUISITE | Phase 1 availability decision: authoritative state, freshness/lease, expiry, revocation, assignment and release semantics. |
| ERX-DEP-076 | DEFERRED_REFERENCE | DOC-ISS-010 and Phase 8 transfer specification; no multi-center operation before approval. |
| ERX-DEP-142 | EXTERNAL_PREREQUISITE | ERX-REQ-AGENT-0003 is a WP-0.7 candidate, NOT_APPROVED. Preserve as candidate traceability; do not treat as an approved gate until WP-0.10/Phase 5 decides it. |
| ERX-DEP-146 | EXTERNAL_PREREQUISITE | Phase 3 storage architecture: persistence, backup, recovery and storage acknowledgement contract. A record is not durable until acknowledged. |

## 6. Cycle dispositions preserved

- UTXO-0003 ↔ UTXO-0004: joint normative/architectural constraint.
- UTXO-0003 ↔ UTXO-0010: joint concurrency specification.
- UTXO-0005 ↔ UTXO-0009: joint idempotency/replay specification.

The original six tokens remain in the CSV. These are co-specification contracts, not a strict sequential implementation order.

## 7. Receiving-gate rule

A proposed semantic class becomes an approved dependency only when the receiving-phase authority confirms: (a) exact source meaning; (b) relationship type and direction; (c) the deliverable/interface/constraint; (d) accountable appointed owner; (e) acceptance evidence; (f) fallback and non-blocking safety behavior; and (g) the release condition. A role label is not an appointment.

## 8. Result

The semantic analysis of all 146 remaining tokens is individually represented in the canonical dependency map and was approved by LAEV on 2026-11-29. The six prior cycle tokens remain dispositioned and unchanged. **Semantic work product: APPROVED BY LAEV. Receiving-phase evidence and appointments: PENDING. WP-0.9 overall formal acceptance: NOT ISSUED.**
