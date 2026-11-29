# ERX-ADR-007 — Independent verifier trust boundary and export contract

| Field | Value |
|---|---|
| ADR ID | ERX-ADR-007 |
| Version | 0.1.0 |
| Status | PENDING — NOT APPROVED |
| Work package | WP-0.8 |
| Decision authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
ERX Verifier is separate and verifies documents, signatures, transitions, files and temporal proofs. Its trust boundary and report format need definition.

## 2. Problem
Define inputs, trust anchors, validation steps, offline operation, result semantics and privacy-preserving export.

## 3. Alternatives to evaluate
1. Standalone verifier with signed evidence bundle and local institutional trust roots.
2. Independent verifier service.
3. Reference standalone implementation plus optional API.

## 4. Evaluation criteria
- Verifier does not trust assertions solely from component reviewed.
- Validate chain, signatures, schema, hashes and OTS separately.
- Report VALID/INVALID/INCOMPLETE/UNVERIFIABLE distinctly.
- Avoid raw sensitive data where commitments suffice.

## 5. Decision
**PENDING.** No alternative is adopted. LAEV remains the accountable decision authority. This draft does not authorize implementation.

## 6. Rationale for pending status
The sources establish the need and constraints but do not provide sufficient detail or authority to select an implementation safely. A proposal must not silently become an approved design.

## 7. Consequences and dependencies
- Offline auditability but trust-root distribution.
- Convenient but service dependency.
- Both modes but conformance tests required.

## 8. Sources
- ERX-ROADMAP-001 Verifier component and Phase 7.
- ERX-DEC-CAND-007.

## 9. History
- 2026-11-29 — Initial WP-0.8 draft; PENDING.

---
