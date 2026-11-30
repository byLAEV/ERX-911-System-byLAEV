# ERX-SECURITY-001 — Security Evaluation and Historical Attack Evidence Policy

- **Project:** ERX-911-System-byLAEV
- **Identifier:** ERX-SECURITY-001
- **Version:** 1.0.0
- **Status:** PROPOSED — implementation baseline
- **Owner:** LAEV / byLAEV
- **Scope:** UTXO-01, UTXO-02, UTXO-03; OTS-01, OTS-02, OTS-03; ERX-911 integration and human-trust evaluation

## 1. Purpose

Establish a durable, reproducible and independently reviewable record of security tests, successful attacks, failed attacks, vulnerabilities, remediation and regression evidence. A security failure is a project finding, not an embarrassment to erase.

This policy is an audit and development control. It does not certify ERX, authorize live emergency-service use, or establish that any attack has already succeeded.

## 2. Mandatory principles

1. **Preserve first evidence.** Preserve the original reproduction package, inputs, outputs, logs, environment description and affected revision before remediation. Do not overwrite the original case.
2. **Append-only history.** Existing attack records are never silently rewritten or deleted. Corrections, reclassifications and superseding findings are new, linked records.
3. **Reproducibility.** Record exact commands, deterministic seeds where applicable, prerequisites, expected result and observed result. Redact secrets and personal data without destroying the ability to reproduce using safe fixtures.
4. **Evidence integrity.** Hash each evidence artifact with SHA-256 and record the algorithm, digest, byte length and relative path. A hash proves byte consistency against a known digest; it does not prove truth, authorship or trusted time.
5. **Separate outcomes.** Distinguish a reproduced exploit, a failed attack, an inconclusive test, a suspected issue and a verified remediation.
6. **Regression permanence.** Every confirmed vulnerability must have a regression test or a documented reason why automation is unsafe or infeasible. The regression must target the original failure condition.
7. **Independent challenge.** Publish sufficient safe reproduction material for independent developers to challenge the finding and the fix. Sensitive exploit details may require coordinated/private disclosure until mitigation is available.
8. **No false assurance.** A passing test only supports the exact property, code revision, environment and test conditions it exercised.
9. **Emergency-service isolation.** All adversarial tests use synthetic data and isolated non-production environments. Never attack, route, delay, reject or manipulate real emergency calls or public telecom infrastructure.
10. **Privacy by design.** Do not commit caller identity, real telephone numbers, precise live locations, audio, transcripts, credentials, private keys, tokens or institutional secrets. Use synthetic fixtures and redacted evidence.

## 3. Finding lifecycle

Use these states as separate evidence milestones; do not imply that every finding must pass through every state:

- `SUSPECTED`: plausible concern, not yet reproduced.
- `REPRODUCED`: the documented test demonstrated the failure against a named revision.
- `PATCHED_UNVERIFIED`: a proposed or merged correction exists, but the original exploit has not passed the required regression verification.
- `REGRESSION_VERIFIED`: the original reproduction no longer violates the stated invariant on the named corrected revision, and relevant regression checks pass.
- `INDEPENDENTLY_REVIEWED`: an identified independent reviewer has examined the evidence and recorded a review. This is not implied by project-owner testing.
- `DISPUTED`: a reviewer challenges the method, interpretation, evidence or conclusion; retain both positions.
- `WONT_FIX` / `DEFERRED`: disposition is documented with rationale, owner and residual risk.

A failed attack is recorded as a **test result**, not as a vulnerability finding. An inconclusive test must not be reported as a pass.

## 4. Required evidence package

Each attack case should include:

- Stable case ID and immutable original record.
- Target component, security property and threat model.
- Repository URL, branch/tag, full commit SHA and relevant file paths.
- Runtime, dependency and operating-system versions.
- Exact safe reproduction steps and synthetic fixtures.
- Expected invariant and observed behavior.
- Outcome classification and impact assessment.
- Raw logs/results, sanitized as necessary, plus SHA-256 manifest.
- Remediation commit and rationale, when available.
- Regression test path and exact command.
- Before/after results, including the vulnerable and corrected revisions.
- Limitations, residual risks and reviewer comments.

Do not label a case `REPRODUCED` without a reproducible artifact tied to an exact revision. Do not label it `REGRESSION_VERIFIED` without testing the original exploit against the corrected revision.

## 5. UTXO and OTS evaluation scope

### UTXO
Evaluate single consumption, atomic state transition, concurrency races, replay, idempotency-key misuse, authorization boundary failures, ordering, rollback/crash behavior, persistence and duplicate operation handling. State precisely whether a result is limited to the current SQLite single-authority prototype.

### OTS
Evaluate commitment construction, canonicalization, manifest substitution, digest mismatch, proof association, proof verification, stale or missing proof handling, asynchronous outbox behavior and the distinction between a timestamp proof and the truth/authenticity of the underlying event. A timestamp is not operator authentication.

### Telecom and human-trust simulations
Use synthetic endpoints, mock carriers/operators, controlled network emulation and scripted participants. Record what the simulation can and cannot represent. Do not conduct social engineering against real callers, operators or public emergency services.

## 6. Disclosure and publication

- Report suspected vulnerabilities privately to the repository maintainer when public details could expose users or institutions.
- Public reports must use synthetic data and avoid operationally actionable details that could endanger emergency infrastructure.
- Once safe to disclose, publish the sanitized reproduction, remediation reference and regression evidence.
- Preserve a private original evidence package where public disclosure is unsafe; publish its digest and a redacted summary when appropriate.
- Never publish secrets, personal data, credentials or live emergency-call content.

## 7. Acceptance criteria for this policy

This policy is operationally adopted only when the project authority approves it. Its implementation is evidenced when:
1. The attack register and case template exist.
2. Each case has immutable original evidence and explicit state.
3. Evidence manifests are generated and checked.
4. Confirmed vulnerabilities have permanent regression coverage or an approved exception.
5. CI validates the register format and evidence-manifest integrity.
6. At least one end-to-end demonstration shows a controlled reproduced failure, a correction and successful regression verification—or explicitly records that no vulnerability has yet been reproduced.
7. The limitations of the test environment are stated.

## 8. Current declaration

At publication of version 1.0.0, this document establishes the proposed control framework only. It does **not** declare that UTXO-01, OTS-01 or any other component has been successfully attacked, fixed, independently audited or certified. Populate the register only with observed evidence.
