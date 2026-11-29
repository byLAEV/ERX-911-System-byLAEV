# ERX-WP-0.9-DEPENDENCY-RECONCILIATION-REVIEW-001

| Field | Value |
|---|---|
| Document ID | ERX-WP-0.9-DEPENDENCY-RECONCILIATION-REVIEW-001 |
| Version | 0.1.1 |
| Date | 2026-11-29 |
| Status | RECONCILIATION FINDINGS — SEMANTIC ACCEPTANCE OPEN |
| Work package | WP-0.9 |
| Baseline | main, branch point for wp-0.9-dependency-reconciliation-review |
| Authority | LAEV |

## 1. Purpose

Record a reproducible reconciliation of the current dependency-map population against the existing cycle-review narrative before any semantic acceptance is claimed. This report does not approve dependency direction, release a receiving-phase gate, close a risk, appoint an institutional owner or accept WP-0.9.

## 2. Files examined

- `registers/wp-0.9-dependency-map.csv`
- `registers/requirements-traceability.csv`
- `docs/phase-0/ERX-WP-0.9-DEPENDENCY-CYCLE-REVIEW-001.md`
- `docs/phase-0/ERX-WP-0.9-DEPENDENCY-MAP-001.md`
- `WORKPLAN-PHASE-0.md`

The dependency map contains 152 data rows. Six tokens are the three previously dispositioned cycle pairs: ERX-DEP-004, ERX-DEP-005, ERX-DEP-006, ERX-DEP-008, ERX-DEP-014 and ERX-DEP-015. The remaining population is 146 rows.

## 3. Reproduced current CSV classification

The classification below is calculated from the 146 rows whose status is not `SOURCE_DECLARED — SEMANTICALLY DISPOSITIONED; NOT A PRECEDENCE EDGE`.

| Current CSV dependency_type | Remaining rows |
|---|---:|
| REQUIREMENT_CROSS_PHASE | 59 |
| REQUIREMENT_SAME_PHASE | 71 |
| NON_GAP_PREREQUISITE_OR_EXTERNAL_REFERENCE | 16 |
| **Total** | **146** |

A referential check against `registers/requirements-traceability.csv` found no populated `target_requirement_id` among the remaining 146 rows that was absent from the requirement register. This is only an identifier-integrity check; it does not establish semantic relevance or authority.

The 16 non-gap/external-reference tokens are:

| Dependency | Source requirement | Exact source token |
|---|---|---|
| ERX-DEP-002 | ERX-REQ-UTXO-0001 | WP-0.7 source review |
| ERX-DEP-007 | ERX-REQ-UTXO-0004 | DOC-ISS-010 |
| ERX-DEP-009 | ERX-REQ-UTXO-0006 | Cryptography/serialization ADR required |
| ERX-DEP-012 | ERX-REQ-UTXO-0008 | OTS interface specification |
| ERX-DEP-022 | ERX-REQ-INT-0001 | Adapter specification |
| ERX-DEP-023 | ERX-REQ-INST-0001 | WP-0.7 source review |
| ERX-DEP-026 | ERX-REQ-KEY-0001 | Key-management decision |
| ERX-DEP-031 | ERX-REQ-PRIV-0001 | retention policy |
| ERX-DEP-034 | ERX-REQ-TRANS-0001 | DOC-ISS-010 |
| ERX-DEP-035 | ERX-REQ-CLOSE-0001 | UTXO-911-001 p.7 closure distinction |
| ERX-DEP-037 | ERX-REQ-VERIFY-0001 | verifier specification |
| ERX-DEP-048 | ERX-REQ-AVAIL-0001 | availability decision |
| ERX-DEP-065 | ERX-REQ-DATA-0001 | WP-0.7 source review |
| ERX-DEP-076 | ERX-REQ-TRANS-0002 | DOC-ISS-010 |
| ERX-DEP-142 | ERX-REQ-OPS-0004 | ERX-REQ-AGENT-0003 |
| ERX-DEP-146 | ERX-REQ-OPS-0006 | Storage architecture |

These are inventory facts, not semantic approval. Each external token still needs an authoritative source/decision/version, supplying authority, receiving activity, necessity, fallback and release evidence, or a documented no-longer-applicable disposition.

## 4. Reconciliation discrepancy

The canonical CSV row-level distribution for the 146 remaining tokens is 59 cross-phase, 71 same-phase and 16 non-gap/external. The previous draft of this report incorrectly stated 59/72/15 and omitted ERX-DEP-009 from the external-reference inventory. This version corrects that arithmetic and restores the omitted row.

The existing cycle-review narrative instead states 55 cross-phase and 91 same-phase/non-gap references. That narrative remains inconsistent with the current CSV and must be reconciled against the canonical row-level population. No count is silently substituted and no source token is deleted.

Required correction:
1. Recompute all population totals from the canonical CSV.
2. Reconcile the cycle-review narrative's 55/91 split against the current 59/71/16 classification.
3. Preserve the six cycle-token dispositions separately.
4. Update the cycle review, dependency map, risk inventory, readiness report, acceptance record and Workplan consistently.
5. Rerun structural validation and retain the output.

## 5. Semantic review boundary

The existing triage labels and generic notes are not semantic validation. For every remaining token, the review record must decide and justify:

- whether the reference is semantically relevant to the source requirement;
- whether it is a strict prerequisite, normative constraint, shared specification, interface contract, implementation realization, verification relationship or documentary trace;
- direction and necessity, without deriving execution order from proximity;
- receiving phase and the exact gate/evidence that releases it;
- accountable role and whether an actual named institutional owner is required;
- authoritative source and version, or explicit unresolved status;
- fallback and consequence if the dependency is unavailable.

Where source text does not support a conclusion, retain `UNRESOLVED` and identify the missing authority/evidence. Do not convert a role into a person or institution.

## 6. Disposition

- Structural population: REPRODUCED — 152 total, 6 cycle tokens, 146 remaining.
- Remaining type distribution: 59 cross-phase, 71 same-phase, 16 non-gap/external.
- Populated target requirement references: no dangling IDs found in the remaining population.
- Previous draft arithmetic: CORRECTED — one omitted external token (ERX-DEP-009) and one same-phase/external count allocation error.
- Existing narrative distribution: INCONSISTENT — correction required.
- Semantic validation of the 146: OPEN.
- Institutional appointments and external-source evidence: OPEN.
- Risk status: all 79 WP-0.7 gap risks remain OPEN; likelihood remains NOT_ASSESSED.
- WP-0.9 acceptance: NOT GRANTED.
- Phase 0: OPEN.

## 7. Next actions

1. Reconcile the population discrepancy and update all affected controlled records.
2. Produce a row-by-row semantic disposition register for all 146 tokens with evidence and rationale.
3. Reconcile risk treatment, institutional owners and external control evidence without inventing appointments.
4. Submit WP-0.9 for LAEV acceptance only after the evidence and exceptions are complete.

---
End of review.
