# ERX-UTXO01-OTS01 Real Dependency and Network Test Plan

Status: REAL-INTEGRATION HARNESS ADDED; NOT YET EXECUTED. No Bitcoin anchor is claimed by this document.

## Real package dependencies

The project already declares the optional extra:
```bash
python -m pip install -e '.[ots]'
python -m pip show opentimestamps-client
ots --help
```
The official OpenTimestamps client creates `.ots` files by submitting commitments to remote calendars. A fresh proof commonly remains pending until calendar attestations can be upgraded using Bitcoin blockchain data. A successful stamp command is not proof of Bitcoin confirmation.

Official client documentation: https://github.com/opentimestamps/opentimestamps-client
Package: https://pypi.org/project/opentimestamps-client/

## Real integration workflow

Run GitHub Actions workflow `ERX real OpenTimestamps integration` manually in `stamp` mode. It:
1. Installs the actual optional package and client from package metadata.
2. Creates a synthetic, non-sensitive ERX-shaped UTXO-01 manifest.
3. Calls the real `ots stamp` against public calendars.
4. Preserves the exact manifest, .ots proof, OTS info and SHA-256 sums as an artifact.

After the proof has had time to upgrade, rerun in `verify` mode with the artifact names. The workflow calls:
```bash
ots verify -f manifest.json manifest.json.ots
```
and requires output containing `Success! Bitcoin block N`. Pending calendar responses do not pass this gate.

The exact manifest file is retained unchanged. Never reserialize JSON between stamping and verification.

## JTI release gate

The current `Ed25519AuthorizationVerifier` still permits construction without a replay registry. That is a release-blocking issue for commercial configuration. Before commercial acceptance, production construction must require a durable replay registry and fail closed if missing/unavailable. Test-only bypass must be explicit and impossible to activate from normal deployment configuration. Add regression tests for absent registry, unavailable database, duplicate JTI, concurrent processes and rollback.

## OTS/ERX semantic release gate

OTS timestamps the exact OTS-01 manifest bytes. It does not authenticate the operator or prove that the call contents are truthful. Operator/institution authentication must be verified by trusted institutional credentials and scoped signatures before recording an authenticated institutional event. The manifest should contain no raw caller PII, audio or precise sensitive location; commit only the institutionally approved minimized event record or its digest.

## Required environment matrix

- Clean Linux runner: supported Python versions, package install, dependency report, real calendar submission.
- Network: DNS/TLS, each configured calendar, timeout, unavailable calendar, partial quorum, retry and rate-limit behavior.
- Proof lifecycle: pending proof, upgrade after calendar confirmation, Bitcoin-backed verification, invalid proof, proof for another manifest, changed manifest byte, truncated proof.
- Independent verification: separate clean runner/container with no submission cache; independently install OTS and verify manifest/proof pair.
- Bitcoin source: verify via OTS-supported chain header acquisition; optionally repeat using a locally operated Bitcoin Core node (pruned node is supported by OTS docs).
- JTI: mandatory persistent registry, process concurrency, DB outage fail-closed, rollback witness and backup restore.
- Safety: all tests synthetic; OTS outages must not block official telephone emergency handling.

## Current status classification

- Workflow definition: added in this branch.
- Real package install in CI: NOT RUN until workflow_dispatch.
- Real calendar submission: NOT RUN.
- Bitcoin confirmation: NOT RUN.
- Independent verification: NOT RUN.
- JTI mandatory production enforcement: OPEN, not fixed by this workflow.

No production readiness or invulnerability claim is permitted until the open gates are closed.
