# SEC-02 — Adversarial Double-Spend Experiment

**Project:** ERX-911 System byLAEV  
**Status:** Executable test campaign / CI evidence pending  
**Scope:** UTXO-01 single-use authorization, replay, concurrency and authority separation  
**Safety:** Synthetic identifiers and isolated SQLite databases only. No public emergency-service infrastructure is contacted.

## Objective

Determine exactly which uniqueness property the current `ERXUTXOEngine` enforces, and where that property stops. SEC-02 is not a claim of global distributed consensus.

## Baseline under test

The experiment targets the implementation at parent commit `a99d6eba9f04aae14e58b4457415de04a6c24272`.

Relevant implementation characteristics observed in `erx_utxo/core.py`:
- SQLite transaction boundary uses `BEGIN IMMEDIATE`.
- A conditional UPDATE spends an outpoint only when `spent_by IS NULL`.
- Operation IDs are stored with a canonical request hash for idempotency.
- UTXO state, event log and OTS outbox are written in the same local transaction.
- Institutional authentication is explicitly injected as booleans in this non-production prototype.

## Test cases

| ID | Attack | Expected observation |
|---|---|---|
| SEC-02-01 | Sequential reuse of consumed outpoint | Second spend rejected |
| SEC-02-02 | 32 concurrent spend attempts against one shared database | Exactly one accepted |
| SEC-02-03 | Retry same event ID and same request | Idempotent identical result |
| SEC-02-04 | Reuse event ID with changed payload | Rejected |
| SEC-02-05 | Two independent authorities initialized with identical logical state | Both can accept; demonstrates absence of global uniqueness |

SEC-02-05 is an intentionally positive reproduction of an architectural limitation. Its test passes when both authorities accept, because the purpose is to preserve and make repeatable the failure condition. It must not be counted as proof of protection.

## Evidence and reproducibility

The dedicated GitHub Actions workflow runs these tests against the checked-out code and records the commit SHA, workflow run, test names and stdout. Preserve the workflow run and logs before changing implementation. A later fix must rerun the same tests unchanged; SEC-02-05 must only be changed after a distributed coordination/consensus design is specified and tested.

## Security interpretation

A single shared SQLite database can serialize writers. It cannot, by itself, coordinate isolated databases. Therefore evidence can support at most:

> Under tested single-authority/shared-database conditions, the prototype rejects sequential and concurrent duplicate consumption.

It cannot support:

> Two disconnected or independently administered authorities globally cannot accept the same authorization.

## Not covered yet

Crash/power-loss fault injection, stale backup restoration, filesystem corruption, process kill at transaction boundaries, authenticated institutional signatures, key rotation/revocation, OTS submission/Bitcoin proof verification, Byzantine consensus, network partitions, eclipse/Sybil attacks and independent third-party review remain separate campaigns.

## Acceptance gate

Do not merge PR #60 or declare UTXO-01 production-ready based solely on SEC-02. Require:
1. CI green on the exact reviewed commit.
2. One accepted spend maximum for the declared authority model.
3. Explicitly specified distributed uniqueness mechanism before any global guarantee.
4. Immutable retention of the initial failing reproduction and all later reruns.
5. Separate OTS-01 verification evidence.
