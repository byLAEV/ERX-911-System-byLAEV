# ERX-UTXO01-OTS01 adversarial validation plan 001

**Status:** IMPLEMENTATION / TEST GATE — NOT A SECURITY CERTIFICATION  
**Scope:** UTXO-01 and mandatory OTS-01 evidence for the first call phase  
**Safety boundary:** synthetic records and isolated test infrastructure only

## 1. Normative behavior preserved

This plan implements the existing ERX-WP-0.8 clarification:

- UTXO-01 represents the incoming 911 request and authorized transfer.
- OTS-01 commits to the exact phase-01 JSON manifest: incoming request, institution/endpoint, regional routing, and successful or failed transfer outcome.
- OTS-01 is mandatory evidence for phase 01. A missing, mismatched, corrupt, or unverifiable proof means the evidence status is NOT_VERIFIED; it must never be reported as verified.
- OTS submission and confirmation are asynchronous. OTS outage or delay must not block, reject, disconnect, delay, or deprioritize the official emergency call path.
- Institutional endpoint and destination/operator authorization comes from configured institutional trust roots and scoped cryptographic grants. OTS does not authenticate an operator or prove the truth of a recorded event.
- A phase-01 authorization/transition may be recorded before a public timestamp proof is returned, but commercial evidence acceptance must distinguish PENDING from VERIFIED. It must not claim timestamp verification until an independent verifier validates the proof against the exact original manifest.
- No Phase-1 source conflict or UTXO transition semantics may be silently changed by this security branch.

## 2. Attack matrix

| ID | Adversarial input | Required result | Evidence |
|---|---|---|---|
| U01-01 | Reuse phase-01 outpoint | Second spend rejected | Existing UTXO tests |
| U01-02 | Same event ID, altered request | Rejected | Existing idempotency tests |
| U01-03 | Cross-call outpoint substitution | Rejected | Existing UTXO tests |
| U01-04 | Wrong phase predecessor | Rejected | Existing UTXO tests |
| U01-05 | Concurrent spend in shared SQLite authority | Exactly one winner | Existing concurrency tests |
| U01-06 | Two OS processes consume same JTI | Exactly one accepted | JTI registry tests |
| U01-07 | Unknown issuer / invalid signature / altered claims | Rejected | Auth adversarial tests |
| U01-08 | Boolean timestamps / expired / future grant | Rejected | Auth adversarial tests |
| U01-09 | Unsigned institutional operator assertion | Rejected without mutation | Security hardening tests |
| OTS-01 | Proof absent | PENDING / NOT_VERIFIED, never VERIFIED | OTS policy tests |
| OTS-02 | Proof does not match exact manifest | Rejected by exact-manifest verifier | OTS CLI tests |
| OTS-03 | Symlink or missing manifest/proof | Rejected | OTS CLI tests |
| OTS-04 | OTS CLI timeout/outage | Evidence remains pending; emergency path unaffected | OTS bridge tests |
| OTS-05 | Calendar proof not yet upgraded | PENDING, retry later | Operational test gate |
| OTS-06 | Proof from another call/manifest | Rejected | Independent verifier test gate |
| ROL-01 | Restore old SQLite DB while external witness remains current | Fail closed | JTI rollback test |
| ROL-02 | Restore DB and witness together | Not detected by local witness; remote witness required | Explicit residual risk |
| DIST-01 | Two independent SQLite snapshots | Both may accept; documented failure of distributed guarantee | Adversarial reproduction PR #50 |

## 3. Current implementation boundaries

The current engine uses SQLite as a single-authority prototype. SQLite atomicity is not global uniqueness across independent database copies, hosts or centres. PostgreSQL SERIALIZABLE shared authority, synchronous durability, fencing, failover and partition testing are a separate stage and are not claimed by this branch.

The current OTS bridge must verify a proof against the exact manifest using the equivalent of `ots verify -f <manifest> <proof>`. A successful mocked subprocess unit test is not evidence of a real Bitcoin timestamp proof. A real proof requires a finalized synthetic manifest, calendar submission, proof retrieval/upgrade as applicable, and independent verification.

The local rollback witness detects a database-only rollback if the witness remains outside the restore domain. It cannot detect simultaneous rollback or compromise of both stores.

## 4. Execution protocol

1. Run focused UTXO, authentication, JTI, security-hardening and OTS tests.
2. Run the complete test suite on supported Python versions.
3. Run the adversarial reproductions and classify them as REPRODUCED vulnerabilities, not security passes.
4. For each confirmed vulnerability, preserve a reproducer, fix, regression test and before/after evidence.
5. Keep real OTS network anchoring and multi-centre PostgreSQL tests as separate environment-dependent gates.
6. Never use a live emergency number, production PSAP, real caller, real operator, or institutional credentials in this laboratory.

## 5. Acceptance states

- PASS: the control resisted the specified test.
- FAIL: the control was broken.
- REPRODUCED: the test intentionally reproduced a vulnerability.
- BLOCKED: required external infrastructure was unavailable.
- NOT RUN: no execution evidence exists.

No claim of invulnerability, production readiness, telecom interoperability, institutional certification or safe multi-centre operation is authorized by a green unit-test suite alone.

## 6. Emergency non-interference

Failure or unavailability of ERX, the JTI registry, SQLite/PostgreSQL, OTS calendars, or timestamp verification must not interrupt the official telephone emergency service. ERX may withhold its own positive authentication/evidence result; the institution's independent emergency procedures continue.
