# ERX Official Candidate Hardening 001 — Remediation Record

**Status:** candidate hardening implemented; automated candidate gate PASS; external and institutional gates remain open.  
**Repository:** byLAEV/ERX-911-System-byLAEV  
**Candidate commit:** `1604fab8c98b13ada64e10476ecfb4ebb3bb5e96`  
**Pull request:** https://github.com/byLAEV/ERX-911-System-byLAEV/pull/57  
**Date:** 2026-11-29/30, UTC-06:00

## 1. Scope

This remediation addresses known failures in the JTI/security hardening branches and consolidates an official-candidate validation workflow for UTXO-01 and OTS-01. It does not claim invulnerability or production approval.

## 2. Findings and corrections

### F-01 — Ed25519 verifier accepted construction without persistent JTI registry

**Risk:** a correctly signed grant could be accepted without persistent replay protection when a caller constructed the verifier without a registry.

**Correction in `erx_utxo/auth.py`:**
- persistent `replay_registry.consume()` is mandatory at construction by default;
- missing registry raises `ValueError`;
- registry must expose a callable `consume()`;
- only an explicit `allow_unsafe_no_replay_registry=True` test-fixture setting permits isolated no-registry tests;
- registry SQLite/I/O errors are treated as denial, not authorization;
- token envelope and claim keys are exact;
- trust-root and Ed25519 signature lengths are checked;
- numeric time claims reject booleans;
- JTI must be nonempty and bounded;
- canonical JSON rejects NaN/Infinity.

### F-02 — Synthetic location fixture asserted institutional confirmation without institutional actor

**Risk:** the laboratory fixture incorrectly elevated a simulated device observation into `LOCATION_CONFIRMED`.

**Correction in `simulation/run_lab.py`:**
- changed the synthetic event to `LOCATION_OBSERVATION`;
- preserved its non-authoritative meaning;
- no test fixture now represents synthetic location as an institutionally confirmed fact.

This correction was backported to:
- `lab/erx-security-hardening-002`;
- `lab/erx-jti-replay-registry-001`.

### F-03 — Missing regression gate for mandatory registry and registry outage

**Correction:**
- added `tests/test_auth_registry_required.py`;
- verifies that default construction without a registry fails;
- verifies that a registry outage fails closed;
- verifies that the unsafe no-registry setting must be explicit.

### F-04 — No consolidated candidate workflow

**Correction:** added `.github/workflows/erx-official-candidate-security.yml` with Python 3.10, 3.11 and 3.12 matrix validation. It runs:
1. mandatory JTI registry tests;
2. persistent replay, concurrent-process and rollback tests;
3. UTXO single-use and concurrency tests;
4. Ed25519 and event-provenance adversarial tests;
5. exact OTS manifest-binding tests;
6. full regression suite;
7. synthetic emergency-call laboratory.

## 3. Candidate CI evidence

Workflow: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331686607

Candidate commit: `1604fab8c98b13ada64e10476ecfb4ebb3bb5e96`

| Python | Full regression suite | Job |
|---|---:|---|
| 3.10 | 76 passed | PASS |
| 3.11 | 76 passed | PASS |
| 3.12 | 76 passed | PASS |

Each matrix job also passed the focused JTI, rollback, UTXO concurrency, Ed25519, event-provenance, OTS exact-manifest and synthetic-lab steps.

The workflow's initial run on the preceding candidate commit failed because the newly introduced test-only bypass was not honored after the verifier was tightened. That was a genuine regression found by CI. The verifier was corrected to permit the bypass only when the explicit unsafe test flag is set; the subsequent candidate commit passed all three matrix jobs.

Additional branch evidence:
- PR #51 hardening branch synthetic lab after correction: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331767772 — PASS.
- PR #52 JTI branch after simulation and verifier corrections: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331807777 — PASS.
- PR #52 JTI focused matrix after correction: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46331813797 — PASS.

Historical failed runs are retained as audit evidence and are not deleted or reclassified. The corrected commits have their own successful executions.

## 4. Current candidate state

The consolidated security candidate is in PR #57:
https://github.com/byLAEV/ERX-911-System-byLAEV/pull/57

It remains a draft and has not been merged into `main`. The original PR #52 branch's historical failed runs remain visible; the later corrected branch head has successful CI. PR #54's earlier failure is also retained as history; its corrected adversarial candidate run passed.

## 5. Mandatory remaining gates before official release

1. **Real OTS:** run PR #55 workflow `stamp` mode with synthetic data against actual OpenTimestamps public calendars.
2. **Exact pair retrieval:** download the original JSON and its corresponding `.ots` proof from the stamping run; preserve bytes.
3. **Bitcoin-backed verification:** run `ots verify -f <original.json> <original.json.ots>` after proof upgrade; require Bitcoin block attestation.
4. **Independent verification:** repeat on a clean independent runner, and prove altered JSON, mismatched proof and truncated proof are rejected.
5. **Production JTI configuration:** ensure no production factory, deployment path or commercial config can enable the test-only bypass.
6. **Key lifecycle:** institutional trust-root rotation, revocation, compromise handling and key custody tests.
7. **Recovery:** test backup restore, stale snapshots, witness recovery and operational fail-closed procedures.
8. **PostgreSQL multi-centre:** separate implementation and testing for unique JTI/outpoint constraints, SERIALIZABLE transactions, network partitions, two independent centres and recovery. SQLite tests do not establish this.
9. **Telecom/PSAP integration:** controlled institution-approved environment only; no live emergency number or production caller in adversarial testing.
10. **Independent security review:** third-party penetration test and review of cryptographic and operational assumptions.

## 6. Non-interference requirement

ERX must never become a dependency that blocks official emergency-call handling. If ERX, the JTI registry, the database, OTS client or timestamp calendars fail, ERX must withhold its own authorization/evidence result as appropriate while the institution's official telephone emergency service continues independently.

## 7. Release decision

**Decision: candidate may continue through controlled adversarial testing; it is not yet the official production release.**

The 76-test green matrix is evidence that the current tested regressions pass in three Python versions. It is not proof that all attacks are impossible, that OTS has already anchored to Bitcoin, or that the prototype is ready for a live 911 institution.
