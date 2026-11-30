# OpenTimestamps evidence archive

This directory stores **synthetic, non-production** ERX UTXO-01 timestamping evidence.

## Evidence layout

```text
evidence/opentimestamps/
├── README.md
└── runs/
    ├── stamp/<github-run-id>/
    │   ├── ERX-UTXO-01.json
    │   ├── ERX-UTXO-01.json.ots
    │   ├── ERX-UTXO-01-direct-api.json
    │   ├── ERX-UTXO-01-direct-api.json.ots
    │   ├── OTS-INFO-*.txt
    │   └── ARTIFACT-SHA256SUMS.txt
    └── verify/<github-run-id>/
        ├── original JSON and OTS proofs
        ├── upgraded proof copies
        ├── Bitcoin verification report and command output
        └── tamper-test evidence
```

## Preservation rules

1. The JSON manifest and its initial detached `.ots` proof are an immutable pair. Never replace or edit either file after submission.
2. Any upgraded proof is stored as a separate file. It does not replace the initial proof.
3. Each archived run includes SHA-256 hashes. Recompute with `sha256sum -c ARTIFACT-SHA256SUMS.txt` where the checksum file uses relative paths.
4. Only synthetic fixtures may be committed here. Never archive caller data, phone numbers, real location, carrier credentials, production call records, secrets, or private keys.
5. Git history provides repository-level provenance; GitHub Actions artifacts provide the original run package and execution context. Neither alone proves a Bitcoin attestation. A Bitcoin claim requires a successful independent `ots verify` against a trusted Bitcoin node.
6. The workflow that publishes evidence is manual and targets only `security/erx-ots-real-integration-001`. It does not write to `main`.

## Publishing a run

After a successful `stamp` or `verify` workflow, run **Publish OTS evidence archive** in GitHub Actions. Supply the source run ID, exact artifact name, and evidence kind. The workflow downloads the exact artifact, computes hashes, and commits it under `runs/<kind>/<run-id>/`.

A failed or incomplete run must remain clearly labelled as failed/incomplete; do not publish it as successful verification.
