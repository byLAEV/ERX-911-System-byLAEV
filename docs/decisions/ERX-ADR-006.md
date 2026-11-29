# ERX-ADR-006 — Atomic transitions, append-only call logs and recovery

| Field | Value |
|---|---|
| Version | 0.4.0 |
| Status | ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29 |
| Authority | LAEV |
| Date | 2026-11-29 |


## Formal decision
LAEV authorized adoption of the recommended direction for this ADR on 2026-11-29. This adoption approves the architectural direction and stated boundaries in this version; it does not approve deferred implementation profiles, production deployment, institutional certification or any detail explicitly left for a later work package.

## 1. Context
Each call has three phase UTXOs and one ordered call log committed through three OTS phase manifests. Operator availability has its own separate single-use UTXO lifecycle. Recovery must not duplicate a transfer, protocol-completion transition, closure or agent assignment; it must not resurrect a consumed call or availability UTXO.

## 2. Required invariants
- A UTXO input is consumed at most once.
- The authoritative local transaction commits consumption and successor creation atomically.
- Retries use stable operation/idempotency identifiers and return the prior result rather than create another effect.
- Transfer attempts distinguish pending, failed and accepted; only the institutionally defined successful acceptance event consumes UTXO-01.
- UTXO-02 cannot be created twice for the same call/protocol completion.
- UTXO-03 closes the communication once; incident/CAD work may continue independently.
- Call logs are append-only, ordered and linked to CALL_ID/SESSION_ID; corrections append linked correction events.
- OTS jobs are queued durably after each phase manifest is committed; OTS backlog/failure cannot block emergency operations.
- Restored snapshots are reconciled against a trusted monotonic journal/checkpoint before new UTXO spends are permitted.
- A stale backup cannot resurrect a consumed availability UTXO or reopen a closed call.
- Operator ONLINE choice alone is insufficient to issue availability if institutional readiness says busy, paused, signed out or unknown.

## 3. Alternatives
- Append-only journal plus transactional UTXO store and durable asynchronous OTS outbox.
- Replicated transactional database with monotonic snapshots and reconciliation.
- Local write-ahead log with institution-controlled replication.

## 4. Decision status
**ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29.** Atomicity, idempotency, append-only logs and stale-restore protections are mandatory. Storage engine, checkpoint authority, replication, retention, RPO/RTO and crash-recovery algorithm require approval.

## 5. Dependencies
ADR-001 defines the three call stages; ADR-002 availability lifecycle; ADR-003 manifests/log and OTS queue; ADR-005 transfer retries; ADR-007 verifier.

## 6. Sources
- UTXO-911-001 v1.0, sections 2–6.
- ERX-ROADMAP-001 v1.0, Phases 4, 6 and 9.
- Respuesta técnica a las observaciones de ERX-ROADMAP-001.
- LAEV clarification in this project conversation, 2026-11-29.

## 7. History
- 2026-11-29 — v0.1.0 initial.
- 2026-11-29 — v0.2.0 prior recovery rules.
- 2026-11-29 — v0.3.0 adds explicit three-stage log/OTS and transfer/availability idempotency boundaries.

- 2026-11-29 — v0.4.0 adopted by LAEV, scope-limited; deferred specifications remain open.

---
