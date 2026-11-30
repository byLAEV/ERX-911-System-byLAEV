# ERX-UTXO01-OTS01 Real Dependency and Network Test Plan

Status: WORKFLOW IMPLEMENTED; REAL CALENDAR/CONFIRMATION RUN STILL REQUIRED. No Bitcoin anchor is claimed until the verify workflow succeeds.

## Real package dependencies

Install the project's declared optional dependency:
```bash
python -m pip install -e '.[ots]'
python -m pip show opentimestamps-client
ots --help
```
Official client: https://github.com/opentimestamps/opentimestamps-client
Package: https://pypi.org/project/opentimestamps-client/

## Required three-file relationship

The test deliberately separates the original report from the later verification report.

1. `ERX-UTXO-01.json`: original synthetic UTXO-01 report. Its exact bytes are timestamped; do not reserialize or edit it after stamping.
2. `ERX-UTXO-01.json.ots`: the proof generated for that exact JSON file.
3. `ERX-UTXO-01-verification.json`: a new report generated only after reloading the original JSON and its matching .ots proof and successfully verifying them. It records the original JSON SHA-256, proof SHA-256, OTS output SHA-256, call ID, phase, source workflow run ID and Bitcoin block height.

The verification report is generated after verification and is not part of the original timestamped JSON. If the later report itself must be timestamped, it needs its own separate OTS stamp/proof cycle.

## Real integration workflow

Run GitHub Actions workflow `ERX real OpenTimestamps integration` manually:

### A. stamp
- Installs the actual optional dependency and OpenTimestamps client.
- Creates synthetic `ERX-UTXO-01.json`.
- Calls the real `ots stamp ERX-UTXO-01.json` against public calendars.
- Uploads the original JSON and its corresponding `.ots` file together as `erx-utxo01-ots-pair-RUN_ID`.

### B. verify
- Supply the source run ID and exact artifact name from A.
- Downloads the original JSON and OTS proof together from that run.
- Calls `ots verify -f ERX-UTXO-01.json ERX-UTXO-01.json.ots`.
- Requires a Bitcoin block attestation; calendar-pending evidence does not pass.
- Generates `ERX-UTXO-01-verification.json` from the verified pair.
- Runs a negative control: appends one byte to a copy of the JSON and requires verification against the original OTS proof to fail.
- Uploads the unchanged original JSON, matching proof, verification report and test output together.

This is the key correspondence test: the report must refer to the exact JSON hash and exact OTS proof used by the successful verifier. The test must fail if the wrong JSON, wrong proof, altered JSON or unrelated OTS file is substituted.

## JTI release gate

The current `Ed25519AuthorizationVerifier` still permits construction without a replay registry. This is a release-blocking issue for commercial configuration. Before commercial acceptance, production construction must require a durable replay registry and fail closed if missing/unavailable. Test-only bypass must be explicit and impossible to activate from normal deployment configuration. Add regression tests for absent registry, unavailable database, duplicate JTI, concurrent processes and rollback.

## OTS/ERX semantic release gate

OTS timestamps exact manifest bytes. It does not authenticate the operator or prove the truth of recorded events. Operator/institution authentication must use trusted institutional credentials and scoped signatures. Do not include raw caller PII, audio or precise sensitive location in a public timestamp commitment; use the approved minimized report or its digest.

## Required environment matrix

- Clean Linux runner: actual package install, dependency report and real calendar submission.
- Network: DNS/TLS, configured calendars, timeout, unavailable calendar, partial response, retry and rate limits.
- Proof lifecycle: pending proof, calendar upgrade, Bitcoin-backed verification, invalid proof, wrong proof, modified JSON, truncated proof.
- Independent verification: separate clean runner/container, re-download the original JSON and proof artifact, install OTS independently and verify.
- Bitcoin source: OTS-supported chain header acquisition; optionally repeat against a locally operated Bitcoin Core node.
- JTI: mandatory persistent registry, process concurrency, database outage fail-closed, rollback witness and backup restore.
- Safety: synthetic records only; OTS outages must never block official telephone emergency handling.

## Current status

- Workflow updated to perform JSON + OTS pair verification and generate a linked verification report: IMPLEMENTED IN BRANCH.
- Actual package install and calendar submission: NOT RUN until workflow_dispatch.
- Bitcoin confirmation and independent verification: NOT RUN.
- JTI mandatory production enforcement: OPEN.
- No production readiness or invulnerability claim is authorized until all release gates close.
