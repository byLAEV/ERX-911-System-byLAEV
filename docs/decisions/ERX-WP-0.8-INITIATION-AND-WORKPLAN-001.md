# ERX-WP-0.8-INITIATION-AND-WORKPLAN-001

| Field | Value |
|---|---|
| Version | 0.3.0 |
| Status | IN_PROGRESS — REQUIREMENT MODEL CORRECTED; ADR APPROVAL PENDING |
| Date | 2026-11-29 |
| Project | ERX byLAEV — 911 Double-Spend System |
| Branch | wp-0.8-architecture-decisions |
| Authority | LAEV |

## 1. Purpose
Execute WP-0.8 by converting the eight WP-0.7 decision candidates into controlled ADRs. This update corrects the ADR baseline against UTXO-911-001 v1.0, ERX-ROADMAP-001 v1.0, the technical response to roadmap observations and LAEV's explicit clarification of the call flow. The source UTXO specification is preserved; the interpretation of its earlier 'acceptance UTXO' wording is made traceable in UTXO-911-001-ERRATA-001.

## 2. Entry gate
WP-0.7 is recorded COMPLETED / ACCEPTED under its acceptance determination. WP-0.8 scope was approved 2026-11-24. ADR drafts and repository commits are not equivalent to formal approval.

## 3. Controlling call model
Each individual incoming 911 call has **exactly three call UTXO stages and three corresponding OTS evidence commitments**.

1. **UTXO-01 — Incoming request and authorized regional transfer.** A unique incoming call request creates UTXO-01. ERX validates the genuine institution-authorized 911 endpoint and authorized regional destination/operator pool. The telephone/network bypass transfers the caller to that destination. On successful authenticated acceptance by the authorized destination, UTXO-01 is consumed exactly once. Failed/pending transfer attempts must not be represented as completed transfers. The phase manifest is committed to OTS-01.
2. **UTXO-02 — Operator initial protocol completed.** The real authorized operator answers, identifies themselves by name, performs the prescribed presentation/greeting and initial intake protocol, and begins receiving the caller's declaration. The protocol-stage UTXO is created/transitioned once and linked to the same call/session and operator. Its ordered protocol evidence manifest is committed to OTS-02.
3. **UTXO-03 — Conversation closure.** When the operator ends the conversation, the active communication authorization is consumed once and the unique closure UTXO is created. Its manifest commits to the ordered call log, including caller declaration, operator responses/actions, required inputs and final communication event. It is committed to OTS-03.

The call log is append-only and spans the three phases. Intermediate dialogue, location updates, form inputs, dispatch references and technical events do not create extra call UTXOs or extra phase OTS commitments. Each call has its own CALL_ID and SESSION_ID.

## 4. UTXO versus OTS
UTXO is the operational authorization/state-transition mechanism. It enforces one-time consumption, valid predecessor/successor transitions and protection against replay/double use.

OTS is the subsequent evidence timestamp. Each of the three phase manifests is committed and submitted after its phase event. OTS submission/confirmation/retry is asynchronous and is never a condition for call receipt, regional routing, bypass, operator answer, dialogue, dispatch or closure. OTS does not authenticate the endpoint/operator or prove the truth of the log; institutional credentials, signatures and source evidence do that.

Sensitive caller identity, exact location, medical details, audio and transcript remain under institutional controls. Public OTS data should expose only the commitment necessary for independent verification.

## 5. Separate operator availability lifecycle
After the operator ends the call, they choose ONLINE or OFFLINE. If ONLINE and institutionally confirmed ready, a fresh **agent-availability UTXO** is created. If OFFLINE, busy, paused, signed out, stale or unknown, no AVAILABLE UTXO exists. This is a separate agent lifecycle, not a fourth UTXO of the completed call and not part of its three OTS phase commitments. When a new call is assigned, the availability UTXO is consumed once to prevent double assignment.

## 6. ADR status
| ADR | Subject | Version | Status |
|---|---|---:|---|
| ADR-001 | Three call UTXO stages and transitions | 0.3.0 | PENDING |
| ADR-002 | Independent operator availability UTXO | 0.3.0 | PENDING |
| ADR-003 | Three JSON phase manifests, call log and OTS | 0.3.0 | PENDING |
| ADR-004 | Institution, regional endpoint and operator authentication | 0.3.0 | PENDING |
| ADR-005 | Authorized regional/inter-center transfer | 0.3.0 | PENDING |
| ADR-006 | Atomicity, logs, idempotency and recovery | 0.3.0 | PENDING |
| ADR-007 | Independent verification of three phases | 0.3.0 | PENDING |
| ADR-008 | Consensus and local authority boundary | 0.3.0 | PENDING |

## 7. Completed WP-0.8 refinement work
- Eight ADRs mapped one-to-one to ERX-DEC-CAND-001 through -008.
- Added UTXO-911-001-ERRATA-001 to preserve the original UTXO-911-001 v1.0 while clarifying the three-call-output interpretation.
- Corrected all eight ADRs to version 0.3.0 against the source model.
- Updated the controlling UTXO/OTS clarification.
- Synchronized the machine-readable decision register.
- Preserved pending status for every decision not explicitly approved by LAEV.

## 8. Remaining work
- Review and approve or reject the alternatives in each ADR explicitly.
- Complete canonical JSON schemas, event-log envelope and hash/signature profile after ADR-003/004 approval.
- Define the exact UTXO transaction encoding and state-transition table, including successful transfer acceptance and retry/failure behavior.
- Implement reproducible tests for duplicate transfer, replay, concurrent assignment, protocol completion, closure race, OTS outage and stale recovery.
- Verify PR, CI and traceability before WP-0.8 closeout.

## 9. Acceptance criteria
- Eight candidates map to eight ADRs and the register matches all current versions/statuses.
- Three call UTXO purposes and three OTS phase commitments are consistently described.
- Operator availability is explicitly separate and conditional on ONLINE plus institutional readiness.
- OTS is asynchronous and cannot interfere with emergency handling.
- No draft option is represented as approved.
- Source references, history, superseded versions and unresolved issues remain traceable.
- WP-0.8 completion is declared only after all required evidence and approvals exist.

## 10. Current status
WP-0.8 remains IN_PROGRESS. The requirement model and eight ADR drafts have been corrected to version 0.3.0. All eight ADRs remain PENDING; this update does not approve a cryptographic profile, implementation, institutional deployment or production operation. Phase 1 implementation must follow the roadmap's foundation-package gate.

---
End of ERX-WP-0.8-INITIATION-AND-WORKPLAN-001
