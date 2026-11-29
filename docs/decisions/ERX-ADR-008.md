# ERX-ADR-008 — Consensus scope and operational approval boundary

| Field | Value |
|---|---|
| Version | 0.2.0 |
| Status | PENDING — SCOPE BOUNDARY CLARIFIED; CONSENSUS MODEL NOT APPROVED |
| Authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
ERX-CONSENSUS-001 v0.1 is a proposal, not an approved operational consensus. The 911 use case requires single-use call-stage transitions and, if multiple centers participate, an explicit way to prevent conflicting ownership or duplicate acceptance. The existence of UTXO state transitions does not by itself imply that a distributed consensus network is required for a single institution.

## 2. Decision problem
Determine the scope in which institution-controlled atomic state transitions are sufficient and the conditions that would require a separately approved multi-institution coordination or consensus protocol.

## 3. Alternatives
1. **Single-institution initial scope:** one institution's authoritative system validates and persists UTXO transitions atomically; no distributed consensus is claimed or required for the initial bounded module.
2. **Multi-center coordination before expansion:** specify membership, authorization, quorum/finality, partition and recovery behavior before any shared multi-center state is used.
3. **Defer consensus decision:** retain ERX-CONSENSUS-001 v0.1 as a proposal until ADR-005 transfer authority and the intended deployment topology are settled.

## 4. Minimum requirements if distributed consensus is proposed
- Explicit participant membership and institutional identity.
- Admission, suspension and removal rules.
- Authorization model for call transitions and transfer events.
- Quorum and finality definitions.
- Fault model, including Byzantine or merely crash-fault assumptions.
- Network partition and degraded-operation behavior.
- Conflict resolution and prevention of two authoritative active call owners.
- Recovery, replay protection and monotonic state history.
- Evidence and independent verification rules.
- Emergency-service continuity when the coordination network is unavailable.

## 5. Evaluation criteria
- Local single-use UTXO validity is not conflated with multi-node consensus.
- Initial 911 module can be evaluated without asserting federation.
- Multi-center operation is not enabled without an approved coordination model.
- Consensus does not place OTS or a public blockchain timestamp in the emergency call critical path.
- No unsupported claim of production or institutional readiness.

## 6. Decision
**PENDING — consensus model not approved.** The scope boundary above is the review baseline. LAEV must decide whether WP-0.8 should select a single-institution initial model or defer the consensus decision pending ADR-005. ERX-CONSENSUS-001 v0.1 remains proposal-only until separately reviewed and approved.

## 7. Rationale
A UTXO-style state machine can enforce single-use transitions within one authoritative system without automatically requiring a distributed consensus protocol. Cross-center coordination introduces additional authority, partition and finality questions. These should not be assumed solved by the three call UTXOs or by OTS.

## 8. Consequences and dependencies
- ADR-005 must define the transfer and cross-center ownership problem.
- ADR-006 must define local recovery and stale-state protection.
- ADR-007 must verify local transition validity separately from any consensus proof.
- Any federation proposal requires its own threat model, fault model, test plan and explicit LAEV approval.

## 9. Sources
- ERX-ROADMAP-001, consensus reference and Phase 1.
- ERX-WP-0.8-CLARIFICATION-001.
- ERX-DEC-CAND-008; DOC-ISS-011.
- ERX-CONSENSUS-001 v0.1 — proposal only, not operational approval.

## 10. History
- 2026-11-29 — v0.1.0 initial draft.
- 2026-11-29 — v0.2.0 clarified local UTXO validity versus multi-center consensus; consensus model remains pending.

---
