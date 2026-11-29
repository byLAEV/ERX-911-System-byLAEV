# ERX-ADR-006 — Recovery, monotonic history and consumed-output protection

| Field | Value |
|---|---|
| Version | 0.2.0 |
| Status | PENDING — SAFETY INVARIANTS CLARIFIED; RECOVERY DESIGN NOT APPROVED |
| Authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
ERX uses single-use UTXO transitions for the three call stages and a separate operator availability lifecycle. Recovery must not resurrect a consumed call or availability output, duplicate an active call, restore an operator to AVAILABLE incorrectly, or rewrite a closed conversation. OTS is asynchronous evidence anchoring and is not part of the emergency transaction commit path.

## 2. Decision problem
Define durable atomic writes, monotonic sequence/version markers, replay/idempotency controls, journal/checkpoint strategy, backup restoration and reconciliation between replicas.

## 3. Required invariants
- Once an input UTXO is consumed, recovery must never make it spendable again.
- Consumption of the input and creation of its successor are atomic or recoverable to exactly one valid outcome.
- Repeated delivery/retry of the same event or transaction is idempotent and cannot create duplicate successor outputs.
- Call-stage history is append-only; corrections create linked records rather than rewriting old evidence.
- Restored state must be checked against the latest trusted monotonic checkpoint/authority before accepting new transitions.
- A stale replica or backup cannot override a newer accepted state.
- A closed call remains closed after restart/restore.
- An operator availability output consumed for assignment cannot be restored as AVAILABLE from a stale snapshot.
- OTS backlog or unavailable timestamp service does not block local durable call-state recording or emergency response.

## 4. Alternatives
1. Append-only event journal, transactional UTXO store and monotonic checkpoints.
2. Replicated database with linearizable writes and signed snapshots.
3. Local durable write-ahead log with institution-controlled replication and independent reconciliation.

## 5. Evaluation criteria
- Atomicity and crash consistency.
- Prevention of double-spend after retry, restart and restore.
- Recovery time and recovery point objectives defined by institution.
- Verifiable reconciliation and audit history.
- No dependence on OTS confirmation for emergency operations.
- Explicit partition/stale-replica behavior.

## 6. Decision
**PENDING — recovery design not approved.** The invariants above are mandatory evaluation requirements. Storage engine, replication, checkpoint authority, restore protocol and RPO/RTO need explicit design and approval.

## 7. Rationale
The main failure to prevent is not merely data loss; it is resurrection of a consumed authorization. A restored database must not be allowed to recreate an AVAILABLE operator or active call UTXO that has already been consumed. Historical evidence and current spendability must be reconciled separately.

## 8. Consequences and dependencies
- ADR-001 defines the call transition chain.
- ADR-002 defines availability output lifecycle.
- ADR-005 defines ownership during inter-center transfer.
- ADR-007 must independently detect invalid/replayed/restored state.
- Tests must inject crashes between consume/create, duplicate requests, stale restore, replica lag, partition and delayed OTS anchoring.

## 9. Sources
- ERX-ROADMAP-001, Phase 1.4 and recovery/testing requirements.
- ERX-WP-0.8-CLARIFICATION-001.
- ERX-DEC-CAND-006.

## 10. History
- 2026-11-29 — v0.1.0 initial draft.
- 2026-11-29 — v0.2.0 aligned recovery invariants to three call UTXOs and separate availability; recovery design remains pending.

---
