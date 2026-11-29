# ERX UTXO-01 + OTS-01 — Release acceptance checklist

**Release candidate:** 0.1.0  
**Branch:** `lab/erx-911-executable-simulation-001`  
**Status:** REFERENCE PACKAGE — NOT PRODUCTION RELEASE

## Code and package
- [x] Python package metadata exists (`pyproject.toml`).
- [x] Core API exposes UTXO-01 incoming authorization and final transfer handling.
- [x] OTS-01 manifest is created only after final accepted/failed transfer outcome.
- [x] Accepted and terminal failed outcomes are distinguishable in committed manifests.
- [x] Optional OpenTimestamps CLI bridge exposes stamp and verify commands.
- [ ] Package installation and CLI smoke test pass on current release-candidate commit.
- [ ] Wheel and source distribution are built and their hashes recorded.

## Behavioral evidence
- [x] Single-use UTXO consumption and replay rejection are covered by regression tests.
- [x] Competing SQLite connections cannot both consume the same outpoint.
- [x] Restart preserves consumed state.
- [x] OTS-01 is absent before transfer finalization and created after it.
- [x] Payload cannot overwrite authority/outcome fields in UTXO-01 records.
- [ ] Independent reviewer reproduces the test suite from a clean clone.
- [ ] Stress test with multiple independent processes and documented run count.

## OpenTimestamps evidence
- [x] Manifest commitment is stored in the OTS outbox with the phase transition.
- [x] CLI delegates stamping and verification to the installed `ots` client.
- [ ] A real `.ots` proof is created against a public Bitcoin calendar.
- [ ] Proof upgrade/inclusion is independently verified and archived with the manifest hash.
- [ ] CI test uses a deterministic fixture or mock; public timestamp network remains a separate integration test.

## Production blockers
- [ ] Replace authorization booleans with institution-approved signed credential verification.
- [ ] Define trust roots, key rotation, revocation and operator identity verification.
- [ ] Define official endpoint and destination acceptance adapter with signed receipts.
- [ ] Define durable database backup, restore, crash consistency and operational monitoring.
- [ ] Complete privacy, retention, security and institutional review.
- [ ] Perform multi-institution authority and split-brain analysis before claiming distributed double-spend prevention.

## Release rule

Do not call this a production 911 product or claim a real OTS Bitcoin anchor until the unchecked items relevant to that claim have been completed. The current deliverable is an installable, single-authority reference module with synthetic CI evidence.
