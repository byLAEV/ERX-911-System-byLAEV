# ERX-WP-0.8-ADR-TECHNICAL-REVIEW-001

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Status | TECHNICAL REVIEW — RECOMMENDATIONS ONLY / LAEV DECISIONS PENDING |
| Work package | WP-0.8 — Architecture Decision Register |
| Date | 2026-11-29 |
| Authority | LAEV |
| Branch | wp-0.8-architecture-decisions |

## 1. Purpose

Record a bounded engineering review of ADR-001 through ADR-008 v0.3.0. This review identifies coherent implementation directions and unresolved decision variables. It does not adopt any ADR on LAEV's behalf. All eight ADR statuses remain PENDING until LAEV approves or rejects the exact alternatives and the register is updated.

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

| ADR | Review finding | Recommended direction for LAEV's consideration | Decision still required |
|---|---|---|---|
| ADR-001 — Call UTXO lifecycle | Three-stage model is consistent across the source set and clarification. | Adopt the three defined call stages; keep intermediate events in the call log; specify exact predecessor/successor transaction envelope in the later implementation specification. | Formal adoption of transition semantics and treatment of incomplete/aborted calls. |
| ADR-002 — Agent availability | Correctly separated from call lifecycle. | Adopt explicit ONLINE/OFFLINE after call closure, gated by institutional readiness; one availability output consumed once on assignment. | State vocabulary, expiry/lease, revocation and recovery details. |
| ADR-003 — Manifests, log and OTS | Three manifests and one ordered call log preserve the three-phase model. | Adopt three phase manifests; keep canonicalization, digest, signature and OTS worker contracts as explicit later decisions. | Exact schema, canonical JSON profile, hash/signature envelope, outbox/retry policy. |
| ADR-004 — Institutional identity | Endpoint, region, operator, workstation and protocol authority are separate trust claims. | Use institution-managed trust roots and signed source events; do not select a cryptographic algorithm or certificate format before institutional interoperability review. | Trust-anchor governance, credential profile, revocation, key custody and event-time validation. |
| ADR-005 — Regional/inter-center transfer | Transfer acceptance is a real telecom event; ambiguous acknowledgement risks dual ownership. | Initial demonstrator should remain within one institutional authority domain. Defer cross-center federation until mutual authentication, destination acceptance, origin relinquishment, timeout and partition handling are specified. | Single-use transfer capability vs institution-controlled coordinator; cross-center finality and fallback. |
| ADR-006 — Atomicity and recovery | Atomic local spend and append-only log are necessary but not enough for anti-rollback recovery. | Keep consumption, successor creation, event, idempotency result and outbox in one authoritative transaction. Require restore quarantine and reconciliation against a trusted monotonic checkpoint before writes resume. | Production store, replication, checkpoint authority, RPO/RTO, backup and retention. |
| ADR-007 — Independent verifier | UTXO, identity, log and OTS are independent verification dimensions. | Build a standalone verifier that reports VALID, INVALID, INCOMPLETE, UNVERIFIABLE and NOT_APPLICABLE separately; OTS pending must not invalidate a call. | Evidence-bundle format, trust-root distribution, supported schema versions and report contract. |
| ADR-008 — Consensus boundary | The initial single-institution prototype does not need distributed consensus to demonstrate single-use state. | Keep the initial demonstrator under one institution-controlled transactional authority. Defer any consensus protocol until the topology requires it and ADR-005 is settled. | Explicit single-institution scope adoption and conditions for later federation. |

## 4. Decisions that cannot be made by implementation

The following require LAEV's explicit selection/approval and must not be silently inferred from code or passing tests:
- Formal adoption/rejection of each ADR's alternatives.
- Whether incomplete/aborted calls receive a defined closure record or remain an incomplete evidence case, while preserving the exactly-three-stage rule for completed calls.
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
| Eight decision candidates mapped one-to-one to ADRs | ADR-001..008 v0.3.0 | RECORDED |
| Decision register synchronized | `registers/decision-register.csv` | RECORDED — verify against final branch head |
| Three call UTXOs / three OTS model consistent | ADRs + clarification + errata | RECORDED |
| Availability lifecycle separate | ADR-002 and clarification | RECORDED |
| Alternatives and rationale documented | Eight ADR drafts | RECORDED |
| Formal LAEV decisions | No explicit approval/rejection record for each ADR in this work package | PENDING |
| WP-0.8 acceptance and closeout evidence | Not issued | PENDING |
| CI and PR checks on final head | Current branch checks must be refreshed after last commit | PENDING |

## 7. Recommendation

Do not merge or mark WP-0.8 complete yet. The document and requirement baseline is prepared, but activity 0.8.6 remains open. The next required input is LAEV's explicit decision for ADR-001 through ADR-008. After those decisions are recorded, synchronize the register, run the final traceability/consistency gate, and prepare the WP-0.8 acceptance record. Phase 0 WP-0.9 through WP-0.12 and formal Phase 0 closure remain separate dependencies.

## 8. Limitations

This is an internal technical review, not an independent external audit, legal opinion, institutional approval, safety certification, OTS verification or production readiness statement.

---
End of review.
