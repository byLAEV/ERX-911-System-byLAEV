# ERX-911 System byLAEV
# Official Technical Status and Test Results Report
## ERX-UTXO-01 / OTS-01 — Report 001

**Report cut-off:** 2026-11-29 18:46 (UTC-06:00)  
**Project:** ERX-911 System byLAEV  
**Repository:** https://github.com/byLAEV/ERX-911-System-byLAEV  
**Default branch:** `main`  
**Report branch:** `reports/ERX-UTXO01-OTS01-STATUS-REPORT-001`  
**Classification:** Technical project status report — engineering evidence; not an institutional certification or production approval.

---

## 1. Executive summary

ERX-911 has progressed from a normative and architectural proposal to an executable Python laboratory for the UTXO-01 / OTS-01 lifecycle. The product implementation currently includes a SQLite-backed UTXO state engine, Ed25519 authorization components, a persistent JTI replay registry in a separate development line, event provenance controls, an OpenTimestamps command-line bridge, synthetic 911 call scenarios, and GitHub Actions validation.

The strongest current automated result is the adversarial validation workflow on commit:

`d0d56a4543122f6749113f37edf223a311d94b35`

The workflow completed successfully on Python 3.10, 3.11 and 3.12. Each job reports **71 tests passed** in the complete regression suite, and the dedicated adversarial steps also completed successfully.

This result is limited to the code and test environment represented by that commit. It does not prove that the implementation is impossible to break, that two independent institutional centers can safely share authority, that a real OpenTimestamps proof has been anchored in Bitcoin, or that ERX is approved for production emergency-service deployment.

The real OpenTimestamps workflow has been added in PR #55, but no successful real calendar submission, Bitcoin confirmation, or independent verification run is present in the repository's Actions history reviewed for this report.

**Overall assessment:** substantial executable prototype and passing adversarial/regression CI on the PR #54 head; important security, external-evidence, operational and institutional acceptance gates remain open.

## 2. Repository state at report cut-off

Repository: https://github.com/byLAEV/ERX-911-System-byLAEV

- Default branch: `main`
- Main branch commit observed: `fd72fb70b6df6715c47bf841cd71a2152986f8d3`
- Main branch is not the same as the active security experiment heads described below.
- PR #47 is open against `main`; its implementation is not yet merged.
- PRs #51, #52, #54 and #55 are open draft development/review lines.
- The security branches must not be described as already integrated into the default branch.

### 2.1 Principal pull requests

| PR | Scope | State at cut-off |
|---|---|---|
| [#47](https://github.com/byLAEV/ERX-911-System-byLAEV/pull/47) | Product module: UTXO-01, OTS-01, Ed25519, reproducible release | Open, non-draft |
| [#51](https://github.com/byLAEV/ERX-911-System-byLAEV/pull/51) | Signed event provenance and exact OTS-manifest verification hardening | Open, draft |
| [#52](https://github.com/byLAEV/ERX-911-System-byLAEV/pull/52) | Persistent JTI replay registry and rollback detection | Open, draft; its own CI run reviewed here failed |
| [#54](https://github.com/byLAEV/ERX-911-System-byLAEV/pull/54) | UTXO-01 / OTS-01 adversarial validation gate | Open, draft; latest reviewed CI passed |
| [#55](https://github.com/byLAEV/ERX-911-System-byLAEV/pull/55) | Real OpenTimestamps dependency and Bitcoin verification harness | Open, draft; real workflow not yet executed |

PR #55 is based on the PR #54 security branch. PR #54 is based on the JTI registry development branch. These are review branches, not proof of merge into `main`.

## 3. Implemented product and protocol components

The product implementation submitted through PR #47 introduces or modifies the following:

### 3.1 UTXO state engine

- `erx_utxo/core.py`: lifecycle and state transitions for ERX call UTXOs.
- SQLite-backed persistence for the laboratory.
- Single-use consumption checks and rejection of repeated spends.
- Idempotent handling for supported repeated requests.
- Call and phase association checks to reject cross-call or wrong-phase outpoint substitution.
- Transfer acceptance depends on destination authorization.
- Closure transitions and immutability checks after closure.
- Tests for two independent database connections and concurrent attempts.

### 3.2 Institutional authorization

- `erx_utxo/auth.py`: Ed25519 authorization verifier and integration.
- Tests cover signatures, authorization scope, actor/event mismatch and fail-closed behavior where cryptographic authority is required.
- The later JTI registry branch adds a persistent replay registry and tests for duplicate JTI, separate connections, separate OS processes, close/reopen and rollback detection.

Important distinction: the JTI registry exists in a separate PR (#52) and is part of the PR #54 base chain, but PR #52's own CI head failed. Passing tests on PR #54 do not erase that independent failing PR status. Commercial configuration must not be accepted until mandatory persistent replay protection is enforced and independently reviewed.

### 3.3 OTS integration bridge

- `erx_utxo/ots_cli.py`: command-line bridge to the OpenTimestamps client.
- Explicit manifest binding for verification.
- Tests reject missing manifests and cover exact-manifest binding.
- OTS work is asynchronous and must not block the official telephone emergency call path.

OTS proves a timestamp commitment to bytes. It does not, by itself, prove the truth of the call report, authenticate the operator, establish jurisdiction, or certify the caller's location. Those claims require independent institutional authentication and evidence controls.

### 3.4 Synthetic 911 lifecycle

The laboratory scenario models the call lifecycle and the required three UTXO / three OTS evidence phases. It distinguishes synthetic location observations from institutionally verified location assertions. The simulation is not a live connection to a PSAP, telecom carrier, emergency dispatch network or real caller.

## 4. Test execution results

### 4.1 PR #47 — executable laboratory and WP-0.8 conformance

Reviewed commit: `e8718e75f0ecea1ab1c54abf6ed3a63e626cabdd`

Successful GitHub Actions runs included:

- [Executable Laboratory 001](https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46325064687)
- [WP-0.8 ERX UTXO conformance tests](https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46325064708)

The executable laboratory job completed:
1. Package/runtime dependency installation.
2. End-to-end synthetic scenario.
3. Installed product command check.
4. Complete test suite.

The WP-0.8 job completed package/crypto dependency installation and UTXO conformance tests.

These results establish successful CI for that PR #47 commit. They are not a validation of the later security-branch changes.

### 4.2 PR #52 — JTI persistent registry: failed CI and discovered regression

Reviewed run: [ERX JTI Replay Registry](https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46328261645)

The workflow failed on Python 3.10, 3.11 and 3.12 during the complete test suite. The logs show **67 tests run, with 2 errors** in the synthetic simulation tests:

- `test_complete_call_has_three_utxos_and_three_ots`
- `test_ots_pending_does_not_block_call_progress`

Both failures originated in `simulation/run_lab.py`: the fixture attempted to record a synthetic location as `LOCATION_CONFIRMED` without a trusted actor. The engine correctly rejected this with `TransitionError: trusted event requires actor_id`.

This was a meaningful finding: the test fixture was attempting to elevate an unverified device observation into a trusted institutional assertion. The correct semantic treatment is an observation, not a confirmed institutional fact.

The JTI registry test log also shows passing individual tests for:
- registry persistence after close/reopen;
- same JTI with different claims rejected as replay;
- second use of the same signed authorization rejected;
- two independent connections sharing one spend domain;
- two OS processes unable to consume the same JTI.

However, the overall workflow remained failed because of the two simulation errors. Therefore PR #52 is not recorded as a clean CI pass.

### 4.3 PR #54 — adversarial validation after simulation correction

Reviewed commit: `d0d56a4543122f6749113f37edf223a311d94b35`

Successful workflow: [ERX UTXO-01 OTS-01 adversarial gate](https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46329859189)

All three matrix jobs completed successfully:

| Runtime | Complete regression suite | Workflow |
|---|---:|---|
| Python 3.10 | 71 passed | SUCCESS |
| Python 3.11 | 71 passed | SUCCESS |
| Python 3.12 | 71 passed | SUCCESS |

The job steps reported success for:
- UTXO-01 single-use and concurrency;
- Ed25519 adversarial authorization;
- persistent JTI replay and rollback;
- event provenance and exact-manifest OTS bridge;
- complete regression suite.

The earlier failed run on commit `c6fb65942ce6b1418407e040ebd81fa0604db882` is preserved in Actions history. It failed the complete regression suite. The corrected commit `d0d56a4...` passed all three matrix jobs. This chronology must remain visible in the audit trail rather than deleting or ignoring the failed run.

### 4.4 Test scope represented by the current CI

The tests exercise software-level invariants including:

- repeated UTXO consumption rejection;
- concurrent transfer and agent-assignment attempts;
- two database connections competing for a spend;
- persistent spent state after database reopen;
- rejection of cross-call outpoint substitution;
- rejection of wrong-phase references;
- idempotent receive/transfer behavior;
- destination acceptance authorization;
- operator authorization and required protocol steps;
- prevention of payload overrides to authority fields;
- three-UTXO / three-OTS lifecycle semantics;
- OTS outage not blocking call progress;
- JTI replay and persistence scenarios;
- signed event provenance and rejection of unsigned/incorrectly scoped assertions;
- exact manifest path binding and rejection of missing manifest.

The suite demonstrates tested behavior under the stated local test model. It does not prove correctness under every operating system, database configuration, storage failure, hostile kernel, compromised administrator, telecom topology or Byzantine multi-center deployment.

## 5. Real OpenTimestamps and Bitcoin verification status

PR #55 adds:

- `.github/workflows/erx-real-ots-integration.yml`;
- `docs/security/ERX-UTXO01-OTS01-REAL-ENVIRONMENT-TEST-PLAN-001.md`;
- `tests/test_ots_real_cli_binding.py`.

The intended workflow installs the optional project extra `.[ots]`, checks the `opentimestamps-client` package, creates a synthetic original JSON, submits it using the real `ots stamp` client, preserves the JSON and its corresponding `.ots` file, and later verifies the pair.

The verify stage is intended to:
1. Retrieve the original JSON and corresponding OTS proof from the same artifact.
2. Run `ots verify -f ERX-UTXO-01.json ERX-UTXO-01.json.ots`.
3. Require a Bitcoin block attestation rather than accepting calendar-pending status.
4. Generate a later verification report with hashes of the original JSON, OTS proof and verifier output.
5. Run a negative control by modifying the JSON and requiring the original proof to reject it.

**Execution status at cut-off:**
- Workflow definition added to PR #55: YES.
- Actual dependency installation through this new workflow: NOT YET EVIDENCED.
- Real public calendar submission: NOT YET EVIDENCED.
- Real .ots artifact produced by this workflow: NOT YET EVIDENCED.
- Bitcoin block confirmation: NOT YET EVIDENCED.
- Independent clean-runner verification of the retrieved JSON + OTS pair: NOT YET EVIDENCED.
- Generated verification report tied to a real Bitcoin-backed proof: NOT YET EVIDENCED.

Consequently, no claim is made that the ERX manifest has already been timestamped in Bitcoin. A workflow file is not a completed network test. A pending OTS calendar receipt is not equivalent to a Bitcoin-confirmed attestation.

### 5.1 Required JSON–OTS–verification report relationship

The proposed evidence package separates:

1. `ERX-UTXO-01.json`: original report whose exact bytes were committed to OTS.
2. `ERX-UTXO-01.json.ots`: OTS proof generated for that exact JSON.
3. `ERX-UTXO-01-verification.json`: later report created only after successful verification of the original JSON and its matching OTS proof.

The verification report must include the original JSON SHA-256, OTS proof SHA-256, verification output digest, call ID, phase, verification time, source run identifier and Bitcoin block height when the verifier reports a valid Bitcoin attestation.

The verification report is not automatically part of the original timestamp commitment. If the verification report itself needs a timestamp, it must receive a separate OTS stamp/proof cycle.

## 6. Security and adversarial assessment

### 6.1 Positive evidence

The PR #54 CI result is positive evidence for the tested cases:
- the local UTXO engine rejects tested repeated spends;
- tested concurrent spend attempts produce one accepted winner;
- the persistent JTI test cases reject replay across separate connections and OS processes;
- tested signed-event provenance rules reject unsigned or incorrectly scoped trusted claims;
- exact-manifest OTS bridge tests pass;
- the synthetic call lifecycle preserves the three-phase model;
- OTS pending/outage state does not block call progress in the tested simulation.

### 6.2 Open or not yet demonstrated

1. **Mandatory JTI at production construction:** the commercial verifier must not be usable without a durable replay registry. The current separate PR #52 must be reconciled with its own failed CI status and the merged candidate must be tested from a single final commit.
2. **Real OTS proof lifecycle:** stamp, wait/upgrade, retrieve and independently verify an actual proof against the exact original JSON.
3. **Bitcoin verification source:** independently corroborate the reported Bitcoin block attestation; optionally repeat against an independently operated Bitcoin Core node.
4. **Rollback and disaster recovery:** test restored snapshots, stale backups, registry loss, key rotation and external rollback witnesses in a controlled environment.
5. **Multi-center operation:** PostgreSQL shared authority, unique constraints, serializable transactions, two independent processes/environments, partitions, split-brain attempts and recovery are not yet demonstrated by the current SQLite laboratory.
6. **Telecom realism:** no live carrier, PSAP, SIP/IMS trunk, emergency call routing or production dispatch integration has been evidenced.
7. **Institutional credentials and governance:** real operator enrollment, issuer trust, revocation, key custody, jurisdiction scope and audit ownership require institutional design and external validation.
8. **Independent security review:** no independent third-party penetration test or formal verification report is evidenced.
9. **Production deployment and availability:** operational monitoring, disaster recovery objectives, key management, security operations and service-level tests remain open.

## 7. Safety and emergency-service continuity

The non-interference rule remains mandatory:

**If ERX, its database, its cryptographic service, its OTS client, or its timestamp calendars fail, the official emergency telephone service must continue operating.**

OTS is asynchronous evidence infrastructure. It must not become a prerequisite for answering, routing or continuing the official emergency call. A timestamp outage can leave evidence pending; it must not disable emergency response.

All tests described as synthetic must use synthetic identities, call IDs, locations and event content. No real caller data should be sent to public timestamp calendars.

## 8. Proposal and architecture status

The proposal's current executable scope is a single-node/local-database laboratory demonstrating UTXO-like single-use state transitions and associated OTS evidence handling. It is a prototype of the model outside Bitcoin, not a distributed consensus protocol.

PostgreSQL as shared transactional authority is a proposed next stage, not a completed implementation. The design must explicitly state:
- authority availability and failure behavior;
- unique constraints for JTI and UTXO outpoints;
- transaction isolation and retry policy;
- behavior during network partitions;
- which center wins a consumption and how that fact is evidenced;
- backup restore and reconciliation rules;
- safe degraded mode that never blocks the official emergency call service.

PostgreSQL is not a magic consensus mechanism. If the shared authority cannot be reached, ERX must fail closed for authorization consumption while the independent emergency telephone service continues.

## 9. Readiness determination

| Area | Assessment |
|---|---|
| Normative/product proposal | Documented and under review |
| Executable UTXO laboratory | Implemented in PR #47 candidate |
| UTXO regression tests | Passing on reviewed PR #54 head |
| Adversarial CI matrix Python 3.10–3.12 | Passing on reviewed PR #54 head |
| JTI persistent registry | Implemented in separate PR #52; its own CI failure remains to reconcile |
| Event provenance hardening | Tests passing on PR #54 head |
| Exact OTS manifest bridge | Software tests passing; real Bitcoin proof not evidenced |
| Real OTS public-calendar run | Not yet evidenced |
| Bitcoin-backed independent verification | Not yet evidenced |
| PostgreSQL multi-center | Not implemented / not tested |
| Real telecom/PSAP deployment | Not tested |
| Independent audit / production approval | Not evidenced |

**Decision:** continue controlled development and adversarial validation. Do not label ERX production-ready, institutionally certified, unbreakable, or commercially accepted for emergency dispatch at this stage.

## 10. Required next actions

1. Reconcile PR #52 JTI implementation and CI failure with the corrected PR #54 branch; make persistent replay protection mandatory in the production configuration.
2. Run the PR #55 workflow in `stamp` mode against actual public calendars using synthetic data.
3. Preserve the exact JSON and its OTS proof together; do not regenerate or reserialize the JSON before verification.
4. Wait for the OTS proof to upgrade to a Bitcoin-backed attestation; execute the separate `verify` workflow.
5. Verify from a clean independent runner that the downloaded original JSON matches the downloaded OTS proof; require modified JSON and mismatched proof negative tests to fail.
6. Publish the resulting verification report, artifact hashes, workflow run IDs, logs and Bitcoin block reference as the test evidence package.
7. Only after these gates close, proceed to PostgreSQL two-center partition/concurrency testing.
8. Obtain an independent security review and institutional/telecom test authorization before any live emergency-service integration.

## 11. Evidence links

- Repository: https://github.com/byLAEV/ERX-911-System-byLAEV
- PR #47 — product module: https://github.com/byLAEV/ERX-911-System-byLAEV/pull/47
- PR #51 — security hardening: https://github.com/byLAEV/ERX-911-System-byLAEV/pull/51
- PR #52 — JTI replay registry: https://github.com/byLAEV/ERX-911-System-byLAEV/pull/52
- PR #54 — adversarial validation: https://github.com/byLAEV/ERX-911-System-byLAEV/pull/54
- PR #55 — real OTS integration: https://github.com/byLAEV/ERX-911-System-byLAEV/pull/55
- PR #47 executable laboratory run: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46325064687
- PR #47 WP-0.8 conformance run: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46325064708
- PR #52 JTI failed run: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46328261645
- PR #54 adversarial passing run: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46329859189
- PR #54 earlier failed run: https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46329811835
- Official OpenTimestamps client: https://github.com/opentimestamps/opentimestamps-client

---

**Prepared for:** ERX-911 System byLAEV project record  
**Technical scope:** UTXO-01 / OTS-01 / Ed25519 / JTI / synthetic adversarial CI  
**Report status:** Evidence-based snapshot; update required after real OTS/Bitcoin workflow execution and JTI gate closure.

**Important:** This report records observed repository metadata, CI outcomes and implementation scope at the stated cut-off. It is not a certification, legal opinion, institutional acceptance, guarantee of security, or claim that a real emergency service has been deployed.
