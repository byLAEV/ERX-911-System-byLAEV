# ERX-WP-0.8-FORMAL-ACCEPTANCE-RECORD-001

| Field | Value |
|---|---|
| Work package | WP-0.8 — Architecture Decision Register (ADR) |
| Project | ERX-911-System-byLAEV |
| Authority | LAEV |
| Decision date | 2026-11-29 |
| Status | COMPLETED / ACCEPTED — SCOPE-LIMITED |
| Workplan | WORKPLAN-PHASE-0 v1.5.8 |

## 1. Acceptance determination

WP-0.8 is formally accepted within the bounded scope of:
1. The eight architecture decision records ADR-001 through ADR-008, adopted by LAEV on 2026-11-29 with explicit scope limitations.
2. The synchronized decision register and controlling clarification for the three call UTXO stages, three OTS phase commitments, early disconnect closure and separate operator availability lifecycle.
3. The SQLite single-authority reference prototype implementing the adopted call-state transitions and the regression tests described below.

This acceptance closes WP-0.8 as a decision-and-reference-prototype work package. It does not certify a production 911 system, institutional deployment, live OTS service or multi-institutional distributed consensus.

## 2. Controlling accepted behavior

- UTXO-01 represents the unique incoming 911 request and authorized regional transfer; it is consumed once on authenticated destination acceptance.
- UTXO-02 is created only when the authorized operator actually completes the initial protocol.
- UTXO-03 is the terminal communication-closure output on every device-to-center disconnect, including an early disconnect before operator protocol completion.
- OTS-01, OTS-02 and OTS-03 remain the three fixed phase evidence commitments.
- OTS-02 records COMPLETED or NOT_REACHED. NOT_REACHED does not create a false UTXO-02.
- OTS-03 commits the actual closure and the events that occurred.
- OTS remains asynchronous and cannot block emergency handling.
- Operator availability is a separate lifecycle and is not a fourth call UTXO.

## 3. Implementation and verification evidence

### Architecture integration
- PR #7 merged to main.
- Merge commit: `83b22581826b34c6edab0e7569baa95094518b26`.
- Eight ADRs and the decision register are present on main; all eight entries are `ADOPTED_SCOPE_LIMITED`.

### Prototype integration
- PR #10 merged to main; ingress/early-disconnect correction PR #11 merged afterward.
- PR #10 merge commit: `a419e02b736f5bfe02e46cb201dde0ebe0210097`.
- PR #11 merge commit: `91473189670c337e7de1636e1f04d81ff57734d0`.
- Implementation: `erx_utxo/core.py`.
- Tests: `tests/test_utxo_core.py`.
- Workflow: `.github/workflows/wp-0.8-conformance.yml`.

### CI evidence
- Workflow run: [#16 — WP-0.8 ERX UTXO conformance tests](https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46246884193).
- Run ID: `46246884193`.
- Conclusion: `success`.
- Job: `unit-tests` — completed successfully.
- Step: `Run UTXO conformance tests` — completed successfully.
- Regression suite: 25 test methods.

### Covered properties
- Normal three-phase call lifecycle and three OTS phase records.
- Early disconnect before regional transfer acceptance; pending UTXO-01 is consumed by closure and cannot be replayed.
- OTS-01 is queued at initial request reception, as specified in UTXO-911-001 v1.0 §2.4.
- Early disconnect after authorized transfer and before operator answer.
- OTS-02 NOT_REACHED without fabricating UTXO-02.
- UTXO-03 and OTS-03 terminal closure on early disconnect.
- Rejection of fabricated phase-02 outpoints.
- Normal closure consumes the actual UTXO-02.
- Single-use transfer, double-spend rejection and cross-call outpoint rejection.
- Idempotency and event-ID collision rejection.
- Concurrent spend attempts and two SQLite connections.
- Persistence across database restart.
- Call-log immutability after closure.
- OTS pending state does not block call progress.
- Independent operator availability UTXO lifecycle.

## 4. Explicit limitations and deferred work

The prototype is a single-authority SQLite reference implementation. Authorization booleans stand in for institutional verification and are not production credentials. The following are not claimed as completed by this acceptance:
- Production cryptographic signatures, key management and institutional credential verification.
- Distributed or multi-authority consensus and fault-tolerant replication.
- Live OpenTimestamps submission, proof retrieval and independent proof verification.
- Final JSON Schema, canonical-byte profile and production signature envelope.
- Telecom/CAD interoperability, institutional acceptance, regulatory certification, deployment and live emergency operation.
- Independent external technical audit.

These items remain deferred to their receiving work packages and must not be represented as WP-0.8 deliverables already implemented.

## 5. Formal decision

**WP-0.8: COMPLETED / ACCEPTED — SCOPE-LIMITED — 2026-11-29.**

The acceptance is issued under LAEV's express instruction to complete WP-0.8 and advance to the next work package. The acceptance boundary and deferred items above are binding. No Phase 1 or production-operation authorization is granted.

## 6. Next dependency release

WP-0.9 — Risk and Dependency Register is eligible to begin under its already approved scope. Its work must record the deferred technical and institutional matters above with owner, impact, mitigation and closure condition. This WP-0.8 acceptance does not declare WP-0.9 completed.

---
LAEV / byLAEV · ERX-911-System-byLAEV


## 7. Ingress conformance addendum — 2026-11-29

A final source-to-code comparison against `UTXO-911-001 v1.0`, section 2.4, identified that OTS-01 must be queued when the incoming request is first received, not deferred until transfer acceptance. The original implementation also needed a terminal path for a device disconnect before regional transfer acceptance.

These corrections were merged through PR #11 (merge commit `91473189670c337e7de1636e1f04d81ff57734d0`) after conformance workflow run #16 succeeded. The updated implementation queues OTS-01 at ingress. If the call disconnects before transfer acceptance, it consumes the still-pending UTXO-01 in the terminal closure, records phase 01 as `RECEIVED_NOT_TRANSFERRED`, records phase 02 as `NOT_REACHED`, creates UTXO-03/OTS-03, and rejects any later replay of the incoming outpoint.

The accepted test suite is now 25 test methods. This addendum supersedes any earlier description that implied OTS-01 was queued only after transfer acceptance.

**Final WP-0.8 determination remains: COMPLETED / ACCEPTED — SCOPE-LIMITED — 2026-11-29.**
