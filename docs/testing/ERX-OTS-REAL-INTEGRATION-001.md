# ERX-UTXO-01 / OTS-01 — Real OpenTimestamps integration procedure

**Status:** workflow prepared; execution requires an authorized Bitcoin Core RPC endpoint.  
**Workflow:** `.github/workflows/erx-real-ots-integration.yml`

## Purpose

This controlled test timestamps a synthetic UTXO-01 manifest using the real OpenTimestamps client and public calendars, preserves the exact original JSON and initial `.ots` proof, then upgrades and verifies that proof against a Bitcoin block header through a configured Bitcoin Core RPC endpoint. A negative control changes one byte of the JSON and must fail against the original proof.

No personal data, caller data, real 911 event, carrier information, secret key or production identifier is included. This is an evidence-pipeline test only; it does not test SIP/PSTN routing or institutional endpoint identity.

## Prerequisite

Configure the repository Actions secret:
- Name: `ERX_BITCOIN_RPC_URL`
- Value: a Bitcoin Core RPC URL accepted by python-bitcoinlib, normally `http(s)://user:password@host:port/`.
- Use a dedicated read-only RPC account where supported.
- Never place credentials in workflow inputs, repository files, artifacts, logs or commit messages.

The verify job uses this node to retrieve the block header at the attested height and validate the OpenTimestamps Bitcoin block-header attestation. Without the secret, verify mode fails closed. A calendar response alone is not recorded as Bitcoin-verified.

## Execution

1. Open GitHub Actions → **ERX real OpenTimestamps integration** → Run workflow.
2. Select `stamp`. The job installs the project's `.[ots]` extra, writes a synthetic canonical JSON manifest, submits it using the real `ots stamp` client, and uploads artifact `erx-utxo01-ots-pair-RUN_ID`.
3. Record the stamp run ID and exact artifact name.
4. Run the workflow again, select `verify`, and provide that run ID and artifact name. The workflow preserves the initial proof as `.ots.initial`, runs `ots -w upgrade` with a bounded GitHub job timeout, and verifies the upgraded proof using Bitcoin Core RPC.
5. The job must print `Success! Bitcoin block HEIGHT attests existence as of DATE`, generate `ERX-UTXO-01-verification.json`, and pass the negative control with `File does not match original`.
6. Download and retain both artifacts. The verification artifact contains SHA-256 digests for the exact JSON, initial proof, upgraded proof and verification output.

## Pass criteria

All are required:
- real `ots stamp` created a non-empty detached proof;
- exact original JSON and initial proof are preserved;
- `ots -w upgrade` obtained a Bitcoin block-header attestation before timeout;
- `ots verify -f JSON OTS` validated the proof using the configured Bitcoin Core node;
- verification output names a Bitcoin block height;
- altered JSON is rejected against the original proof;
- Actions artifact contains the original pair and verification report.

## Failure semantics

- Public calendar unavailable / no quorum: stamp fails; no successful evidence claim.
- Calendar has only a pending attestation: proof remains pending; it is not a Bitcoin verification.
- No Bitcoin Core RPC secret or unreachable node: verify fails; no successful evidence claim.
- Upgrade does not obtain a Bitcoin attestation before timeout: verify fails; retain the pending proof as pending evidence only.
- Modified JSON unexpectedly passes: security test fails.
- OTS failure must not affect UTXO-01 authorization, transfer outcome or emergency-call handling. This workflow is isolated from the 911 call path.

## CLI contract

The workflow uses the actual OpenTimestamps client CLI:
- `ots stamp FILE`
- `ots --bitcoin-node RPC_URL -w upgrade FILE.ots`
- `ots --bitcoin-node RPC_URL verify -f FILE FILE.ots`

The `-f` option on `verify` identifies the original file; the positional argument is the detached timestamp file. Bitcoin block-header validation requires a Bitcoin RPC connection in the client.

## Scope limitation

A successful run proves that the specific synthetic manifest bytes were timestamped and that the detached proof verifies against a Bitcoin block header using the configured node. It does not prove that the manifest's claims are true, that a 911 operator is authentic, that a telephone route was correct, or that a real emergency service is protected against telecom attacks.
