# ERX-ADR-006 — Recovery, reconciliation and monotonic state history

| Field | Value |
|---|---|
| ADR ID | ERX-ADR-006 |
| Version | 0.1.0 |
| Status | PENDING — NOT APPROVED |
| Work package | WP-0.8 |
| Decision authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
The system must not resurrect consumed UTXOs, closed sessions or revoked credentials after stale-backup restore or outage recovery.

## 2. Problem
Define durable commits, monotonic markers, reconciliation, idempotency and adversarial restore behavior.

## 3. Alternatives to evaluate
1. Append-only event journal + transactional UTXO store + monotonic checkpoint.
2. Replicated database with linearizable writes and signed snapshots.
3. Local durable WAL with institution-controlled replication and verifier reconciliation.

## 4. Evaluation criteria
- Consumed output never spendable after restore.
- Atomic consume/create.
- Idempotent retries.
- Defined RPO/RTO.
- Stale replica cannot override newer state.

## 5. Decision
**PENDING.** No alternative is adopted. LAEV remains the accountable decision authority. This draft does not authorize implementation.

## 6. Rationale for pending status
The sources establish the need and constraints but do not provide sufficient detail or authority to select an implementation safely. A proposal must not silently become an approved design.

## 7. Consequences and dependencies
- Auditable but needs checkpoint design.
- Strong consistency but infrastructure dependency.
- Practical but needs replication guarantees.

## 8. Sources
- ERX-ROADMAP-001 Phase 1.4 and Phase 9.
- ERX-DEC-CAND-006.

## 9. History
- 2026-11-29 — Initial WP-0.8 draft; PENDING.

---
