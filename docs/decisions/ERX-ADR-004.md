# ERX-ADR-004 — Institutional endpoint and operator authentication, signatures and key lifecycle

| Field | Value |
|---|---|
| Version | 0.2.0 |
| Status | PENDING — AUTHENTICATION REQUIREMENTS CLARIFIED; CRYPTOGRAPHIC PROFILE NOT APPROVED |
| Authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
UTXO-01 must establish reception through a genuine, institution-authorized 911 receiving/routing endpoint. UTXO-02 must establish that an authorized agent answered and completed the required initial protocol. OTS timestamps evidence commitments but does not authenticate the institution, endpoint, operator, workstation, training or truth of a claim.

## 2. Decision problem
Define the trust chain and signed evidence that allows an independent verifier to distinguish:
- an authorized 911 institution and receiving endpoint;
- a call routed/received through that endpoint;
- an authorized operator assigned to the call;
- an authenticated operator workstation/session;
- an operator qualification/training status valid at the relevant time;
- an authorized closure event.

## 3. Required authentication layers
1. **Institution trust:** a configured institutional trust anchor identifies the 911 authority and the credential issuer(s) it recognizes.
2. **Endpoint trust:** the receiving endpoint presents a credential bound to the institution and endpoint identity. A signed routing/receipt record binds the call/session identifier to that endpoint and the relevant routing event.
3. **Operator trust:** the operator has a unique institutional identity and a credential/status record establishing authorization for the relevant role at the event time.
4. **Workstation/session trust:** the acceptance/protocol event is signed or otherwise authenticated by a trusted workstation/service identity and bound to the operator and call/session.
5. **Training/qualification evidence:** the institution's authorization record must assert the relevant qualification or protocol authorization and its validity interval. A self-declared name or signature alone does not prove training.
6. **Event integrity:** signatures bind canonical event bytes, call/session ID, event type, stage, issuer identity, event time and relevant predecessor/UTXO reference.

## 4. Alternatives
1. Ed25519 signatures with institution-managed trust roots and signed credentials/status records.
2. ECDSA P-256 signatures using institution PKI/X.509 and defined certificate profiles.
3. Algorithm-agile signed envelopes with versioned profiles and institution-selected trust anchors.

## 5. Evaluation criteria
- Compatible with institutional identity and security infrastructure.
- Precisely defined signed bytes and canonicalization.
- Secure key custody, rotation, revocation and compromise response.
- Historical validation using credential status at event time.
- Offline/local verification during connectivity loss where trust material is already available.
- OTS is not used as an identity or qualification authority.

## 6. Decision
**PENDING — cryptographic profile not approved.** The six authentication layers above are requirements for evaluating the alternatives. LAEV must approve the algorithm/profile, trust-anchor governance, credential format and revocation/status mechanism before implementation.

## 7. Rationale
The three UTXOs need trustworthy evidence of who/what performed each stage. UTXO-01 endpoint authenticity and UTXO-02 operator authenticity are different claims and must not be collapsed into one signature or inferred from OTS. Operator name spoken during the call is a protocol event, not a substitute for machine-verifiable institutional identity and qualification evidence.

## 8. Consequences and dependencies
- ADR-001 defines which transition events require authenticated signatures.
- ADR-003 defines canonical manifest bytes and signature/manifest linkage.
- ADR-005 defines trust and authorization for inter-center transfers.
- ADR-007 defines independent trust-root configuration and historical verification.
- Key compromise, credential expiry and revocation must not erase historical evidence; verification reports must distinguish valid-at-event-time, expired-now, revoked-before-event and status-unknown.

## 9. Sources
- ERX-WP-0.8-CLARIFICATION-001.
- ERX-ROADMAP-001, Phase 2.2.
- UTXO DE COMUNICACIÓN 911 byLAEV.
- ERX-DEC-CAND-004.

## 10. History
- 2026-11-29 — v0.1.0 initial draft.
- 2026-11-29 — v0.2.0 separated institutional endpoint, operator, workstation, training and event-authenticity claims; crypto profile remains pending.

---
