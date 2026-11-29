# ERX-WP-0.8-ADR-TECHNICAL-REVIEW-001

| Field | Value |
|---|---|
| Version | 0.4.0 |
| Status | TECHNICAL REVIEW — EIGHT ADR DIRECTIONS ADOPTED; CLOSEOUT GATES PENDING |
| Work package | WP-0.8 — Architecture Decision Register |
| Date | 2026-11-29 |
| Authority | LAEV |
| Branch | wp-0.8-architecture-decisions |

## 1. Purpose

Record a bounded engineering review of ADR-001 through ADR-008. LAEV adopted the recommended directions on 2026-11-29; ADRs and decision register are now v0.4.0 / ADOPTED_SCOPE_LIMITED. This review retains deferred technical decisions and incorporates LAEV's clarification that every device-to-center disconnect triggers UTXO-03/OTS-03, while unoccurred earlier stages are marked NOT_REACHED; OTS-02 timestamps the phase-02 NOT_REACHED manifest to preserve the three OTS commitments, without creating a false UTXO-02.

## 2. Controlling requirements

The review preserves the controlling sources: UTXO-911-001 v1.0, ERX-PROT-001 v1.1, ERX-ATLAS-001 v1.1, ERX-ROADMAP-001 v1.0, the technical response to roadmap observations, and ERX-WP-0.8-CLARIFICATION-001 v1.1.0.

- Exactly three call UTXO stages: incoming request/authorized regional transfer; completed operator initial protocol; conversation closure.
- Exactly three phase evidence commitments: OTS-01, OTS-02 and OTS-03.
- Agent availability is a separate UTXO lifecycle, never a fourth call UTXO.
- Call dialogue, declaration, location updates and dispatch references remain in the ordered call log.
- OTS is asynchronous and must not gate emergency response.
- Institutional endpoint/operator authentication is distinct from OTS timestamping.
- Local atomicity is not distributed consensus; multi-center transfer requires a separately approved authority/handoff model.
- The caller does not need an ERX app, account, key or cryptographic action.

## 3. Technical review and recommended direction

| ADR | Review finding | Adopted direction (scope-limited) | Decision still required |
|---|---|---|---|
| ADR-001 — Call UTXO lifecycle | Three-stage model is consistent across the source set and clarification. | Adopt the three defined call stages; keep intermediate events in the call log; specify exact predecessor/successor transaction envelope in the later implementation specification. | Disconnect closure rule resolved by LAEV: any disconnect triggers UTXO-03/OTS-03; unoccurred stages are NOT_REACHED. OTS-02 timestamps either COMPLETED or NOT_REACHED phase-02 evidence; UTXO-02 only exists on actual protocol completion. Transaction envelope deferred. |
| ADR-002 — Agent availability | Correctly separated from call lifecycle. | Adopt explicit ONLINE/OFFLINE after call closure, gated by institutional readiness; one availability output consumed once on assignment. | State vocabulary, expiry/lease, revocation and recovery details deferred. |
| ADR-003 — Manifests, log and OTS | Three manifests and one ordered call log preserve the three-phase model. | Adopt three phase manifests; keep canonicalization, digest, signature and OTS worker contracts as explicit later decisions. | Exact schema, canonical JSON profile, hash/signature envelope, outbox/retry policy deferred. |
| ADR-004 — Institutional identity | Endpoint, region, operator, workstation and protocol authority are separate trust claims. | Use institution-managed trust roots and signed source events; do not select a cryptographic algorithm or certificate format before institutional interoperability review. | Trust-anchor governance, credential profile, revocation, key custody and event-time validation deferred. |
| ADR-005 — Regional/inter-center transfer | Transfer acceptance is a real telecom event; ambiguous acknowledgement risks dual ownership. | Initial demonstrator should remain within one institutional authority domain. Defer cross-center federation until mutual authentication, destination acceptance, origin relinquishment, timeout and partition handling are specified. | Cross-center authority, finality and fallback deferred; initial demonstrator remains single authority domain. |
| ADR-006 — Atomicity and recovery | Atomic local spend and append-only log are necessary but not enough for anti-rollback recovery. | Keep consumption, successor creation, event, idempotency result and outbox in one authoritative transaction. Require restore quarantine and reconciliation against a trusted monotonic checkpoint before writes resume. | Production store, replication, checkpoint authority, RPO/RTO, backup and retention deferred. |
| ADR-007 — Independent verifier | UTXO, identity, log and OTS are independent verification dimensions. | Build a standalone verifier that reports VALID, INVALID, INCOMPLETE, UNVERIFIABLE and NOT_APPLICABLE separately; OTS pending must not invalidate a call. | Evidence-bundle format, trust-root distribution, supported schema versions and report contract deferred. |
| ADR-008 — Consensus boundary | The initial single-institution prototype does not need distributed consensus to demonstrate single-use state. | Keep the initial demonstrator under one institution-controlled transactional authority. Defer any consensus protocol until the topology requires it and ADR-005 is settled. | Multi-center consensus conditions remain deferred. |

## 4. Decisions that cannot be made by implementation

The following remain deferred or unresolved and must not be silently inferred from the adopted architectural directions, code or passing tests:
- Institutional trust-root and credential governance.
- The exact inter-center ownership/handoff model.
- Production persistence and anti-rollback authority.
- Canonical serialization, digest and signature profile.
- The verifier's supported evidence-bundle contract.

## 5. Scope and sequencing control

WP-0.8 belongs to Phase 0. Its deliverable is a controlled, traceable ADR register. Phase 0 workplan explicitly excludes execution of the Phase 1 Foundation Package, operational UTXO implementation, OTS integration/submission, 911 interoperability, certification and deployment. The five Foundation Package documents must therefore be authored and executed only after the Phase 0 closeout and explicit Phase 1 authorization.

The existing UTXO prototype on branch `wp-0.8-bitcoin-utxo-adaptation` is a separate controlled implementation artifact. Its successful tests demonstrate only the tested local prototype behavior; they do not approve the ADRs or authorize operational use.

## 6. WP-0.8 completion checklist

| Requirement | Current evidence | Status |
|---|---|---|
| Eight decision candidates mapped one-to-one to ADRs | ADR-001..008 v0.4.0 | RECORDED |
| Decision register synchronized | `registers/decision-register.csv` v0.4.0 | RECORDED — final-head verification pending |
| Three call UTXOs / three OTS model consistent | ADRs + clarification + errata | RECORDED |
| Availability lifecycle separate | ADR-002 and clarification | RECORDED |
| Alternatives and rationale documented | Eight ADR drafts | RECORDED |
| Formal LAEV decisions | Decision record v0.2.0 + eight ADR v0.4.0 approvals | ADOPTED — SCOPE-LIMITED |
| Incomplete/aborted-call policy | Not selected by LAEV in this authorization | OPEN — BLOCKS FINAL CLOSEOUT |
| CI and PR checks on final head | Current branch checks must be refreshed after last commit | PENDING |

## 7. Recommendation

The eight ADR directions are now formally adopted on a scope-limited basis. Do not mark WP-0.8 complete yet: the incomplete/aborted-call policy remains unresolved, final traceability/consistency and CI checks must be completed on the final branch head, and acceptance/closeout evidence has not been issued. WP-0.9 through WP-0.12 and formal Phase 0 closure remain separate dependencies.

## 8. Limitations

This is an internal technical review, not an independent external audit, legal opinion, institutional approval, safety certification, OTS verification or production readiness statement.

---
End of review.
