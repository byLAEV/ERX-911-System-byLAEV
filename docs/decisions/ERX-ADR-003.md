# ERX-ADR-003 — Three phase JSON manifests, sequential logs and OTS evidence

| Field | Value |
|---|---|
| Version | 0.5.0 |
| Status | ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29 |
| Authority | LAEV |
| Date | 2026-11-29 |


## Formal decision
LAEV authorized adoption of the recommended direction for this ADR on 2026-11-29. This adoption approves the architectural direction and stated boundaries in this version; it does not approve deferred implementation profiles, production deployment, institutional certification or any detail explicitly left for a later work package.

## 1. Governing requirement
Every individual 911 communication uses the same three-stage UTXO/OTS format. UTXO-03 and OTS-03 are the mandatory terminal communication-closure stage whenever the device-to-center communication disconnects, even if the disconnect occurs before an operator answers or completes the initial protocol. The phase-02 UTXO is created only if the operator actually completes the initial protocol. The phase-02 JSON manifest and OTS-02 evidence slot still exist for every call: if the protocol did not occur, the manifest records NOT_REACHED and OTS-02 timestamps that truthful non-occurrence record. No operator-protocol UTXO is fabricated. The sequential log begins at incoming-call reception/authorized transfer and records only events that actually occur.

## 2. Manifest mapping
| Manifest | UTXO | OTS | Required evidence purpose |
|---|---|---|---|
| call-01-reception-transfer.json | UTXO-01 | OTS-01 | Unique request; reception; institutional 911 endpoint; regional authorized destination/operator routing; transfer/bypass result; event times; location status/reference; transition references |
| call-02-operator-protocol.json | UTXO-02 | OTS-02 | Same CALL_ID/SESSION_ID; authenticated operator and workstation; operator acceptance; spoken name/presentation; required initial protocol milestones; beginning of declaration/intake; ordered log references |
| call-03-conversation-closure.json | UTXO-03 | OTS-03 | Mandatory on any device-to-center communication disconnect; same call/session; all actually occurred ordered events; disconnect/closure reason/time; explicit prior-stage outcomes (COMPLETED or NOT_REACHED); references to phase commitments that actually exist |

Field names, required/optional status, canonical serialization, signatures, privacy classification and JSON Schema remain to be approved. Do not infer that raw audio/transcript or precise location should be placed in a public OTS payload; OTS should receive only the cryptographic commitment, with sensitive source records retained under institutional controls.

## 3. Sequential event log
- The log is append-only and linked to one CALL_ID and SESSION_ID.
- Every event has a unique event ID, sequence number, event type, event time/source, issuer/actor reference, authorization reference and prior-event/hash reference as appropriate.
- Reception, routing and bypass success/failure are distinct events.
- Operator presentation and protocol milestones are recorded in order.
- Caller declaration, dialogue, operator responses, screen/form inputs, location updates, dispatch references and technical incidents are events in the same call log; they do not create additional call UTXOs.
- The closure manifest commits to the final ordered log or its authenticated digest/root and links only prior phase manifests that actually exist; it explicitly marks any uncompleted earlier phase as NOT_REACHED.
- Corrections append a superseding/correction event; prior records remain preserved.

## 4. OTS sequencing and non-interference
After each phase manifest that corresponds to an event that actually occurred is finalized and committed locally, queue its exact canonical-byte commitment for OTS. OTS-01 is associated with reception/transfer, OTS-02 is always issued for the phase-02 manifest: COMPLETED when the operator protocol occurred, or NOT_REACHED when it did not. OTS-03 is always issued for every communication disconnect/closure. The phase-02 UTXO exists only for a completed protocol; OTS-02 can timestamp the NOT_REACHED manifest without creating a false UTXO. OTS confirmations may arrive later. Store submission/confirmation/retry status independently from call UTXO validity. No OTS network call may block call routing, operator answer, protocol, dispatch, dialogue or call closure. OTS failure changes evidence status only.

## 5. Alternatives
1. Three fixed phase slots/manifests plus one append-only call log; phase 03 closure is mandatory on every disconnect, and phase 02 OTS records either COMPLETED or NOT_REACHED — selected as requirement baseline.
2. Separate manifest/OTS for every dialogue event — rejected as unnecessary and inconsistent with three OTS per call.
3. One final manifest only — rejected because it loses independently anchored phase milestones.

## 6. Decision status
**ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29.** The three-stage format remains fixed; UTXO-03/OTS-03 always close a disconnected communication, while unoccurred earlier stages are marked NOT_REACHED rather than fabricated; OTS-02 timestamps that NOT_REACHED record even though no protocol-completion UTXO is created. Canonical JSON profile, digest algorithm, signature envelope, OTS queue/retry semantics and exact schema need formal approval.

## 7. Dependencies
ADR-001 defines phase transitions; ADR-004 signatures/identity; ADR-006 durable event log; ADR-007 verification and evidence report.

## 8. Sources
- UTXO-911-001 v1.0, sections 2–4.
- ERX-ROADMAP-001 v1.0, Phases 2, 5, 6 and 7.
- Respuesta técnica a las observaciones de ERX-ROADMAP-001.
- LAEV clarification in this project conversation, 2026-11-29.

## 9. History
- 2026-11-29 — v0.1.0 initial draft.
- 2026-11-29 — v0.2.0 prior interpretation.
- 2026-11-29 — v0.3.0 clarifies three phase manifests, one sequential call log and three asynchronous OTS commitments.

- 2026-11-29 — v0.4.0 adopted by LAEV, scope-limited; deferred specifications remain open.
- 2026-11-29 — v0.5.0 clarifies mandatory communication closure on any disconnect and NOT_REACHED handling for stages that did not occur.

---
