# ERX-WP-0.8-CLARIFICATION-001 — Three Call UTXOs, Three OTS Phase Seals and Separate Availability

| Field | Value |
|---|---|
| Version | 1.1.0 |
| Status | DESIGN CLARIFICATION — LAEV REQUIREMENT |
| Date | 2026-11-29 |
| Scope | ERX-911 / WP-0.8 |

## 1. Governing model
Every individual incoming 911 call has exactly three call UTXO stages and three corresponding OTS evidence commitments. The operator's availability UTXO belongs to a separate lifecycle and is not counted as one of the three call UTXOs.

## 2. Three call UTXO stages
1. **UTXO-01 — Incoming call and authorized transfer.** A unique incoming request enters ERX and creates its incoming-call UTXO. ERX verifies the genuine institution-authorized 911 receiving endpoint and the authorized regional destination/operator pool. The call is transferred through the institutional telephone/network bypass. When the authorized destination successfully accepts the transfer, the incoming-call UTXO is consumed exactly once. Failed/pending attempts are not successful transfers and must be handled idempotently with institutional emergency fallback.
2. **UTXO-02 — Operator initial protocol completed.** The real authorized operator answers, states their name, performs the prescribed presentation/greeting and initial protocol, and begins receiving the caller's declaration. The resulting phase state is linked to the same call/session and authenticated operator.
3. **UTXO-03 — Conversation closed.** When the operator ends the conversation, the active communication state is consumed once and the closure state is created. It commits to the complete ordered call log, including declaration, dialogue, operator responses/actions and terminal event.

No fourth call UTXO is created for assignment, declaration, dialogue, location, dispatch, individual screen inputs, OTS retry or sub-events. These are authenticated ordered log events or references inside the three phase records.

## 3. Three OTS commitments
- **OTS-01:** commitment to the JSON manifest for incoming request, institution/endpoint, regional routing and successful/failed transfer evidence.
- **OTS-02:** commitment to the JSON manifest for operator identity reference, presentation and required initial protocol completion.
- **OTS-03:** commitment to the closure manifest and the final ordered log, including declaration and operator responses/actions.

Each OTS commitment is submitted after the corresponding phase event/manifest is durably recorded. The OTS proof may be received later. The call continues regardless.

## 4. Responsibility boundary
**UTXO:** operational authorization, state transition, one-time consumption, duplicate/replay prevention and atomicity.

**Call log:** append-only ordered record of the call's events from reception through closure, linked by CALL_ID and SESSION_ID.

**JSON manifests:** phase-specific structured commitments to the relevant log segments and transition references.

**OTS:** subsequent timestamp anchoring of the exact manifest commitment. OTS does not authenticate a 911 endpoint/operator, establish regional authorization, prove operator training or establish the truth of recorded dialogue. Those require institutional credentials, signed source events and controlled records.

## 5. Emergency non-interference
OTS is never a dependency for call authorization, telephone routing/bypass, answering, protocol, dispatch, dialogue or closure. Submission, confirmation, retry, delay or outage cannot delay, block, reject, disconnect or deprioritize emergency service. Evidence is retained locally and anchored asynchronously. OTS pending is an evidence status, not a call state.

## 6. Separate operator availability lifecycle
After the operator ends the call, the operator selects ONLINE or OFFLINE. If ONLINE and institutionally confirmed ready, ERX issues a fresh single-use agent-availability UTXO. If OFFLINE, BUSY, PAUSED, signed out, stale or unknown, no AVAILABLE UTXO is issued. When a new incoming call is assigned to that operator, the availability UTXO is consumed once. This state is separate from the previous call's three UTXOs and three OTS commitments.

## 7. Verification and privacy
UTXO transition validity, institutional/agent signature validity, event-log integrity and each OTS proof are separate verification dimensions. Public OTS metadata contains only commitments; caller identity, precise location, medical details, audio and transcript remain under institutional access and retention controls. Corrections append linked records and do not overwrite prior evidence.

## 8. Acceptance rule
All WP-0.8 ADRs, schemas, code and tests must preserve the exact three-call-UTXO / three-phase-OTS model and separate operator availability. Any material change requires explicit LAEV approval.

## 9. Sources
- UTXO-911-001 v1.0, sections 1–6.
- ERX-ROADMAP-001 v1.0, sections 2–3 and Phases 1–9.
- Respuesta técnica a las observaciones de ERX-ROADMAP-001.
- LAEV clarification in the project conversation, 2026-11-29.

---
End of clarification.
