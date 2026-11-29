# ERX-ADR-002 — Independent operator availability lifecycle

| Field | Value |
|---|---|
| Version | 0.2.0 |
| Status | PENDING — REQUIREMENT BASELINE CLARIFIED; IMPLEMENTATION NOT APPROVED |
| Authority | LAEV |
| Date | 2026-11-29 |

## 1. Controlling requirement
The three call UTXOs represent authorized 911 reception, authorized operator/initial protocol, and conversation closure. Operator availability is a separate lifecycle, not a fourth call UTXO.

After UTXO-03 closes the conversation, a new availability authorization may be issued only if the operator is actually ready and institutionally permitted to receive another call. If the operator sets themselves unavailable, is busy, paused, signed out or cannot be verified, no AVAILABLE authorization is active.

## 2. Decision problem
Define availability states, authority, assignment lock, pause/unavailable behavior, release and recovery without changing the three call UTXOs.

## 3. Alternatives
1. AVAILABLE → RESERVED/ASSIGNED → BUSY → RELEASE_PENDING → AVAILABLE, with PAUSED/UNAVAILABLE and UNKNOWN/RECOVERY.
2. Binary AVAILABLE/UNAVAILABLE with one-time assignment token and busy lock.
3. Institution-native states mapped to a minimal ERX canonical set.

## 4. Required behavior
| Agent condition | Availability authorization |
|---|---|
| Institution confirms ready and operator is AVAILABLE | Fresh AVAILABLE state may be issued |
| Incoming call assigned | AVAILABLE consumed once; reservation/busy established |
| Operator conducting call | No AVAILABLE state |
| Operator sets unavailable/paused | No AVAILABLE; existing authorization invalidated by controlled transition |
| Operator signs out | No AVAILABLE |
| State unknown, stale or unreconciled | No AVAILABLE; fail closed for new assignment |
| UTXO-03 closes call | Availability is not automatically restored |
| Operator confirmed ready after closure | Fresh AVAILABLE state may be issued |

## 5. Invariants
- Availability outputs are independent of call UTXO-01/02/03.
- One AVAILABLE authorization supports at most one assignment.
- No incompatible concurrent calls use the same availability authorization.
- Call closure does not prove operator readiness.
- Unavailable/paused prevents new assignment.
- Unknown/stale status is not AVAILABLE.
- Availability/evidence failures must not delay the emergency call; institutional dispatch fallback remains available.

## 6. Evaluation and decision
Alternative 1 expresses the operational distinctions; alternative 2 is simpler but less expressive; alternative 3 supports integration but requires normative mapping.
**PENDING — implementation decision not approved.** Separation from call UTXOs and no-AVAILABLE-while-unavailable are controlling requirements. Canonical vocabulary, transition authority, expiry/lease and recovery need LAEV review.

## 7. Consequences and dependencies
- ADR-001 owns the three-stage call lifecycle.
- ADR-004 defines credentials authorizing availability changes.
- ADR-005 defines cross-center assignment/transfer.
- ADR-006 prevents stale restore from resurrecting consumed AVAILABLE outputs.
- Tests cover double assignment, unavailable toggles, stale status, call closure without readiness, sign-out and recovery.

## 8. Sources
- ERX-WP-0.8-CLARIFICATION-001.
- ERX-ROADMAP-001, Phase 1.
- UTXO DE COMUNICACIÓN 911 byLAEV.
- WP-0.3 DOC-ISS-010 / DP-03; ERX-DEC-CAND-002.

## 9. History
- 2026-11-29 — v0.1.0 initial draft.
- 2026-11-29 — v0.2.0 clarified separate availability lifecycle and no automatic AVAILABLE on call closure.

---
