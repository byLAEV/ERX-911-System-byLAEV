# ERX-ADR-001 — Three-UTXO 911 call lifecycle and single-use transitions

| Field | Value |
|---|---|
| Version | 0.6.0 |
| Status | ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29 |
| Authority | LAEV |
| Date | 2026-11-29 |


## Formal decision
LAEV authorized adoption of the recommended direction for this ADR on 2026-11-29. This adoption approves the architectural direction and stated boundaries in this version; it does not approve deferred implementation profiles, production deployment, institutional certification or any detail explicitly left for a later work package.

## 1. Governing source and requirement
This ADR implements the three-stage model in UTXO-911-001 v1.0, sections 1–6, refined by LAEV's clarification dated 2026-11-29. Every individual incoming 911 call follows the same three-stage call-lifecycle format, with a defined final closure UTXO on every communication disconnect. The operator availability output is a separate agent-lifecycle UTXO and is not counted among the three call-stage UTXOs. A stage that never occurred is recorded as NOT_REACHED in its phase manifest and closure evidence; the system must not fabricate its UTXO. The three OTS phase commitments remain present: OTS-02 timestamps either the completed protocol manifest or a NOT_REACHED manifest.

UTXO enforces single-use authorization and state transitions. OTS anchors the evidence record for each phase after the operational event; it is not the call-routing or authorization engine.

## 2. Three UTXOs of one call
1. **UTXO-01 — Incoming call / authorized transfer.** Created for one unique incoming 911 request. It identifies the request and its pending state. The system validates the institution-authorized 911 endpoint and the authorized regional operator/center destination. The call is transferred through the authorized bypass. When that transfer is successfully accepted by the authorized destination, UTXO-01 is consumed exactly once. Its evidence manifest is committed to OTS-01. A failed transfer must not be recorded as a completed transfer or create a duplicate call; retry behavior is idempotent and follows the institution's emergency fallback.
2. **UTXO-02 — Operator protocol completed.** Once the real authorized operator has answered and completed the required initial communication protocol (including stating their name, the prescribed introduction and beginning the caller's declaration/intake), the protocol-completion state is created and linked to the same call/session and operator. The protocol log/manifest is committed to OTS-02. This UTXO attests to the protocol-stage transition; it does not by itself prove the truth or quality of spoken content. Institutional identity, workstation and event evidence are required.
3. **UTXO-03 — Conversation closed.** When the communication between the caller's device and the 911 center is disconnected for any reason, the active communication state is consumed and the unique UTXO-03 closure state is created. This applies whether the disconnect follows a full conversation, occurs during the operator's initial protocol, or occurs before an operator answers. Its manifest consolidates all events that actually occurred, the ordered call-log references, the disconnect event/reason when available, and explicit stage outcomes (COMPLETED or NOT_REACHED). OTS-03 anchors this closure manifest. No missing operator protocol, declaration, dialogue, response or action may be fabricated.

The call uses exactly these three defined UTXO stage types. Do not introduce a fourth call UTXO for acceptance, declaration, dialogue, location, dispatch, OTS retry or closure sub-events. UTXO-03 is the mandatory terminal communication-close output whenever the device-to-center communication disconnects, regardless of how early that occurs. Those are authenticated events and references in the call's ordered log. The exact transaction-envelope mapping between phase outputs and consumed predecessor inputs must be formalized in the transition specification; no event may create a second spendable branch.

## 3. Required event order
Incoming request → UTXO-01 created → institutional endpoint and regional destination verified → authorized bypass/transfer accepted → UTXO-01 consumed once → (if an authorized operator answers and completes the initial protocol: UTXO-02 created) → dialogue/declaration/action events appended as they occur → on any device-to-center communication disconnect, UTXO-03 closure is created and OTS-03 anchors the actual event history. If the disconnect occurs before the operator protocol, UTXO-02 is not created, while the phase-02 manifest records NOT_REACHED and is timestamped by OTS-02. If the disconnect occurs during the protocol, only the events and stage transitions actually completed are recorded; UTXO-03 still closes the communication.

OTS-01, OTS-02 and OTS-03 are generated from the corresponding phase manifests after the relevant event/transition. OTS anchoring may complete later.

## 4. State and evidence invariants
- The call schema always defines the same three UTXO stages and three OTS phase slots; UTXO-03/OTS-03 close every disconnected communication, including early disconnects. UTXO-02 exists only if the operator completed the initial protocol; OTS-02 always timestamps the phase-02 manifest, whose status is COMPLETED or NOT_REACHED.
- Each call has a unique CALL_ID and SESSION_ID; every stage and log event is linked to them.
- Each spendable UTXO is consumed at most once; no replay, duplicate transfer, duplicate protocol completion or duplicate closure.
- Consumption and successor creation are atomic within the authoritative ERX Core store.
- A call-stage transition requires the correct authenticated authority and predecessor state.
- OTS proof validity is separate from UTXO transition validity and institutional identity validity.
- OTS pending, retrying or unavailable never delays, blocks, rejects, disconnects or deprioritizes emergency handling.
- The call communication closing is distinct from the emergency incident/CAD case closing.
- Communication disconnect, not successful completion of the conversation, is the trigger for UTXO-03/OTS-03.
- An early disconnect does not alter the three-stage schema; closure records which earlier stages occurred and which were NOT_REACHED.
- Caller data, location, audio, transcript and medical details remain under institutional access and retention controls; public timestamp commitments expose no raw sensitive payload.
- Corrections append linked events/manifests; they do not rewrite historical records.

## 5. Availability boundary
After UTXO-03, the operator chooses ONLINE/available or OFFLINE/unavailable. A fresh **agent-availability UTXO** is created only if the operator selects ONLINE and the institution confirms the operator is actually eligible to receive another call. This availability UTXO belongs to the operator lifecycle, not to the three UTXOs of the preceding call. When a future call is assigned to that operator, the availability UTXO is consumed once. OFFLINE, busy, paused, signed-out, stale or unknown means no AVAILABLE output.

## 6. Alternatives
- Three call UTXO phases with authenticated intermediate events and three asynchronous OTS commitments — matches UTXO-911-001 and LAEV's clarification.
- One UTXO per every dialogue/input event — rejected because it changes the defined three-stage call model and adds unnecessary transaction complexity.
- One call UTXO only plus logs — rejected because it removes the three explicit phase states required by the source specification.

## 7. Decision status
**ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29.** This version records the controlling LAEV requirement and corrects the previous interpretation. It does not approve a concrete transaction encoding, cryptographic profile or production implementation. Those require the transition specification and explicit approval.

## 8. Dependencies and consequences
ADR-002 defines availability separately. ADR-003 defines the three phase manifests and asynchronous OTS queue. ADR-004 defines institutional/operator credentials and signed events. ADR-006 defines atomicity, idempotency and recovery. ADR-007 verifies UTXO, identity and OTS independently. ADR-008 limits consensus claims to the deployment topology.

## 9. Sources
- UTXO-911-001 v1.0, sections 1–6.
- ERX-ROADMAP-001 v1.0, sections 2, 3.1, 3.2, Phase 1 and Phase 6.
- Respuesta técnica a las observaciones de ERX-ROADMAP-001.
- LAEV clarification in this project conversation, 2026-11-29.

## 10. History
- 2026-11-29 — v0.1.0 initial draft.
- 2026-11-29 — v0.2.0 prior interpretation.
- 2026-11-29 — v0.3.0 corrected to exactly three call UTXO stages, three OTS commitments, and a separate optional agent-availability UTXO.

- 2026-11-29 — v0.4.0 adopted by LAEV, scope-limited; deferred specifications remain open.
- 2026-11-29 — v0.5.0 clarifies that any device-to-center disconnect triggers UTXO-03/OTS-03, with uncompleted earlier stages marked NOT_REACHED.
- 2026-11-29 — v0.6.0 clarifies that OTS-02 still timestamps the phase-02 NOT_REACHED manifest to preserve the three OTS commitments; no unearned UTXO-02 is created.
- 2026-11-29 — v0.5.0 clarifies that any communication disconnect triggers UTXO-03/OTS-03; uncompleted earlier stages are NOT_REACHED, not fabricated.

---
