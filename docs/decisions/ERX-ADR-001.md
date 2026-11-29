# ERX-ADR-001 — Communication state machine

| Field | Value |
|---|---|
| ADR ID | ERX-ADR-001 |
| Version | 0.1.0 |
| Status | PENDING — NOT APPROVED |
| Work package | WP-0.8 |
| Decision authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
Call flow: receipt/waiting, operator acceptance and initial protocol, then closure. The approved DP-02 disposition says acceptance is an authenticated event/sub-state in atomic UTXO-01→02, not a fourth spendable output.

## 2. Problem
Define canonical call states, spendable outputs, guards, exceptional paths and acceptance semantics.

## 3. Alternatives to evaluate
1. Three spendable stage outputs with acceptance event inside atomic 01→02.
2. Additional spendable outputs for assignment, greeting and declaration.
3. Three stage outputs plus signed append-only internal events.

## 4. Evaluation criteria
- Preserve DP-02.
- Single-use consumption and atomic transition.
- Emergency handling continues if ERX/OTS fails.
- Auditable event sequence.

## 5. Decision
**PENDING.** No alternative is adopted. LAEV remains the accountable decision authority. This draft does not authorize implementation.

## 6. Rationale for pending status
The sources establish the need and constraints but do not provide sufficient detail or authority to select an implementation safely. A proposal must not silently become an approved design.

## 7. Consequences and dependencies
- Three-output approach best aligns with DP-02 but needs confirmation.
- Extra outputs may conflict with DP-02.
- Event model preserves detail but requires event integrity rules.

## 8. Sources
- ERX-ROADMAP-001 §§3.1, Phase 1.
- UTXO-911-001 §§2–4, 6–8.
- ERX-DEC-CAND-001; WP-0.3 DP-02.

## 9. History
- 2026-11-29 — Initial WP-0.8 draft; PENDING.

---
