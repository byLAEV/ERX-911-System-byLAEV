# ERX-WP-0.8-LAEV-DECISION-RECORD-001

| Field | Value |
|---|---|
| Version | 0.2.0 |
| Status | EIGHT ADR DIRECTIONS ADOPTED — WP-0.8 CLOSEOUT PENDING |
| Work package | WP-0.8 |
| Authority | LAEV |
| Date | 2026-11-29 |

## Purpose

Provide one controlled place for LAEV to adopt or reject the eight ADR alternatives. This document is a decision aid only. No selection below is recorded as approved. A recommendation is not an approval.

## Recommended decision package

| ADR | Recommended default | Explicit decision required from LAEV |
|---|---|---|
| ADR-001 — Call lifecycle | Adopt exactly three call-stage UTXOs: incoming/authorized transfer; operator initial protocol completed; conversation closure. Treat successful transfer acceptance as an event in phase 1, not a fourth output. | APPROVE / REJECT / RETURN FOR REVISION |
| ADR-002 — Availability | Adopt a separate agent-availability UTXO lifecycle. Issue only after operator selects ONLINE and the institution confirms readiness; consume once on assignment. | APPROVE / REJECT / RETURN FOR REVISION |
| ADR-003 — Manifests and OTS | Adopt three phase JSON manifests, one append-only call log, and exactly three phase commitments. Keep OTS asynchronous and outside emergency path. Defer exact schema, canonicalization and signature profile to Phase 2 decisions. | APPROVE / REJECT / RETURN FOR REVISION |
| ADR-004 — Identity and trust | Require institution-managed trust anchors and signed endpoint, destination, operator and workstation events. Do not freeze a specific algorithm or certificate profile until institutional interoperability review. | APPROVE / REJECT / RETURN FOR REVISION |
| ADR-005 — Transfer | Limit initial demonstrator to one institutional authority domain. Defer inter-center federation until mutual authentication, destination acceptance, origin relinquishment, timeout, partition and reconciliation are formally specified. | APPROVE / REJECT / RETURN FOR REVISION |
| ADR-006 — Atomicity and recovery | Require atomic spend/create/history/idempotency/outbox, append-only logs, and quarantine/reconciliation after stale restore. Leave production database, replication, checkpoint authority and RPO/RTO open for later design. | APPROVE / REJECT / RETURN FOR REVISION |
| ADR-007 — Verification | Require an independently executable verifier with separate results for UTXO, identity, log integrity and OTS. OTS pending must report INCOMPLETE, not INVALID. | APPROVE / REJECT / RETURN FOR REVISION |
| ADR-008 — Consensus boundary | Adopt local institutional transaction authority for the first demonstrator; do not introduce distributed consensus or a blockchain of its own without a demonstrated multi-center need. | APPROVE / REJECT / RETURN FOR REVISION |

## Cross-cutting unresolved item

**Still pending:** The source documents do not fully settle the handling of a call that fails before all three completed phases. This authorization does not decide whether such a case is represented as an incomplete/exception dossier without claiming three completed phase seals, or whether a defined closure event completes the third stage. That decision remains explicitly open. Any resolution must preserve the three-stage call model and must never fabricate a successful transfer, operator protocol or conversation event.

## Approval record

| ADR | LAEV decision | Exact approved version / blob | Date | Evidence |
|---|---|---|---|---|
| ADR-001 | APPROVED — SCOPE-LIMITED | v0.4.0 / bdedca5fc52457a669805feab06f6cdee5af4315 | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-002 | APPROVED — SCOPE-LIMITED | v0.4.0 / 847eec274ff1444e860c4d4c50549ea7cb4a6ca1 | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-003 | APPROVED — SCOPE-LIMITED | v0.4.0 / 22442d8c668b8d7d24becf7c5a1820eeddb8a481 | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-004 | APPROVED — SCOPE-LIMITED | v0.4.0 / dcdf8ad23ee67865cdf66a818cc658e87a1e3d95 | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-005 | APPROVED — SCOPE-LIMITED | v0.4.0 / c7a13de58de0aea2a5f7b5894f0dc202f97fcb05 | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-006 | APPROVED — SCOPE-LIMITED | v0.4.0 / ebdb5f6e0c00aebdd7f3e684e97686cab6e25f6a | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-007 | APPROVED — SCOPE-LIMITED | v0.4.0 / be42aca4a5dcf6a0513f3fe601b7edca40b4bb43 | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-008 | APPROVED — SCOPE-LIMITED | v0.4.0 / c31f3f1ed0eb62f75fe09be445b2c4d035ec5677 | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |

## Closeout rule

WP-0.8 cannot be marked COMPLETED / ACCEPTED until the eight decisions are explicitly recorded, the ADR files and decision register are synchronized to the exact approved versions, the technical review and traceability checks pass, and the WP-0.8 acceptance/closeout evidence is published.

No PR merge, Phase 0 closure, Phase 1 authorization, production implementation, OTS integration, or institutional deployment is implied by this record.
