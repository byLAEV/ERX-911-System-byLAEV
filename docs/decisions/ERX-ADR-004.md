# ERX-ADR-004 — Institutional endpoint, regional routing and operator authentication

| Field | Value |
|---|---|
| Version | 0.4.0 |
| Status | ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29 |
| Authority | LAEV |
| Date | 2026-11-29 |


## Formal decision
LAEV authorized adoption of the recommended direction for this ADR on 2026-11-29. This adoption approves the architectural direction and stated boundaries in this version; it does not approve deferred implementation profiles, production deployment, institutional certification or any detail explicitly left for a later work package.

## 1. Context
UTXO-01 must route a caller through genuine, institution-authorized 911 receiving infrastructure to an authorized operator/center in the caller's region. UTXO-02 records completion of the required initial protocol by the actual authorized operator. OTS timestamps commitments; it does not authenticate an endpoint, region, operator, workstation, qualification or spoken claim.

## 2. Required trust chain
1. **Institution:** institutional trust anchor identifies the legally/operationally responsible 911 authority and its credential issuer.
2. **Receiving endpoint:** credential binds the receiving/routing endpoint to that institution. Signed receipt/routing evidence binds the unique call request to the endpoint.
3. **Regional destination:** institution-controlled routing policy identifies an authorized region/center and the permitted operator pool. Location resolution status and provenance are recorded; uncertain location must not be falsely represented as precise.
4. **Transfer acceptance:** receiving destination authenticates the transfer and returns a unique acceptance/receipt bound to CALL_ID, destination, nonce and transfer attempt. UTXO-01 consumption occurs only on the defined successful authorized transfer/acceptance event.
5. **Operator:** institutional identity and current authorization bind the agent to the receiving center, role and call.
6. **Workstation/session:** authenticated workstation/session binds the operator's protocol events to CALL_ID and SESSION_ID.
7. **Training/protocol authority:** institution-maintained qualification/authorization record establishes which protocol version the operator was required to follow at event time. A spoken name or signature alone does not prove training or correct performance.
8. **Closure:** terminal event is attributable to the responsible operator or authorized system actor.

## 3. Alternatives
- Institution-managed trust roots and signed endpoint/operator credentials.
- Existing institutional PKI/certificate infrastructure with defined ERX credential profiles.
- Versioned, algorithm-agile signed envelopes mapped to institutional identity systems.

## 4. Mandatory evidence
Signatures/credentials must bind canonical event bytes, CALL_ID, SESSION_ID, event type, phase, issuer/actor, event time, protocol version where relevant, and predecessor/UTXO reference. Credential validity and revocation must be evaluated at event time and reported distinctly from current status.

## 5. Decision status
**ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29.** Trust layers are requirements. LAEV has not approved a specific algorithm, credential format, trust-anchor governance, revocation protocol or key custody profile.

## 6. Rationale
The system must prove the receiving endpoint and regional destination are authorized, and separately prove which operator handled the call and which protocol they were expected to perform. Neither caller ID nor OTS alone can establish these facts.

## 7. Dependencies
ADR-001 defines phase transitions; ADR-003 defines signed manifest/log references; ADR-005 governs inter-center transfer; ADR-007 defines verification results.

## 8. Sources
- UTXO-911-001 v1.0, sections 2–4.
- ERX-ROADMAP-001 v1.0, Phases 1, 2, 5 and 8.
- LAEV clarification in this project conversation, 2026-11-29.

## 9. History
- 2026-11-29 — v0.1.0 initial.
- 2026-11-29 — v0.2.0 prior trust model.
- 2026-11-29 — v0.3.0 adds explicit regional routing and transfer-acceptance trust boundary.

- 2026-11-29 — v0.4.0 adopted by LAEV, scope-limited; deferred specifications remain open.

---
