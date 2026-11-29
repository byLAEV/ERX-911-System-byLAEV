# ERX-ADR-002 — Independent agent availability lifecycle

| Field | Value |
|---|---|
| ADR ID | ERX-ADR-002 |
| Version | 0.1.0 |
| Status | PENDING — NOT APPROVED |
| Work package | WP-0.8 |
| Decision authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
The agent availability cycle is independent from each call's UTXO lifecycle. A call closing does not itself prove an agent is ready for another call.

## 2. Problem
Define availability states, authority, assignment lock, pause/unavailable behavior, release, timeout and recovery.

## 3. Alternatives to evaluate
1. AVAILABLE→RESERVED→BUSY→RELEASE_PENDING→AVAILABLE, plus PAUSED/UNAVAILABLE.
2. Binary AVAILABLE/UNAVAILABLE with one-time reservation token.
3. Institution-specific states mapped to a minimal canonical set.

## 4. Evaluation criteria
- Never consume one availability output twice.
- No AVAILABLE while busy, paused, signed out or status unknown.
- Call closure only releases availability after authorized readiness check.
- Availability failure must not delay emergency handling.

## 5. Decision
**PENDING.** No alternative is adopted. LAEV remains the accountable decision authority. This draft does not authorize implementation.

## 6. Rationale for pending status
The sources establish the need and constraints but do not provide sufficient detail or authority to select an implementation safely. A proposal must not silently become an approved design.

## 7. Consequences and dependencies
- Expressive but more transitions.
- Simpler but less descriptive.
- Flexible but requires mapping rules.

## 8. Sources
- ERX-ROADMAP-001 Phase 1.
- UTXO-911-001 §§4.5–5.
- ERX-DEC-CAND-002; DOC-ISS-010 / DP-03.

## 9. History
- 2026-11-29 — Initial WP-0.8 draft; PENDING.

---
