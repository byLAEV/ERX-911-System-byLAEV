# ERX-WP-0.7 — Unified PR Reconciliation Report

| Field | Value |
|---|---|
| Document ID | ERX-WP-0.7-UNIFIED-RECONCILIATION-001 |
| Version | 1.0.0 |
| Status | TECHNICAL RECONCILIATION — REVIEW REQUIRED |
| Date | 2026-11-28 |
| Work Package | WP-0.7 |
| Branch | wp-0.7-unified-reconciliation |
| Inputs | PR #3 wp-0.7-extraction-batch-004; PR #4 wp-0.7-requirements-review; main after PR #5 |

## 1. Purpose

Consolidate the work represented by PR #3 and PR #4 into one controlled development line without discarding source-derived records, review evidence, or authority boundaries. This report records verified comparisons and the remaining actions required before the unified work can be declared ready.

## 2. Repository comparison

The compared branch histories are divergent:

- PR #3 branch against main: 33 commits ahead and 25 behind.
- PR #4 branch against main: 210 commits ahead and 2 behind.
- PR #4 branch against PR #3 branch: 233 commits ahead and 33 behind.

A direct merge of the two historical branches would therefore not be a safe substitute for record-level reconciliation. A new integration branch was created from PR #4, preserving its WP-0.7.5 review evidence and validation workflow as the current consolidation base.

## 3. Canonical register comparison

The exact CSV comparison found:

| Register | PR #3 | PR #4 | Finding |
|---|---:|---:|---|
| requirements-traceability.csv | 56 records | 82 records | 53 shared IDs; 3 PR #3 IDs absent from PR #4; 29 PR #4 IDs absent from PR #3 |
| document-register.csv | 87 records | 101 records | No PR #3-only IDs; PR #4 contains IDX-091 through IDX-104 |

The three PR #3 requirement IDs absent from the PR #4 canonical traceability register are:

1. ERX-REQ-OPS-0006 — storage persistence, backup, recovery and confirmation before representing an event as permanently recorded.
2. ERX-REQ-AVAIL-0003 — agent availability as an independent state cycle, not substituted by communication UTXO 03.
3. ERX-REQ-INV-0005 — recovery must not restore a consumed communication state as spendable or active.

These are not duplicates of the other 53 shared IDs based on identifier comparison. They must be restored as source-derived candidates after row-level schema mapping and exact-source verification. Their absence is a confirmed reconciliation defect.

The 29 PR #4-only requirement IDs are not automatically defects: PR #4 extends the candidate inventory and includes later scope/review work. They must remain present unless a source-backed review establishes a duplicate, supersession, or extraction error.

## 4. Review evidence and acceptance boundary

PR #4 contains:
- 82 source-fidelity review records;
- 107 individual semantic review records;
- the deterministic WP-0.7.5 evidence workflow and validator;
- the WP-0.7.5 completion and review records.

The three omitted PR #3 records were restored with row-level source-fidelity and independent child-semantic reviews. The unified matrices now contain 85 source-fidelity records and 110 individual semantic records; the deterministic 85/110 gate passed on run #105 (commit `b621ca622a2ebe7614ecaa602ff210f34ad31b43`). Their review status does not approve them as baseline requirements. Their preliminary phase allocations are now recorded: OPS-0006 to Phase 3, AVAIL-0003 to Phase 1 and INV-0005 to Phase 9. Child-level allocation remains open.

The PR descriptions also state that WP-0.7.9 bidirectional source linkage remains open, 76 detailed specification gaps remain open, eight design decisions remain open for WP-0.8, and overall WP-0.7 acceptance remains outstanding. These boundaries remain in force.

## 5. Corrective work required on this unified branch

1. Map the three omitted records to the PR #4 26-column traceability schema without changing their source meaning, original source/version/locator, or provenance.
2. Add them to the source-fidelity and individual-semantic review populations as explicitly PENDING; do not fabricate review evidence.
3. Re-run exact source/Atlas comparison for the three records against their cited original source material.
4. Complete independent modality, atomicity, condition/scope, actor/trigger/outcome and overlap review for each record.
5. Update the validator so the expected canonical population and review populations are explicit and internally consistent. A pending record must make the final evidence gate BLOCKED, not disappear from the denominator.
6. Reconcile all document-register identifiers, paths and metadata; preserve IDX-091–IDX-104 and the full PR #3 register history.
7. Reconcile workplan counts, extraction-batch references, phase allocation, traceability matrix and master index against the same canonical ID set.
8. Run all repository CI and reproducibility checks from the unified branch, then verify the same checks after integration.

## 6. No silent authority escalation

All source-derived records remain candidates unless separately approved through the designated authority process. A successful validator, green CI, merge, or publication is not formal LAEV acceptance. This reconciliation does not authorize WP-0.8, Phase 1, implementation, deployment, or institutional operation.

## 7. Decision

PR #3 and PR #4 are now treated as one controlled consolidation stream on branch `wp-0.7-unified-reconciliation`, based on PR #4's reviewed evidence. This is a reconciliation workspace, not a claim that both PRs have been merged or that WP-0.7 is complete.

The three missing requirement records are confirmed blockers to declaring the combined register complete. The unified stream is not ready for merge to main until corrective actions 1–8 have been completed and the resulting checks pass.

---
End of ERX-WP-0.7-UNIFIED-RECONCILIATION-001


## Reconciliation execution update — 2026-11-28

Completed: restored all three omitted requirement IDs in traceability and identification registers; added corresponding source-fidelity and child-semantic evidence; extended validator to enforce traceability/source-review population parity; updated expected populations to 85/110; added unified branch to the workflow push trigger. Run #40 passed before the workflow trigger correction. Run #44 is the fresh post-correction verification. Remaining: verify child-level phase allocation and gap-register applicability for the three restored candidates; reconcile the branch with current `main`; verify all changed documents and PR checks before merge. No merge into `main` is authorized by this update.


## Phase-allocation completion — 2026-11-28

Activity 0.7.10 now records preliminary allocations for all 85 source candidates. The three restored candidates are allocated as follows: `ERX-REQ-OPS-0006` → Phase 3; `ERX-REQ-AVAIL-0003` → Phase 1; `ERX-REQ-INV-0005` → Phase 9. The 79 open specification gaps are all routed to their primary phases. This is planning-only and does not close gaps, approve child-level phase inheritance or authorize execution of later phases.
