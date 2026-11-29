# ERX-WP-0.8-INITIATION-AND-WORKPLAN-001

| Field | Value |
|---|---|
| Document ID | ERX-WP-0.8-INITIATION-AND-WORKPLAN-001 |
| Version | 0.2.0 |
| Status | IN_PROGRESS — ARCHITECTURE REQUIREMENTS REFINED; DECISIONS PENDING |
| Date | 2026-11-29 |
| Project | ERX byLAEV — 911 Double-Spend System |
| Branch | wp-0.8-architecture-decisions |
| Authority | LAEV |

## 1. Purpose
Execute the approved WP-0.8 scope by converting eight WP-0.7 decision candidates into controlled ADRs. Each ADR records context, problem, alternatives, status, rationale, consequences, sources, owner and history. This work does not authorize Phase 1 implementation.

## 2. Entry gate
WP-0.7 is recorded COMPLETED / ACCEPTED on 2026-11-29 under acceptance determination v1.4.0; WP-0.3 and WP-0.6 are COMPLETED / ACCEPTED. The WP-0.7 candidate register routes ERX-DEC-CAND-001 through -008 to WP-0.8. WP-0.8 scope was approved 2026-11-24. A candidate or ADR draft is not an approved decision.

## 3. Controlling 911 call model
The call lifecycle has exactly three UTXO purposes:

1. **UTXO-01 — Authorized 911 reception.** Verify that the call entered through an institution-authorized 911 receiving/routing endpoint, with verifiable endpoint identity and routing evidence. The receipt/waiting JSON manifest is committed to OTS-01.
2. **UTXO-02 — Authorized operator and initial protocol.** Verify that an authorized agent answered, identified themselves by name and performed the expected initial greeting/intake protocol, beginning receipt of the caller's declaration. Operator, workstation and institutional authorization must be attributable. The operator/protocol manifest is committed to OTS-02.
3. **UTXO-03 — Conversation closure.** Verify that the conversation between caller and agent ended and the communication record was closed. The final closure manifest is committed to OTS-03.

The declaration, dialogue and required screen inputs are recorded as ordered evidence events within the active call record. They do not create another call UTXO. The approved DP-02 disposition remains in force: acceptance is an authenticated event/sub-state within atomic UTXO-01→UTXO-02, not a fourth spendable output.

## 4. UTXO and OTS responsibility boundary
**UTXO controls operational state.** It validates authorized transitions and enforces one-time consumption. A consumed authorization cannot be replayed or spent twice.

**OTS seals evidence after the corresponding sequence/event.** It anchors a commitment to the corresponding JSON manifest and supports later verification of its existence by the anchored time and integrity. OTS does not authenticate the institution, endpoint, operator or training and does not prove the truth of a manifest claim by itself. Those require institution-controlled credentials, signed records and source evidence.

**Non-interference is mandatory.** OTS submission, confirmation, retry, delay or unavailability must never delay, block, reject, disconnect or deprioritize emergency call receipt, routing, answering, dialogue, dispatch or closure. OTS is not an authorization or routing dependency. Evidence is retained locally and anchored asynchronously. OTS pending/retrying/unavailable is an evidence status, not a call state.

Sensitive caller identity, exact location, medical details, audio and transcript must remain under institutional access and retention controls. Public OTS metadata should contain only the necessary commitment, not raw sensitive content.

## 5. Separate operator availability lifecycle
Operator availability is not a fourth call UTXO. A fresh AVAILABLE authorization may be issued only when the operator is actually ready and institutionally permitted to receive another call. BUSY, PAUSED, signed-out, unavailable, stale or unknown states must not be represented as AVAILABLE. UTXO-03 does not automatically restore availability.

## 6. ADR execution status
| ADR | Subject | Current version | Status |
|---|---|---:|---|
| ERX-ADR-001 | Three-stage call UTXO state machine | 0.2.0 | PENDING — requirement baseline clarified |
| ERX-ADR-002 | Independent operator availability | 0.2.0 | PENDING — requirement baseline clarified |
| ERX-ADR-003 | JSON manifests / UTXO / OTS boundary | 0.2.0 | PENDING — schema design required |
| ERX-ADR-004 | Institutional endpoint/operator authentication | 0.2.0 | PENDING — cryptographic profile not approved |
| ERX-ADR-005 | Authorized inter-center transfer | 0.2.0 | PENDING — coordination model not approved |
| ERX-ADR-006 | Recovery and monotonic history | 0.2.0 | PENDING — recovery design not approved |
| ERX-ADR-007 | Independent verifier trust boundary and evidence report | 0.2.0 | PENDING — verification contract clarified |
| ERX-ADR-008 | Consensus scope and operational approval boundary | 0.2.0 | PENDING — scope boundary clarified |

## 7. Workplan execution
| Activity | Evidence |
|---|---|
| 0.8.1 | Controlled initiation and ADR format |
| 0.8.2 | Eight ADRs mapped one-to-one to WP-0.7 candidates |
| 0.8.3–0.8.4 | Context and problem recorded |
| 0.8.5 | Alternatives recorded |
| 0.8.6 | Status explicitly marked; no draft option treated as approved |
| 0.8.7–0.8.8 | Rationale and consequences recorded |
| 0.8.9–0.8.10 | Approved and pending decisions distinguished |
| 0.8.11 | History retained in ADR records |

## 8. Remaining work
- Obtain LAEV decisions on the eight ADRs; drafts remain pending and no cryptographic or consensus profile is approved.
- Review all eight ADRs for consistency with the three call UTXOs, three OTS commitments, separate operator availability and non-interference.
- Define canonical JSON Schema and test vectors only after ADR-003/004 decisions are approved.
- Record explicit LAEV decisions and rationale; keep unresolved decisions PENDING.
- Verify the decision register, references, branch, PR and CI.
- Prepare WP-0.8 completion dossier only after every acceptance criterion is evidenced.

## 9. Acceptance criteria
- Every material decision has context, problem, alternatives, decision/status, rationale, consequences, sources, owner and history.
- Eight candidates map to eight ADRs or documented dispositions.
- The decision register matches the ADR documents.
- No pending option is represented as approved.
- Adopted decisions have explicit LAEV decision evidence.
- Superseded records remain accessible.
- Closeout identifies remaining pending matters and confirms no unauthorized implementation.

## 10. Current status
WP-0.8 is IN_PROGRESS. The 911 requirement baseline has been clarified and ADR-001 through ADR-006 updated to version 0.2.0. All eight ADRs are at version 0.2.0 with their contexts, alternatives, invariants and decision boundaries documented. All eight remain PENDING; no implementation decision has been approved. No ADR implementation decision has been approved by this update. Phase 1, production deployment and institutional operation are not authorized.

---
End of ERX-WP-0.8-INITIATION-AND-WORKPLAN-001
