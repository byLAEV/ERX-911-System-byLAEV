# ERX-LAB-001 — Executable Simulation Plan

| Field | Value |
|---|---|
| Document ID | ERX-LAB-001 |
| Version | 1.0.0 |
| Status | IMPLEMENTED IN REPOSITORY / EXECUTION EVIDENCE PENDING |
| Scope | Local executable simulation with synthetic data |

## 1. Objective
Demonstrate the current ERX UTXO engine through a repeatable synthetic call and tests for single-use consumption and concurrent attempts. This is a laboratory, not a production deployment or institutional pilot.

## 2. Boundaries
- Preserve the three call UTXO phases and three phase-specific OTS commitments in UTXO-911-001 and the UTXO/OTS boundary clarification.
- Agent availability remains a separate lifecycle.
- UTXO controls transitions and one-time consumption.
- OTS is asynchronous evidence. PENDING is not proof of submission or Bitcoin anchoring.
- OTS must not block call handling or closure.
- Institutional authority remains with each institution. Simulated booleans are not production credentials.
- Institutional interfaces remain mandatory for institutional integration.
- Extended audit capabilities remain outside the commercial core.

## 3. Scenario
1. Synthetic call ingress and phase-1 UTXO creation.
2. Simulated transfer acceptance and phase-1 consumption.
3. Simulated operator protocol and phase-2 UTXO creation.
4. Synthetic location/dialogue references appended to the event log.
5. Closure, phase-2 consumption and phase-3 UTXO creation.
6. Inspection of exactly three OTS outbox commitments.

## 4. Adversarial test
Two independent SQLite engine connections attempt to consume the same phase-1 outpoint concurrently. Exactly one transition must succeed and one must be rejected. This tests the current single-database atomicity model, not distributed consensus.

## 5. Execution
    python -m simulation.run_lab
    python -m unittest discover -s tests -v

## 6. Acceptance criteria
- UTXO phases are [1, 2, 3].
- OTS phases are [1, 2, 3].
- Spent-state vector is [true, true, false] after normal closure.
- OTS remains PENDING unless a separately implemented real adapter submits and verifies proofs.
- Concurrent double-spend yields exactly one ACCEPTED and one REJECTED.
- Existing tests remain intact.
- No real caller, precise location, audio, transcript, phone number, or credential is used.

## 7. Non-claims
Passing the local lab does not establish real operator identity, institutional authorization, telephone/location/CAD/dispatch integration, OTS anchoring, production security, legal compliance, high availability, or multi-host distributed safety.

## 8. Next gate
Run the lab and complete existing suite in CI; retain logs and test reports. Then implement a separately reviewed real OTS adapter and institutional contract tests. Phase 1 remains governed by WORKPLAN-PHASE-1.md; this lab does not close Phase 1 or authorize Phase 2.
