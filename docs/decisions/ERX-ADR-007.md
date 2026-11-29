# ERX-ADR-007 — Independent verification of three UTXO phases and three OTS proofs

| Field | Value |
|---|---|
| Version | 0.4.0 |
| Status | ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29 |
| Authority | LAEV |
| Date | 2026-11-29 |


## Formal decision
LAEV authorized adoption of the recommended direction for this ADR on 2026-11-29. This adoption approves the architectural direction and stated boundaries in this version; it does not approve deferred implementation profiles, production deployment, institutional certification or any detail explicitly left for a later work package.

## 1. Context
The verifier independently evaluates each call's three UTXO phase transitions, three phase manifests/OTS commitments, ordered call log, institutional endpoint/region, operator identity/protocol and closure. It separately verifies the operator availability UTXO lifecycle when included. OTS alone does not authenticate source identity or prove the factual correctness of the logs.

## 2. Independent verification dimensions
1. **UTXO-01 / transfer:** unique incoming request, authorized endpoint and regional destination, authenticated transfer acceptance, one-time consumption, no duplicate accepted transfer.
2. **UTXO-02 / protocol:** authenticated operator/workstation, required protocol version, ordered presentation/name/intake milestones and unique protocol-stage transition.
3. **UTXO-03 / closure:** same CALL_ID/SESSION_ID, terminal conversation event, final log commitment and unique closure.
4. **Call log:** sequence continuity, event uniqueness, authenticated actor/source, append-only linkage and consistency across all three manifests.
5. **OTS-01/02/03:** each proof validates against the exact canonical commitment for its phase. Missing or pending proof is not reported as cryptographically invalid.
6. **Institutional trust:** endpoint, regional routing, operator, workstation and qualification credentials evaluated at event time.
7. **Availability:** if provided, availability authorization is distinct from call UTXOs, consumed once on assignment and not resurrected after OFFLINE/consumption.
8. **Privacy:** report references protected source evidence without exposing raw caller data beyond the authorized scope.

## 3. Result semantics
- VALID: all checks required for the declared verification scope pass.
- INVALID: evidence contradicts an invariant or a required signature/state transition is invalid.
- INCOMPLETE: required event/proof has not yet arrived, including OTS pending.
- UNVERIFIABLE: trust material/schema/verification capability is unavailable.
- NOT_APPLICABLE: check is outside the declared scope.

Report every dimension independently with source references, verifier version and verification time. Do not classify the emergency call as invalid solely because OTS is pending or unavailable.

## 4. Alternatives
- Standalone verifier consuming a signed evidence bundle and institutional trust roots.
- Independent verifier service.
- Shared conformance specification with standalone verifier and optional service API.

## 5. Decision status
**ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29.** Validation dimensions and result vocabulary are clarified; deployment, trust-root distribution, supported schema/profile and evidence export remain undecided.

## 6. Dependencies
ADR-001 transition chain; ADR-003 manifests/log; ADR-004 trust; ADR-006 recovery; ADR-002 availability.

## 7. Sources
- UTXO-911-001 v1.0, sections 2–6.
- ERX-ROADMAP-001 v1.0, Phase 7.
- LAEV clarification in this project conversation, 2026-11-29.

## 8. History
- 2026-11-29 — v0.1.0 initial.
- 2026-11-29 — v0.2.0 prior verifier model.
- 2026-11-29 — v0.3.0 maps verifier checks to three call UTXO/OTS phases and separate availability.

- 2026-11-29 — v0.4.0 adopted by LAEV, scope-limited; deferred specifications remain open.

---
