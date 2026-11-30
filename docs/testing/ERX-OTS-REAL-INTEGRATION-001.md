# ERX-UTXO-01 / OTS-01 — Real OpenTimestamps integration procedure

**Status:** workflow prepared; execution requires an authorized Bitcoin Core RPC endpoint.  
**Workflow:** `.github/workflows/erx-real-ots-integration.yml`

## Purpose

This controlled test timestamps synthetic UTXO-01 manifests in two independent ways: (1) ERX direct integration through the official `python-opentimestamps` calendar API and (2) the official `ots stamp` CLI. It preserves both exact JSON/proof pairs, then upgrades and verifies both proofs against Bitcoin block headers through a configured Bitcoin Core RPC endpoint. A negative control changes one byte of the direct-API JSON and must fail against its original proof.

No personal data, caller data, real 911 event, carrier information, secret key or production identifier is included. This is an evidence-pipeline test only; it does not test SIP/PSTN routing or institutional endpoint identity.

## Prerequisite

For this test, the workflow has the following RPC selection order:
1. Actions secret `ERX_BITCOIN_RPC_URL`;
2. repository variable `ERX_BITCOIN_RPC_URL`;
3. supplied public test endpoint `https://bitcoin-rpc.publicnode.com`.

The PublicNode endpoint is a public mainnet RPC gateway and may impose availability or rate limits. Its compatibility with the exact python-bitcoinlib/OpenTimestamps RPC calls remains to be established by the verify workflow; do not treat its presence as a successful verification. For controlled repeatability, prefer a Bitcoin Core node or a dedicated RPC service under the operator's control. If credentials are used, keep them in the Actions secret only; never place credentials in workflow inputs, repository files, artifacts, logs or commit messages. The installed python-bitcoinlib RPC transport supports HTTPS URLs.

The verify job uses this node to retrieve the block header at the attested height and validate the OpenTimestamps Bitcoin block-header attestation. If the configured endpoint is absent or unreachable, verify mode fails closed. A calendar response alone is not recorded as Bitcoin-verified.

## Execution

1. Open GitHub Actions → **ERX real OpenTimestamps integration** → Run workflow.
2. Select `stamp`. The job installs the project's `.[ots]` extra, runs deterministic direct-API unit tests, writes two synthetic canonical JSON manifests, submits one through `erx-ots stamp-api` (official library + calendar HTTP API) and the other through `ots stamp` (official CLI), then uploads artifact `erx-utxo01-ots-pair-RUN_ID`.
3. Record the stamp run ID and exact artifact name.
4. Run the workflow again, select `verify`, and provide that run ID and artifact name. The workflow first exercises the direct GET API with `erx-ots upgrade-api`, preserving the original proof and writing any upgraded proof to a separate path. It then uses `ots -w upgrade` as an independent compatibility path and verifies both proofs using Bitcoin Core RPC.
5. The job must print `Success! Bitcoin block HEIGHT attests existence as of DATE`, generate `ERX-UTXO-01-verification.json`, and pass the negative control with `File does not match original`.
6. Download and retain both artifacts. The verification artifact contains SHA-256 digests for the exact JSON, initial proof, upgraded proof and verification output.

## Pass criteria

All are required:
- direct API POST submission returned at least the configured number of valid calendar timestamps and created a non-empty detached proof;
- direct API GET upgrade attempted retrieval for pending attestations using the official calendar allowlist, without mutating the source proof;
- real `ots stamp` created a second non-empty detached proof;
- exact original JSON and initial proof are preserved;
- `ots -w upgrade` obtained a Bitcoin block-header attestation before timeout;
- `ots verify -f JSON OTS` validated the proof using the configured Bitcoin Core node;
- verification output names a Bitcoin block height;
- altered direct-API JSON is rejected against its original proof;
- Actions artifact contains the original pair and verification report.

## Failure semantics

- Public calendar unavailable / no quorum: stamp fails; no successful evidence claim.
- Calendar has only a pending attestation: proof remains pending; it is not a Bitcoin verification.
- No Bitcoin Core RPC secret or unreachable node: verify fails; no successful evidence claim.
- Upgrade does not obtain a Bitcoin attestation before timeout: verify fails; retain the pending proof as pending evidence only.
- Modified JSON unexpectedly passes: security test fails.
- OTS failure must not affect UTXO-01 authorization, transfer outcome or emergency-call handling. This workflow is isolated from the 911 call path.

## CLI contract

The workflow exercises both supported paths:
- Direct ERX API submission: `erx-ots stamp-api FILE --min-success 1 --timeout 20`
- Direct ERX API upgrade: `erx-ots upgrade-api FILE.ots --rounds 2 --timeout 10`
- Official CLI interoperability: `ots stamp FILE`
- Upgrade: `ots --bitcoin-node RPC_URL -w upgrade FILE.ots`
- Verification: `ots --bitcoin-node RPC_URL verify -f FILE FILE.ots`

The direct API adapter uses `RemoteCalendar.submit()` and `RemoteCalendar.get_timestamp()` from the official Python library. Submission sends only the nonce-protected commitment (not the source JSON bytes), validates returned timestamp objects, merges valid calendar responses, and serializes the detached proof using the library format. Upgrade fetches only pending-attestation URIs accepted by the official calendar whitelist (or an explicit exact allowlist for controlled deployments); it never contacts arbitrary proof-supplied URLs and never mutates the source proof. The default calendar list follows the official client defaults. Calendar fanout is capped at 16, HTTPS is required, responses are bounded by timeout, manifests are size-bounded, and proof files are never overwritten. Both API operations are worker-side tasks and must be invoked only after the UTXO-01 authorization transaction commits.

The `-f` option on `verify` identifies the original file; the positional argument is the detached timestamp file. Bitcoin block-header validation requires a Bitcoin RPC connection in the client.

## Scope limitation

A successful run proves that the specific synthetic manifest bytes were timestamped and that the detached proof verifies against a Bitcoin block header using the configured node. It does not prove that the manifest's claims are true, that a 911 operator is authentic, that a telephone route was correct, or that a real emergency service is protected against telecom attacks.
