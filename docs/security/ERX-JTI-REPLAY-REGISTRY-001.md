# JTI Replay Registry 001

Status: implementation committed to isolated branch; CI execution pending.

## Security objective

A valid signed authorization becomes single-use when Ed25519AuthorizationVerifier is configured with replay_registry. After signature and scope verification, the verifier atomically consumes (issuer, jti).

## Implemented

- Persistent SQLite consumed_jtis table with primary key (issuer, jti).
- BEGIN IMMEDIATE, unique constraints and monotonic registry sequence serialize competing connections/processes sharing one SQLite database file.
- Claims hash, timestamp, previous hash and entry hash form an auditable hash chain.
- Optional external witness stores sequence and head hash outside the database.
- Startup and consume-time checks fail closed on missing, malformed, stale or ahead witnesses.
- Verifier integration returns false when JTI consumption fails.
- Exact retries of the same signed grant may reuse the same operation idempotency key; the same JTI with a different operation key is rejected. Core transition methods bind the key to the action and event ID.

## Threat coverage and limits

| Threat | Result / boundary |
|---|---|
| Same process replay | Rejected by unique issuer/JTI |
| Independent processes | Serialized when sharing the same supported local SQLite database |
| Restart | Consumption persists |
| Two centres | Only when both use the same registry authority; not distributed consensus |
| Restore old DB only | Detected if external witness remains intact |
| Restore DB and witness together | Not detected; requires independently administered remote witness |
| Split brain / network partition | Not solved by SQLite |

The witness is a rollback detector, not a hardware monotonic counter. It must be stored outside the DB backup/restore domain. A crash after DB commit but before witness advancement leaves an inconsistency and causes fail-closed behavior requiring audited recovery.

## Operational requirements

- All centres in one replay domain must share the same issuer namespace and JTI uniqueness domain.
- Never use an in-memory registry for operational authorizations.
- Keep witness storage outside SQLite backups and outside the same rollback domain.
- Never reset the registry as a recovery shortcut.
- SQLite WAL is a same-host prototype; do not use an arbitrary network filesystem as a multi-centre database.
- Independent sites require a strongly consistent shared authority, initially PostgreSQL with unique constraints and serializable transactions plus independently witnessed audit checkpoints.
- During authority outage, ERX must fail closed on credential consumption while the official emergency call path continues independently.

## Tests added

- Same signed token rejected on second use.
- Independent connections share one spend domain.
- Persistence across close/reopen.
- Old database snapshot detected by external witness.
- Malformed witness rejected.
- Same JTI with altered claims rejected.

Run: python -m unittest discover -s tests -p 'test_jti_registry.py' -v
Run full suite: python -m unittest discover -s tests -v