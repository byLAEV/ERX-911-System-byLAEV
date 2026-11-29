# ERX-ADR-005 — Cross-center coordination and transfer authority

| Field | Value |
|---|---|
| ADR ID | ERX-ADR-005 |
| Version | 0.1.0 |
| Status | PENDING — NOT APPROVED |
| Work package | WP-0.8 |
| Decision authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
Roadmap identifies conflicting center transitions and call transfer. Institutional boundaries must remain explicit.

## 2. Problem
Define who may consume/transfer a call state and how concurrent acceptance or split-brain is prevented.

## 3. Alternatives to evaluate
1. Origin center issues one-time signed transfer capability consumed by receiving center.
2. Shared coordination service serializes transitions.
3. Federated centers exchange signed proposals and use agreed conflict authority.

## 4. Evaluation criteria
- Exactly one authoritative acceptance/session.
- No loss of emergency service during coordination failure.
- Transfer history auditable.
- Jurisdiction explicit.

## 5. Decision
**PENDING.** No alternative is adopted. LAEV remains the accountable decision authority. This draft does not authorize implementation.

## 6. Rationale for pending status
The sources establish the need and constraints but do not provide sufficient detail or authority to select an implementation safely. A proposal must not silently become an approved design.

## 7. Consequences and dependencies
- Clear but origin availability dependency.
- Simpler serialization but service dependency.
- Decentralized but requires consensus/authority model.

## 8. Sources
- ERX-ROADMAP-001 Phase 1.4 and integration.
- ERX-DEC-CAND-005.
- ERX-CONSENSUS-001 v0.1 remains proposal.

## 9. History
- 2026-11-29 — Initial WP-0.8 draft; PENDING.

---
