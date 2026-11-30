# ERX-SECURITY-001 — Implementation Plan

- **Version:** 1.0.0
- **Status:** PROPOSED
- **Parent policy:** [ERX-SECURITY-001-POLICY.md](ERX-SECURITY-001-POLICY.md)

## Objective

Implement an auditable security-evaluation workflow without changing the UTXO or OTS protocol core and without introducing a dependency into emergency-call handling.

## Work sequence

### SEC-01 — Governance and record format
- Publish policy, register, case template and evidence-storage rules.
- Record the initial baseline as having no asserted reproduced findings.
- Obtain explicit project-authority approval.

### SEC-02 — Test harness and invariant catalogue
- Map each UTXO invariant to existing unit tests and identify adversarial gaps.
- Add isolated tests for concurrency, replay, duplicate identities, atomicity, rollback and crash recovery.
- Distinguish prototype-local SQLite guarantees from distributed-system guarantees.

### SEC-03 — OTS evidence integrity
- Define canonical manifest bytes and hash binding before adversarial verification.
- Test altered manifests, wrong digests, mismatched call/phase IDs, missing proofs and invalid proof material.
- Keep timestamp existence separate from operator identity and event truth.

### SEC-04 — Telecom and human simulation
- Use mock carrier/operator endpoints, synthetic call metadata and controlled network impairment.
- Test spoofed routing metadata, unauthorized endpoint claims, retries, timeouts, duplicate deliveries and misleading operator states.
- Use scripted human participants and synthetic displays only; do not test against live emergency operators or public 911 infrastructure.

### SEC-05 — CI enforcement
- Validate case metadata and register references.
- Verify SHA-256 evidence manifests.
- Run regression tests for every confirmed vulnerability.
- Ensure CI never silently deletes or rewrites historical case records.

### SEC-06 — Remediation and independent challenge
- For each reproduced vulnerability, preserve the original package, patch, rerun the same exploit and retain both results.
- Publish sanitized reproduction material.
- Invite independent developers to reproduce and challenge both the vulnerability and the claimed fix.

## Exit criteria

This work package is complete only when the policy is approved, the record format is validated, evidence integrity checks run in CI, at least one complete attack-to-regression demonstration is recorded (or the absence of a reproduced vulnerability is explicitly reported without claiming the demonstration), and limitations are documented. Independent review is reported separately and never self-awarded.

## Scope boundary

This plan does not claim that any security campaign has been run, that the prototype is production secure, or that ERX is approved for real emergency communications.
