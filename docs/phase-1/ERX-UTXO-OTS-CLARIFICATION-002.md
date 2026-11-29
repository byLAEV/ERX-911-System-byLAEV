# ERX-UTXO-OTS-CLARIFICATION-002
## LAEV Normative Clarification — UTXO Authorization and OpenTimestamps Evidence

| Field | Value |
|---|---|
| Document ID | ERX-UTXO-OTS-CLARIFICATION-002 |
| Version | 1.0.0 |
| Status | LAEV-DIRECTED DESIGN CLARIFICATION — INCORPORATE INTO PHASE 1 |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Controlling distinction

A UTXO and an OpenTimestamps (OTS) record are not interchangeable.

- A UTXO is a single-use institutional authorization/state output. It enables or authorizes a defined transition.
- OTS records and cryptographically timestamps the evidence manifest describing what actually happened.
- A UTXO does not itself contain, narrate, or prove the truth of the event. OTS does not itself authorize, answer, route, or close a call.
- The existence or confirmation of an OTS timestamp must never delay emergency answering, dispatch, or institutional fallback.

## 2. Three call UTXOs

### UTXO-01 — Call ingress gate
UTXO-01 is the institutional gate through which the incoming call enters the ERX-controlled communication lifecycle. It authorizes/marks legitimate ingress into the call workflow. It is not the call's evidence record.

### UTXO-02 — Operator-attention authorization
UTXO-02 is not a record of the contact attempt and is not a container for the call transcript. It enables the operator-attention stage when the operator answers, identifies/presents herself, and performs the institutional initial protocol. The corresponding OTS manifest records the actual operator identity/credentials, presentation, protocol events and relevant timestamps. No operator identity or protocol may be invented.

### UTXO-03 — Communication closure
UTXO-03 is the terminal call/communication output. It is consumed to close the communication lifecycle. It is required whether the communication ends after operator attention or is interrupted before the operator answers. Early closure must not require UTXO-02 to have existed.

## 3. Three OTS evidence stages

- **OTS-01 — Ingress evidence:** records that a call entered, its available origin/location, receipt time and other institutionally authorized metadata. It is created and submitted independently of whether an operator later answers.
- **OTS-02 — Operator/protocol evidence:** records the actual operator response, presentation/identification and initial protocol when those events occur. It is not a prerequisite for OTS-01 or early closure.
- **OTS-03 — Closure evidence:** records the terminal communication outcome and links the available prior evidence manifests and relevant call identifiers.

An OTS manifest may truthfully record an incomplete or absent later stage. In particular, a call that disconnects before operator answer has OTS-01 and OTS-03; OTS-02 is NOT_REACHED / absent as an operator-attention event. The system must not fabricate an operator response.

## 4. Early-disconnect path

If the caller disconnects, the call is cut, or the communication otherwise terminates before the operator answers, presents herself and performs the initial protocol:

1. Preserve OTS-01 ingress evidence (call entered, origin/location as available, receipt time and authorized metadata).
2. Do not issue operator-attention evidence or claim that UTXO-02 was activated.
3. Execute the terminal closure transition using UTXO-03.
4. Create OTS-03 closure evidence linked to OTS-01 and the same CALL_ID/SESSION_ID.
5. Record the operator stage as NOT_REACHED, not as a failed or completed human protocol.
6. Do not wait for OTS confirmation before the institution handles or terminates the live call.

The exact transaction input consumed by the early-closure transition must be the one current unspent call output under the approved state machine; the implementation must enforce one terminal UTXO-03 per CALL_ID and reject replay/duplicate closure.

## 5. Disposition of prior conflict SC-01

SC-01 arose from incorrectly treating UTXO-02 as the contact-attempt evidence record. Under this clarification, the apparent conflict is resolved at the semantic level:
- UTXO-02 is an authorization for operator attention, not a no-answer outcome record.
- No-answer and early disconnect are represented in OTS evidence and the terminal UTXO-03 path, without inventing an operator or creating a false operator-attention authorization.

The earlier source passages must remain traceable as historical wording, but the implementation and Phase 1 specifications must use this clarified separation. This clarification does not silently rewrite the original source PDFs.

## 6. Required implementation and verification consequences

- Separate UTXO authorization transitions from OTS evidence-manifest creation/submission.
- OTS-01 must be generated for every valid ingress even if no operator answers.
- OTS-02 is generated only for actual operator presentation/initial-protocol events.
- Early closure must consume the current call output and create exactly one UTXO-03, without requiring UTXO-02.
- UTXO-03 and OTS-03 must be idempotent per CALL_ID; duplicate close requests must not create additional terminal outputs.
- OTS submission/confirmation failure must not block live emergency handling; preserve retryable evidence-outbox state.
- Test: disconnect before operator answer; verify OTS-01 and OTS-03, UTXO-03 exactly once, OTS-02 NOT_REACHED, no fabricated operator identity, and no orphan output.
- Test: operator answers and performs initial protocol; verify UTXO-02 enables that stage, OTS-02 records it, and later closure consumes the current call output into UTXO-03 with OTS-03.

## 7. Acceptance boundary

This is a controlling LAEV design clarification for Phase 1 specification alignment. It does not by itself prove implementation correctness, pass tests, certify production security, or authorize live 911 deployment.

---
End of ERX-UTXO-OTS-CLARIFICATION-002.
