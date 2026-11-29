# ERX-ADR-008 — Consensus scope and local UTXO authority for 911

| Field | Value |
|---|---|
| Version | 0.4.0 |
| Status | ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29 |
| Authority | LAEV |
| Date | 2026-11-29 |


## Formal decision
LAEV authorized adoption of the recommended direction for this ADR on 2026-11-29. This adoption approves the architectural direction and stated boundaries in this version; it does not approve deferred implementation profiles, production deployment, institutional certification or any detail explicitly left for a later work package.

## 1. Context
The initial 911 module must demonstrate the UTXO principle without requiring a new public blockchain or distributed consensus where an institution's authoritative transactional system can enforce atomic single-use transitions. Each call has three UTXO phases; operator availability is a separate UTXO lifecycle. OTS is asynchronous evidence anchoring, not consensus and not a call authorization mechanism.

## 2. Scope alternatives
1. **Single-institution initial module:** one institution-controlled ERX Core serializes UTXO spends and routing/assignment events using atomic local transactions. This is the simplest initial demonstrator and does not claim distributed consensus.
2. **Multi-center federation:** requires explicit membership, institutional mutual trust, transfer ownership, quorum/finality and partition rules before shared state is enabled.
3. **Defer consensus selection:** retain ERX-CONSENSUS-001 as proposal until deployment topology and ADR-005 transfer policy are approved.

## 3. Required boundary
- Local UTXO single-use validity is not conflated with network consensus.
- A center may not claim a transfer succeeded until its authorized destination acceptance is verified.
- Multi-center operation must prevent two centers from simultaneously claiming authoritative ownership.
- OTS anchoring does not provide consensus or authorization.
- Emergency fallback must remain available if ERX or inter-center coordination is unavailable.
- No production/institutional readiness is implied by a local simulator or passing unit tests.

## 4. Decision status
**ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29.** Initial single-institution scope is the recommended evaluation path, not an approved deployment decision. Multi-center consensus remains deferred until ADR-005 and the threat/fault model are approved.

## 5. Dependencies
ADR-001 UTXO state machine; ADR-005 transfer; ADR-006 recovery; ADR-007 verifier.

## 6. Sources
- ERX-ROADMAP-001 v1.0, sections 2, 3, 10 and 11.
- Respuesta técnica a las observaciones de ERX-ROADMAP-001.
- ERX-CONSENSUS-001 v0.1 (proposal only).
- LAEV clarification in this project conversation, 2026-11-29.

## 7. History
- 2026-11-29 — v0.1.0 initial.
- 2026-11-29 — v0.2.0 prior scope.
- 2026-11-29 — v0.3.0 separates three call UTXOs, availability UTXO and asynchronous OTS from distributed consensus.

- 2026-11-29 — v0.4.0 adopted by LAEV, scope-limited; deferred specifications remain open.

---
