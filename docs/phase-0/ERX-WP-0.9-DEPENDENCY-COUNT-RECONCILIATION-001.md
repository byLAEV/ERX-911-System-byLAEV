# ERX-WP-0.9-DEPENDENCY-COUNT-RECONCILIATION-001

| Field | Value |
|---|---|
| Document ID | ERX-WP-0.9-DEPENDENCY-COUNT-RECONCILIATION-001 |
| Version | 0.2.0 |
| Date | 2026-11-29 |
| Status | VERIFIED POPULATION — 146 SEMANTIC DISPOSITIONS APPROVED; RECEIVING-GATE EVIDENCE OPEN |
| Work package | WP-0.9 |
| Baseline | main dependency map as inspected 2026-11-29 |
| Authority | LAEV project baseline; no institutional appointment implied |

## 1. Purpose

This record resolves a numerical inconsistency among the WP-0.9 readiness report, dependency-cycle review, formal acceptance draft and canonical dependency CSV. It corrects counts only. It does not approve the meaning of the remaining dependency edges, assign institutional owners, or close WP-0.9.

## 2. Reproducible source count

The canonical `registers/wp-0.9-dependency-map.csv` was read in full and its 152 data rows classified using the exact `dependency_type`, `triage_class` and `status` fields.

| Classification | Total source tokens | Already dispositioned cycle tokens | Remaining semantic review |
|---|---:|---:|---:|
| Same-phase requirement relationships | 75 | 4 | 71 |
| Cross-phase requirement relationships | 61 | 2 | 59 |
| Non-gap prerequisites / external references | 16 | 0 | 16 |
| **Total** | **152** | **6** | **146** |

The three cycle pairs account for six source tokens: two cross-phase tokens in the UTXO-0003/UTXO-0004 pair, and four same-phase tokens in the UTXO-0003/UTXO-0010 and UTXO-0005/UTXO-0009 pairs.

**Important correction:** the 146 remaining tokens therefore comprise **71 same-phase relationships, 59 cross-phase relationships and 16 non-gap/external references**. The earlier readiness snapshot's 59 cross-phase / 71 same-phase / 16 non-gap split is the correct split of the remaining 146, not the full 152. The full-map totals are 75 / 61 / 16.

## 3. Semantic approval and receiving-gate status

The canonical CSV contains 152 source tokens. The six cycle tokens retain their prior joint-specification dispositions and remain separately identifiable. LAEV approved the 146 remaining semantic dispositions on 2026-11-29; the canonical `semantic_status` field records `APPROVED BY LAEV — 2026-11-29; RECEIVING-GATE EVIDENCE AND INSTITUTIONAL ACCEPTANCE PENDING` for those 146 rows.

The `status` field's legacy value `PROPOSED — SEMANTICALLY CLASSIFIED; NOT APPROVED` is not the approval-state field used by the validator; the validator checks `semantic_status` and accepts the LAEV-approved value. This distinction must remain explicit to avoid reading the legacy status label as a reversal of the recorded LAEV decision.

Approval of a semantic disposition does not establish that its receiving-phase gate is satisfied, does not create a strict global topological order, and does not appoint a receiving institution or individual. Receiving-gate evidence and institutional acceptance remain pending.

## 4. Corrected WP-0.9 baseline

- 152 source-declared tokens in the canonical map.
- 136 direct requirement edges: 75 same-phase and 61 cross-phase.
- 16 non-gap prerequisite/external references.
- Six tokens in three cycle pairs have documented joint-contract dispositions.
- 146 semantic dispositions are APPROVED BY LAEV: 71 same-phase, 59 cross-phase and 16 non-gap/external; receiving-gate evidence and institutional acceptance remain OPEN.
- 88 risk records and 110 child requirement links remain as previously recorded.
- 79 parent specification gaps remain OPEN.
- Likelihood remains NOT_ASSESSED.
- Actual institutional execution-owner appointments, institutional control evidence and named residual-risk acceptance remain open.

## 5. Required follow-up

1. Synchronize the corrected full-map and remaining-review counts in the WP-0.9 readiness report, formal acceptance draft and Workplan.
2. Validate each of the 146 remaining tokens against its source requirement and named receiving-phase gate; preserve exact source text and record rationale.
3. For non-gap/external references, identify the authoritative document/decision/version, supplier, receiving activity and fallback, or record a bounded NOT_LOCATED disposition.
4. Do not mark a role-only field as an appointment. Institutional owners and residual-risk acceptance require competent, named institutional authority.
5. Re-run the structural validator after any CSV edit and retain its CI run evidence.

## 6. Conclusion

The structural population is reconciled and the 146 semantic dispositions are APPROVED BY LAEV. Receiving-gate evidence, risk treatment/assessment, institutional appointments and independent review remain OPEN. WP-0.9 is CONDITIONALLY ACCEPTED for documentary scope only; this does not satisfy receiving gates or close risks. This record does not authorize implementation, institutional integration, live 911 operations or Phase 1.

---
End of ERX-WP-0.9-DEPENDENCY-COUNT-RECONCILIATION-001
