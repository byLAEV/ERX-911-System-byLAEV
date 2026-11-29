# ERX-WP-0.8-CLARIFICATION-001 — UTXO Purpose and OTS Evidence Boundary

| Field | Value |
|---|---|
| Version | 1.0.0 |
| Status | DESIGN CLARIFICATION — LAEV REQUIREMENT |
| Date | 2026-11-29 |
| Scope | ERX-911 / WP-0.8 |

## 1. Governing purpose

The ERX-911 UTXO mechanism exists to establish that a 911 call follows the expected, authorized operational sequence. It is not a payment mechanism and OTS is not an emergency-call authorization mechanism.

The three call UTXO stages have exactly these purposes:

1. **UTXO-01 — Authorized 911 reception:** establish that the call entered through a genuine, institution-authorized 911 receiving/routing infrastructure rather than a false or unauthorized redirection. This claim must be supported by verifiable institutional endpoint and routing credentials/evidence, not by a caller-supplied number or OTS alone. The receipt/waiting manifest is committed to OTS-01.
2. **UTXO-02 — Operator protocol compliance:** establish that an authorized 911 agent/operator answered and performed the required initial protocol, including identifying themselves by name and beginning the caller's declaration/intake according to the institution's procedure. The event must be attributable to the operator and authenticated workstation/institution. Its manifest commitment is OTS-02.
3. **UTXO-03 — Conversation closure:** establish that the conversation between the 911 agent and caller has ended and that the call record has been closed. Its final manifest commitment is OTS-03.

The dialogue and completion of the operator's required screen inputs occur within the active communication stage and are represented in the call's evidence history. They do not create a fourth call UTXO.

## 2. Strict division of responsibilities

**UTXO is the operational state-control mechanism.** It validates authorized transitions and enforces one-time consumption so that a reception authorization, operator acceptance/protocol stage, or closure cannot be replayed or spent twice.

**OpenTimestamps is the subsequent evidence seal.** After the corresponding UTXO sequence/event has been established, the JSON manifest commitment is submitted for timestamp anchoring. OTS provides independently verifiable evidence of the commitment's existence by the anchored time and supports later integrity verification. OTS does not itself prove the truth of the manifest's claims or the institutional identity of its issuer; those require authenticated source records, signatures and credentials.

## 3. Non-interference invariant

OTS is never in the emergency call's authorization, routing, answering, dialogue, dispatch or closure critical path. OTS submission, confirmation, retry, delayed anchoring or unavailability must never delay, block, reject, disconnect or deprioritize an emergency call.

The operational sequence proceeds under the institution's authorized procedure. Evidence is preserved locally and OTS anchoring occurs asynchronously. A pending OTS proof is an evidence status, not a call state and not a reason to hold the caller.

## 4. Scope separation: call versus operator availability

The three UTXOs describe the call's communication sequence. Operator availability is a separate operational lifecycle. After UTXO-03 closes the conversation, the system may issue a fresh AVAILABLE state only when the operator is actually authorized and ready to receive another call. BUSY, PAUSED, signed-out, unavailable or unknown must not be represented as AVAILABLE. This availability state is not a fourth UTXO in the call sequence.

## 5. Required verification boundaries

- A genuine 911 endpoint/routing claim requires institution-authorized endpoint identity and verifiable routing evidence.
- Operator protocol compliance requires authenticated operator identity, authorization/training records and evidence of the required protocol events.
- Closure requires a unique call/session reference and an authorized terminal event.
- UTXO transition validity, digital-signature validity and OTS timestamp verification are separate checks and must be reported separately.
- OTS seals commitments to protected manifests; raw caller identity, exact location, medical information, audio and transcript must not be exposed in public timestamp metadata.
- Corrections are new linked records; a closed call is not reopened by overwriting its history.

## 6. Acceptance requirement for WP-0.8

All ADRs, schemas, tests and implementation work must preserve this exact division: three UTXOs for the three call purposes; OTS as asynchronous post-sequence evidence; operator availability separate from call UTXOs; no OTS dependency in emergency handling. Any alternative that contradicts these rules requires explicit LAEV approval and cannot be adopted silently.

---
End of clarification.
