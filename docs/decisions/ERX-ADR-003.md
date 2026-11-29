# ERX-ADR-003 — Event manifest and transactional UTXO data boundary

| Field | Value |
|---|---|
| ADR ID | ERX-ADR-003 |
| Version | 0.1.0 |
| Status | PENDING — NOT APPROVED |
| Work package | WP-0.8 |
| Decision authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
ERX separates event documents/manifests from transactional UTXO records. The 911 flow requires JSON manifests for receipt, operator protocol and final closure.

## 2. Problem
Specify field ownership, canonical serialization, identifiers, hashes and non-circular linkage.

## 3. Alternatives to evaluate
1. Event JSON holds operational facts; UTXO holds transaction identity/state/references/commitments.
2. Duplicate selected fields in both records.
3. Canonical envelope with separate transaction and evidence objects.

## 4. Evaluation criteria
- No circular hash/signature dependency.
- Stable canonical JSON serialization.
- Minimize personal/medical/location data.
- Verifier can validate linkage without unnecessary sensitive content.

## 5. Decision
**PENDING.** No alternative is adopted. LAEV remains the accountable decision authority. This draft does not authorize implementation.

## 6. Rationale for pending status
The sources establish the need and constraints but do not provide sufficient detail or authority to select an implementation safely. A proposal must not silently become an approved design.

## 7. Consequences and dependencies
- Less duplication but needs references.
- Self-contained but consistency risk.
- Expressive but needs strict schema/versioning.

## 8. Sources
- ERX-ROADMAP-001 Phase 2.1.
- UTXO-911-001 §§2–4.
- ERX-DEC-CAND-003.

## 9. History
- 2026-11-29 — Initial WP-0.8 draft; PENDING.

---
