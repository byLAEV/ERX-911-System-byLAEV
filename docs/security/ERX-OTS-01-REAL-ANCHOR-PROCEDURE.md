# ERX OTS-01 — Real Bitcoin anchor procedure

**Status:** procedure prepared; no real Bitcoin-anchored ERX proof is included in this repository revision.

## 1. Export the exact manifest

Read the finalized OTS-01 row from the ERX database using the application's approved export process. Export the exact UTF-8 bytes of manifest_json to a file such as call-<id>-phase-01.json. Do not parse and reserialize the JSON after export. Record the database commitment manifest_hash and independently calculate:

```bash
sha256sum call-<id>-phase-01.json
```

The SHA-256 must equal the manifest hash stored in ERX before submitting.

## 2. Submit to OpenTimestamps

Install the optional package extra and stamp the manifest:

```bash
python -m pip install '.[ots]'
erx-ots stamp call-<id>-phase-01.json
```

Preserve the generated .ots file and the full terminal output. Submission is asynchronous; a pending calendar response is not proof of Bitcoin inclusion.

## 3. Upgrade and verify independently

After the proof has had time to upgrade through public calendars, verify the proof:

```bash
erx-ots verify call-<id>-phase-01.json.ots
otes info call-<id>-phase-01.json.ots
sha256sum call-<id>-phase-01.json call-<id>-phase-01.json.ots
```

A reviewer should receive the original JSON, the .ots proof, both SHA-256 values, the verification output, the OpenTimestamps client version, and the ERX software version. The reviewer should install the public OpenTimestamps client independently and run ots verify against the proof.

## 4. Acceptance rule

Accept the OTS-01 anchor evidence only when:
- the original manifest SHA-256 equals the ERX outbox manifest_hash;
- the proof file is preserved without modification;
- independent ots verify succeeds;
- verification reports a Bitcoin-backed timestamp, not merely pending calendar attestations;
- the manifest's call ID, phase, transfer state and event hashes match the ERX audit record.

OTS establishes that the committed bytes existed no later than the verified timestamp under the OpenTimestamps proof model. It does not prove the truth of the call data, institutional authority, operator identity, caller location or emergency response quality.

## Current evidence gap

The CI workflow uses synthetic data and does not submit real ERX manifests to public calendars. No real .ots file or Bitcoin block inclusion is claimed until a real run is performed and its artifacts are attached to the release evidence package.
