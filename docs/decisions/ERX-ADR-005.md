# ERX-ADR-005 — Authorized inter-center call transfer and coordination

| Field | Value |
|---|---|
| Version | 0.2.0 |
| Status | PENDING — TRANSFER INVARIANTS CLARIFIED; COORDINATION MODEL NOT APPROVED |
| Authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
The call lifecycle has exactly three UTXO purposes: authorized 911 reception, authorized operator/initial protocol and conversation closure. If an institution transfers or reroutes an active call to another authorized center, the system must preserve one authoritative active communication and prevent two centers from independently accepting or closing the same call as if each owned a separate original call.

A transfer is not an extra call UTXO purpose. It is an authenticated, auditable event/authorization within the existing call lifecycle, unless LAEV later approves a different model.

## 2. Decision problem
Define who can authorize transfer, how the receiving center accepts it, how the origin center relinquishes authority, and how duplicate acceptance, split-brain, replay and network partition are handled without interrupting emergency response.

## 3. Alternatives
1. **Origin-authorized one-time transfer capability:** origin institution signs a unique capability bound to call/session, receiving institution, scope, nonce and expiry; receiving center consumes it once and returns authenticated acceptance.
2. **Shared coordination service:** a trusted service serializes ownership/transfer state between centers.
3. **Federated authority protocol:** centers exchange signed transfer proposals and acknowledgments under an explicitly approved conflict-resolution and quorum policy.

## 4. Required invariants
- At most one institution is the authoritative owner of the active call state at any instant.
- A transfer authorization is unique, scoped to one call/session and consumable at most once.
- Receiving center identity and jurisdiction/authority are verified before transfer acceptance.
- Origin and receiving records are linked; transfer does not erase the original receipt, operator events or evidence.
- Retries are idempotent; duplicate transfer messages do not create a second active call.
- A communication/network partition must not result in two conflicting authoritative owners.
- Emergency continuity is maintained under institutionally approved fallback procedures even when ERX coordination is unavailable.
- Transfer does not depend on OTS confirmation. Transfer evidence may be timestamped asynchronously.

## 5. Alternatives evaluation
- Alternative 1 has explicit authority and single-use semantics but needs a safe origin authorization and defined fallback if origin is unreachable.
- Alternative 2 simplifies serialization but introduces a coordination service dependency and availability risk.
- Alternative 3 supports federation but requires a formal fault model, membership, quorum and finality rules.

## 6. Decision
**PENDING — coordination model not approved.** The invariants above are the evaluation baseline. The authorized transfer mechanism, ownership handoff point, partition behavior and emergency fallback require explicit LAEV decision and institutional policy.

## 7. Rationale
The purpose of UTXO is to prevent duplicate use of a call-stage authorization. Cross-center transfer is therefore a high-risk boundary: an incorrectly designed handoff can create two apparent active sessions. It must be represented as one controlled, authenticated transition rather than an informal copy of call data.

## 8. Consequences and dependencies
- ADR-001 defines transfer as an event within the three-stage call lifecycle.
- ADR-004 defines signatures and trust for both institutions.
- ADR-006 defines recovery and prevention of stale ownership resurrection.
- ADR-008 determines whether any distributed consensus is needed for multi-center coordination.
- Institutional jurisdiction, routing, mutual recognition and fallback procedures must be documented before multi-center operation.

## 9. Sources
- ERX-ROADMAP-001, Phase 1.4 and integration requirements.
- ERX-WP-0.8-CLARIFICATION-001.
- ERX-DEC-CAND-005.
- ERX-CONSENSUS-001 v0.1 remains a proposal, not an approved operational consensus.

## 10. History
- 2026-11-29 — v0.1.0 initial draft.
- 2026-11-29 — v0.2.0 clarified single authoritative owner, one-time transfer and OTS non-dependence; coordination decision remains pending.

---
