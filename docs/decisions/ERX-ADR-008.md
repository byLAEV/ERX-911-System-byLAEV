# ERX-ADR-008 — Operational status and completion gate for ERX consensus

| Field | Value |
|---|---|
| ADR ID | ERX-ADR-008 |
| Version | 0.1.0 |
| Status | PENDING — NOT APPROVED |
| Work package | WP-0.8 |
| Decision authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
ERX-CONSENSUS-001 v0.1 is a proposal, not approved operational consensus. Multi-institutional use needs approved authority and conflict resolution.

## 2. Problem
Determine if initial single-institution module needs consensus and define approval path before federation.

## 3. Alternatives to evaluate
1. No distributed consensus initially; institution authority and atomic persistence govern local state.
2. Define minimal multi-node coordination before multi-center use.
3. Defer until ADR-005; retain v0.1 as proposal.

## 4. Evaluation criteria
- No production/federated consensus inferred from v0.1.
- Initial demonstrator can work without weakening local single-spend.
- Consensus needs membership, quorum, fault model, partitions, finality and recovery.
- Separate local validity from cross-institution coordination.

## 5. Decision
**PENDING.** No alternative is adopted. LAEV remains the accountable decision authority. This draft does not authorize implementation.

## 6. Rationale for pending status
The sources establish the need and constraints but do not provide sufficient detail or authority to select an implementation safely. A proposal must not silently become an approved design.

## 7. Consequences and dependencies
- Narrow initial scope but no shared multi-center state.
- Enables federation but increases scope.
- Keeps proposal status pending ADR-005.

## 8. Sources
- ERX-ROADMAP-001 consensus reference.
- ERX-DEC-CAND-008; DOC-ISS-011.

## 9. History
- 2026-11-29 — Initial WP-0.8 draft; PENDING.

---
