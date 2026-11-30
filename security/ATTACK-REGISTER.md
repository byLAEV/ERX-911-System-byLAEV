# ERX Security Attack and Test Register

- **Policy:** [ERX-SECURITY-001](../docs/security/ERX-SECURITY-001-POLICY.md)
- **Version:** 1.0.0
- **Status:** ACTIVE REGISTER — no findings asserted by this baseline
- **Rule:** Append new cases; do not erase or overwrite historical entries.

## Register semantics

A row records a test case or finding. A failed attack is not a vulnerability. Use the lifecycle and evidence requirements in ERX-SECURITY-001.

| Case ID | Component | Security property | Classification | State | Vulnerable revision | Corrected revision | Regression test | Evidence |
|---|---|---|---|---|---|---|---|---|
| — | — | — | NO_CASE_RECORDED | — | — | — | — | No attack findings are asserted by this initial register. |

## Test campaign index

| Campaign ID | Scope | Environment | Status | Results |
|---|---|---|---|---|
| ERX-CAMPAIGN-UTXO-001 | Single-spend, concurrency, replay, idempotency, atomicity | Isolated Python/SQLite test environment | PLANNED | Not run under this register |
| ERX-CAMPAIGN-OTS-001 | Commitment integrity, manifest binding, proof verification | Synthetic manifests and isolated verifier fixtures | PLANNED | Not run under this register |
| ERX-CAMPAIGN-911-001 | Routing/operator workflow simulation | Mock endpoints and synthetic call records | PLANNED | Not run under this register |
| ERX-CAMPAIGN-HUMAN-001 | Human trust and misleading-evidence simulation | Scripted participants; no real callers/operators | PLANNED | Not run under this register |

## New entry procedure

1. Copy [ATTACK-CASE-TEMPLATE.md](ATTACK-CASE-TEMPLATE.md) to `security/cases/<CASE-ID>.md`.
2. Preserve original inputs, outputs and logs under `security/evidence/<CASE-ID>/`; include a SHA-256 manifest.
3. Add a row here in a new commit. Never replace the original case report; add a linked addendum for corrections.
4. Add or link a regression test under `tests/` for confirmed vulnerabilities.
5. Update the state only with evidence and the relevant commit SHA.
6. For sensitive issues, use private disclosure and publish only a safe redacted record.

## Initial baseline declaration

This initial register contains no reproduced vulnerabilities and no completed security campaign results. Existing unit-test coverage and previously recorded CI results are not retroactively relabeled as adversarial security findings.
