# ERX-ADR-005 — Authorized regional and inter-center call transfer

| Field | Value |
|---|---|
| Version | 0.4.0 |
| Status | ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29 |
| Authority | LAEV |
| Date | 2026-11-29 |


## Formal decision
LAEV authorized adoption of the recommended direction for this ADR on 2026-11-29. This adoption approves the architectural direction and stated boundaries in this version; it does not approve deferred implementation profiles, production deployment, institutional certification or any detail explicitly left for a later work package.

## 1. Context
UTXO-01 authorizes one incoming 911 request to be transferred through an institution-authorized route to a real, certified 911 operator/center in the appropriate region. Transfer is a real call-routing operation, not merely a database label. The incoming-call UTXO is consumed once when the authorized destination has successfully accepted the transfer. A failed attempt must not be represented as a completed transfer.

## 2. Required transfer sequence
1. Receive and uniquely identify the incoming request.
2. Determine the best available location/region and its confidence/provenance.
3. Resolve the destination against institution-authorized 911 centers/operators.
4. Initiate the telephone/network transfer through the institutional routing interface.
5. Receive authenticated destination acceptance/transfer result.
6. Atomically consume the incoming-call authorization and record the successful transfer result, preventing a second successful use.
7. If transfer fails or times out, retain an explicit failed/pending attempt and invoke institution-approved emergency fallback; retries must be idempotent and must not create parallel accepted calls.

## 3. Multi-center authority
Where the destination belongs to another center/institution, origin and destination must authenticate each other. A transfer capability is unique, scoped to one CALL_ID, destination, permitted action, nonce and validity window. Destination acceptance and origin relinquishment must be linked. The design must prevent two centers from both believing they are the authoritative handler.

## 4. Required invariants
- No destination outside the institutional trust/routing policy receives an ERX-authorized transfer.
- One incoming-call authorization results in at most one successful authorized transfer.
- Duplicate callbacks, retries or delayed acknowledgements cannot create a second accepted call.
- Network partition cannot silently create two authoritative owners.
- Transfer and OTS anchoring are independent; OTS confirmation is never required to route/transfer.
- Institutional emergency fallback remains available when ERX coordination fails.
- Transfers and handoffs are recorded in the call's append-only event log; they do not create a fourth call-stage UTXO.

## 5. Alternatives
- Origin-issued single-use transfer capability with authenticated destination acknowledgement.
- Institution-controlled routing/coordination service serializing ownership.
- Federated protocol with explicit membership, quorum and partition behavior.

## 6. Decision status
**ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29.** The transfer sequence and invariants are clarified. The cross-institution authority mechanism, handoff finality, timeout/retry behavior and partition policy need approval before multi-center operation.

## 7. Dependencies
ADR-001 defines UTXO-01; ADR-004 defines endpoint/center trust; ADR-006 defines idempotency and recovery; ADR-008 defines whether consensus is needed for multi-center coordination.

## 8. Sources
- UTXO-911-001 v1.0, section 2.
- ERX-ROADMAP-001 v1.0, Phases 1, 3 and 8.
- Respuesta técnica a las observaciones de ERX-ROADMAP-001.
- LAEV clarification in this project conversation, 2026-11-29.

## 9. History
- 2026-11-29 — v0.1.0 initial.
- 2026-11-29 — v0.2.0 prior transfer model.
- 2026-11-29 — v0.3.0 clarifies successful authorized destination acceptance as the UTXO-01 consumption boundary.

- 2026-11-29 — v0.4.0 adopted by LAEV, scope-limited; deferred specifications remain open.

---
