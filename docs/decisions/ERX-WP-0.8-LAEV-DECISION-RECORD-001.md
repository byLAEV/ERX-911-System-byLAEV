# ERX-WP-0.8-LAEV-DECISION-RECORD-001

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Status | PREPARED FOR LAEV DECISION — NOT APPROVED |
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

The source documents do not fully settle the handling of a call that fails before all three completed phases. LAEV must decide whether such a case is represented as an incomplete/exception dossier without claiming three completed phase seals, or whether a defined closure event completes the third stage. Any resolution must preserve the three-stage call model and must never fabricate a successful transfer, operator protocol or conversation event.

## Approval record

| ADR | LAEV decision | Exact approved version / blob | Date | Evidence |
|---|---|---|---|---|
| ADR-001 | PENDING | — | — | — |
| ADR-002 | PENDING | — | — | — |
| ADR-003 | PENDING | — | — | — |
| ADR-004 | PENDING | — | — | — |
| ADR-005 | PENDING | — | — | — |
| ADR-006 | PENDING | — | — | — |
| ADR-007 | PENDING | — | — | — |
| ADR-008 | PENDING | — | — | — |

## Closeout rule

WP-0.8 cannot be marked COMPLETED / ACCEPTED until the eight decisions are explicitly recorded, the ADR files and decision register are synchronized to the exact approved versions, the technical review and traceability checks pass, and the WP-0.8 acceptance/closeout evidence is published.

No PR merge, Phase 0 closure, Phase 1 authorization, production implementation, OTS integration, or institutional deployment is implied by this record.
