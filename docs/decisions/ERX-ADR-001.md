# ERX-ADR-001 — Three-stage 911 call UTXO state machine

| Field | Value |
|---|---|
| Version | 0.2.0 |
| Status | PENDING — REQUIREMENT BASELINE CLARIFIED; IMPLEMENTATION NOT APPROVED |
| Authority | LAEV |
| Date | 2026-11-29 |

## 1. Controlling requirement
Exactly three UTXO purposes exist in the call communication lifecycle:
1. **UTXO-01 — Authorized 911 reception:** establish that the call entered through institution-authorized 911 receiving/routing infrastructure. This guards against false or unauthorized redirection. Verification requires institutional endpoint identity and routing evidence; caller ID or OTS alone is insufficient.
2. **UTXO-02 — Operator and initial protocol:** an authorized agent answers, identifies themselves by name and performs the expected initial greeting/intake protocol, beginning receipt of the caller's declaration. The agent and workstation/institution must be attributable.
3. **UTXO-03 — Conversation closure:** establish that the conversation between caller and agent ended and the call communication record was closed.

Dialogue, declaration and screen-input milestones remain in the active call evidence history; they do not create another call UTXO. Approved DP-02 remains controlling: acceptance is an authenticated event/sub-state in the atomic UTXO-01→UTXO-02 transition, not a fourth spendable output.

## 2. Decision problem
Define transition graph, atomic consume/create semantics, event evidence and exception behavior without changing the three purposes.

## 3. Alternatives
1. Three stage outputs with detailed milestones as authenticated append-only events linked to the relevant stage.
2. Additional spendable outputs for assignment, greeting, declaration or dialogue; conflicts with the three-stage requirement and DP-02 unless LAEV changes the requirement.
3. Three outputs with internal event records but no defined signature/ordering scheme; incomplete until event authenticity and ordering are specified.

## 4. Required transition model
| Current stage | Guard/event | Next stage | Evidence |
|---|---|---|---|
| UTXO-01 RECEIVED/WAITING | Authorized 911 endpoint/routing evidence; unique call/session reference | UTXO-02 after authorized agent acceptance and initial protocol | OTS-01 receipt/waiting manifest |
| UTXO-02 OPERATOR/ACTIVE COMMUNICATION | Authenticated agent; named self-identification; initial greeting/intake; ordered dialogue and required input events | UTXO-03 after conversation ends | OTS-02 operator/initial-protocol manifest |
| UTXO-03 CLOSED | Authorized terminal event; unique call/session reference; closure manifest | No further call-stage UTXO | OTS-03 closure manifest |

The transaction envelope, spend authorization and event schema remain subject to ADR-003/004.

## 5. Invariants
- Exactly three call UTXO purposes; availability is not a fourth call UTXO.
- Each stage output is consumed at most once; consumption and successor creation are atomic.
- No replay, duplicate spend or unauthorized transition.
- Closed communication is not reopened by rewriting history; corrections are linked records.
- Call communication closure is distinct from dispatch/incident closure.
- OTS is never a precondition for call receipt, routing, answering, dialogue, dispatch or closure.
- OTS pending/retrying/unavailable does not change call-state validity or interrupt service.

## 6. Evaluation and decision status
The three-output model is the only alternative consistent with the clarified LAEV requirement and DP-02. This ADR records the requirement baseline; it does not approve transaction format or implementation.
**PENDING — implementation decision not approved.** Detailed state machine, signatures, transaction schema, replay protection and exception transitions require review and approval.

## 7. Consequences and dependencies
- ADR-002 keeps operator availability separate.
- ADR-003 defines manifests and UTXO references without circular commitments.
- ADR-004 defines endpoint/operator signatures and credentials.
- ADR-005 defines authorized inter-center transfer.
- Tests cover replay, duplicate delivery, simultaneous acceptance, closure races, OTS outage and stale restore.

## 8. Sources
- ERX-WP-0.8-CLARIFICATION-001.
- ERX-ROADMAP-001, Phase 1.
- UTXO DE COMUNICACIÓN 911 byLAEV.
- WP-0.3 DP-02; ERX-DEC-CAND-001.

## 9. History
- 2026-11-29 — v0.1.0 initial draft.
- 2026-11-29 — v0.2.0 aligned to three UTXO purposes; OTS asynchronous; availability separate.

---
