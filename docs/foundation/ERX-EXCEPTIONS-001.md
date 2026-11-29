# ERX-EXCEPTIONS-001 — Failure, Exception and Recovery Catalogue

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Status | FOUNDATION SPECIFICATION — DRAFT / LAEV APPROVAL PENDING |
| Phase | 1 |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Governing rule

An exception must never be converted into a false successful transition. Emergency handling remains under the institution's existing 911 authority and fallback. OTS is evidence-only and never blocks service.

| ID | Scenario | Required ERX behavior | UTXO/evidence result | Resolution boundary |
|---|---|---|---|---|
| EX-001 | Two agents attempt to accept one call | serialize assignment/acceptance; one authoritative winner | only one valid acceptance; losing attempt logged | institution dispatch authority |
| EX-002 | One agent receives two simultaneous assignments | conditional single-use availability spend | one assignment consumes output; second rejected | authoritative local store |
| EX-003 | Regional transfer fails | record failure and invoke approved native fallback | UTXO-01 not represented as accepted; no false OTS-01 success | telephony/routing authority |
| EX-004 | Transfer acknowledgement times out | mark UNKNOWN; reconcile attempt/nonce before retry | no duplicate acceptance or second active owner | institution must resolve uncertain ownership |
| EX-005 | Destination center does not respond | retain pending/failure; invoke fallback | no accepted transfer UTXO event | originating center remains responsible until confirmed handoff |
| EX-006 | Inter-center transfer requested | do not enable unless both authorities and handoff finality are defined | no cross-center atomicity claim | ADR-005 and later federation phase |
| EX-007 | ERX service unavailable | route/continue through institution-native 911 system | ERX may record later reconciliation; never delay call | institution operational plan |
| EX-008 | Telephony disconnects mid-call | preserve known call/session state; reconnect/reconcile using stable IDs | do not create duplicate phase output; closure only when authoritative terminal event known | institution telephony adapter |
| EX-009 | Operator protocol incomplete | do not create UTXO-02 as completed | record incomplete/exception event; operator continues native procedure | supervisor/protocol authority |
| EX-010 | Duplicate callback/retransmission | same key and same request returns prior result | no duplicate UTXO, event or phase OTS commitment | idempotency store |
| EX-011 | Same key with changed payload | reject collision and retain security event | no state transition | security review |
| EX-012 | OTS calendar unavailable or proof pending | continue emergency handling and queue/retry independently | OTS status PENDING/RETRY; no call-state change | asynchronous evidence worker |
| EX-013 | OTS proof cannot be upgraded | retain original manifest and .ots; report INCOMPLETE/UNVERIFIABLE, not call-invalid | no UTXO rollback | evidence operations |
| EX-014 | Closure race or duplicate hang-up | atomic terminal transition; one winner | one UTXO-03 and one phase-03 commitment | authoritative call store |
| EX-015 | Correction after closure | append linked correction; never mutate sealed manifest/log snapshot | original OTS remains verifiable | correction authority |
| EX-016 | Stale backup restored | quarantine writes; reconcile with trusted monotonic journal/checkpoint before enabling spends | never resurrect spent outputs or credentials | recovery authority |
| EX-017 | Institutional credential revoked/expired | evaluate credential validity at event time and current status separately | reject unauthorized new transition; preserve prior signed evidence | institutional trust authority |
| EX-018 | Location unavailable/uncertain | record unknown/approximate with provenance and confidence; do not fabricate precision | call continues | location service / operator |
| EX-019 | Agent status stale/unknown | fail closed for ERX assignment; retain native dispatch | no AVAILABLE output | institution readiness authority |
| EX-020 | Database/storage failure | stop ERX state mutation, not emergency call handling; invoke fallback | no partial committed transition | storage/recovery operator |
| EX-021 | Privacy breach or unauthorized evidence access | isolate access path, preserve audit evidence, follow institutional incident process | no alteration of call UTXO history | institution privacy/security authority |
| EX-022 | CAD/incident remains open after call ends | keep call closure distinct from incident closure | UTXO-03 closes communication only | CAD authority |

## 2. Recovery principles

- Reconciliation precedes write reactivation after restore.
- A backup is not authoritative merely because it is the newest available file.
- Monotonic sequence/checkpoint authority and anti-rollback mechanism must be selected in ADR-006 and a later recovery design.
- Recovery never changes an old event to make a new state valid.
- Uncertain states are quarantined from new ERX assignments; emergency fallback remains available.
- OTS backlog recovery is independent from call-state recovery.

## 3. Deferred design matters

The exact RPO/RTO, checkpoint authority, replication, encryption at rest, key custody, retention, data residency and incident response integration are not specified by the source baseline and remain later decisions. This catalogue does not select them silently.

## 4. Approval

This catalogue is a Phase 1 draft. LAEV approval is pending. It does not authorize live 911 operation or institutional deployment.
