# ERX-WP-0.9-DEPENDENCY-COUNT-RECONCILIATION-001

| Field | Value |
|---|---|
| Document ID | ERX-WP-0.9-DEPENDENCY-COUNT-RECONCILIATION-001 |
| Version | 0.1.0 |
| Date | 2026-11-29 |
| Status | VERIFIED STRUCTURAL RECONCILIATION — SEMANTIC REVIEW OPEN |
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

## 3. Semantic status

All 152 CSV rows currently carry `semantic_status = TRIAGED — SEMANTIC VALIDATION OPEN`. Six rows separately carry `status = SOURCE_DECLARED — SEMANTICALLY DISPOSITIONED; NOT A PRECEDENCE EDGE` and have cycle-specific rationale in the dependency map and cycle-review record.

This distinction is retained: a documented cycle disposition does not convert the CSV's general semantic-status field into a fully validated edge. The six cycle tokens are dispositioned as joint specification/contract relationships and excluded from strict topological ordering; they remain traceability links.

The other 146 tokens remain semantically unvalidated. Role/phase triage is not semantic approval, appointment of a person, or institutional acceptance.

## 4. Corrected WP-0.9 baseline

- 152 source-declared tokens in the canonical map.
- 136 direct requirement edges: 75 same-phase and 61 cross-phase.
- 16 non-gap prerequisite/external references.
- Six tokens in three cycle pairs have documented joint-contract dispositions.
- 146 tokens remain open for semantic validation: 71 same-phase, 59 cross-phase and 16 non-gap/external.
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

The structural population is reconciled. The semantic dependency gate is **OPEN**. WP-0.9 remains **IN_PROGRESS / NOT ACCEPTED** until its remaining acceptance gates are resolved or validly deferred by the competent authority. This record does not authorize implementation, institutional integration, live 911 operations or Phase 1.

---
End of ERX-WP-0.9-DEPENDENCY-COUNT-RECONCILIATION-001
