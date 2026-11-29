# ERX-WP-0.7-SOURCE-COVERAGE-AUDIT-001
## Foundational source inspection and locator coverage — reconciled

| Field | Record |
|---|---|
| Document ID | ERX-WP-0.7-SOURCE-COVERAGE-AUDIT-001 |
| Version | 0.4.0 |
| Status | SOURCE COVERAGE AND EXACT FIDELITY VERIFIED — BIDIRECTIONAL LINKAGE AUDIT RECORDED |
| Date | 2026-11-28 |
| Work Package | WP-0.7 / Activities 0.7.2 and 0.7.9 |
| Canonical source | `registers/requirements-traceability.csv` |
| Snapshot | 85 candidates / 26 columns / blob SHA `8775f3cdb5490f8f8af1fb210903e6277360a0d1` |

## 1. Reconciled source coverage

The current canonical CSV was parsed and grouped by `source_id`. The previous v0.2.0 table incorrectly reported 23 ERX-PROT-001 candidates and a total of 65; the current verified distribution is:

| Source | PDF pages | Current candidate rows |
|---|---:|---:|
| ERX-PROT-001 v1.1 — `docs/ERX byLAEV 1.pdf` | 29 | 41 |
| ERX-ATLAS-001 v1.1 — `docs/ERX-ATLAS-001 v1.pdf` | 29 | 4 |
| UTXO-911-001 v1.0 — `docs/UTXO DE COMUNICACIÓN 911 byLAEV.pdf` | 12 | 6 |
| ERX-ROADMAP-001 v1.0 — `docs/### ERX-ROADMAP-001.pdf` | 37 | 34 |
| Technical response to ERX-ROADMAP-001 | 2 | 0 |
| **Total** | **109** | **85** |

## 2. Structural and locator checks

- 85 source-candidate records; 26 columns; 85 unique requirement IDs.
- 110 individual records in the companion register; all parent references resolve to the 85 canonical candidates.
- All 85 candidate records have a source ID, source version, non-empty locator and candidate-specific proposed verification criterion.
- All source IDs resolve to the four source documents listed above.
- First cited page numbers are within the corresponding PDF page counts.
- All requirement-to-source references resolve to the four foundational source documents; 85 source-fidelity records and 110 child-semantic records are linked to the canonical candidate/child populations.
- The technical response remains contextual review material; its recommendations were not silently converted into source-mandatory requirements.

## 3. Exact source-fidelity status

**COMPLETED — 85/85 VERIFIED.** The WP-0.7.5 source-fidelity matrix contains a row-specific disposition, exact locator, source excerpt/faithful summary and rationale for every candidate. The four Atlas-derived candidates were checked against the graphical plates, not text extraction alone. The three candidates restored from PR #3 were checked against ERX-PROT-001 §16.9, ERX-ROADMAP-001 §3.1 and UTXO-911-001 §§5–6 respectively. This verifies fidelity to the supplied project sources only; it does not approve candidates as the requirements baseline.

The companion individual-semantic matrix contains 110/110 independently reviewed child records with source lineage, scope and modality dispositions. GitHub Actions deterministic gate passed for the 85/110 population (run #105).

## 4. Scope limitations

1. No external legal/regulatory sources were supplied or used to create additional obligations.
2. ERX-CONSENSUS-001 and ERX-IMPL-PROPOSAL-001 are outside this five-PDF extraction baseline.
3. The technical response's recommendations remain decision/design context unless separately adopted through governance.
4. No external independent review is claimed.

## 5. Closeout gate

Activity 0.7.9 source linkage is supported by the complete 85-candidate source register, 85 source-fidelity reviews, 110 child-semantic reviews, 85-row criteria proposal, phase allocation and matrix, and the updated bidirectional cross-register audit. Candidate-level source linkage and exact fidelity are recorded; child-level phase mapping, technical gap closure, decision ownership, criteria approval/execution and formal WP-0.7 acceptance remain separate open gates.

---
End of reconciled source coverage audit.


## Unified reconciliation addendum — 2026-11-28

The three PR #3 candidates restored to the canonical register increase the source population from 82 to 85 and the individual population from 107 to 110. Source distribution is now 41 ERX-PROT-001, 4 ERX-ATLAS-001, 6 UTXO-911-001 and 34 ERX-ROADMAP-001 candidates; the technical response remains contextual and contributes zero candidates. The exact source-fidelity and child-semantic review matrices cover all records. The deterministic acceptance gate passed at 85/110 (run #105). No baseline approval or implementation authorization is implied.
