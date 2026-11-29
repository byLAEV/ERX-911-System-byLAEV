# ERX-INVARIANTS-001 — Normative Safety and Consistency Invariants

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Status | FOUNDATION SPECIFICATION — DRAFT / LAEV APPROVAL PENDING |
| Phase | 1 |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

An implementation conforming to this proposed model MUST preserve the following invariants.

| ID | Invariant | Verification condition |
|---|---|---|
| INV-001 | Exactly three call-stage UTXOs per admitted call | call-stage outputs are UTXO-01, UTXO-02, UTXO-03 only |
| INV-002 | Exactly three phase OTS commitments per completed call | one manifest commitment per phase; retries do not create new phase commitments |
| INV-003 | Separate agent lifecycle | availability outputs use AGENT_ID and are not counted as call UTXOs |
| INV-004 | Single consumption | conditional spend affects exactly one unspent outpoint |
| INV-005 | Atomic transition | consume/create/history/idempotency/outbox commit or rollback together |
| INV-006 | Correct predecessor | CALL_ID, SESSION_ID, stage, type and predecessor all match |
| INV-007 | Authorized issuer | no valid transition without an authorized institutional actor |
| INV-008 | Idempotency | same idempotency key + same canonical request returns same result; changed request is rejected |
| INV-009 | Immutable history | spent outputs and prior events remain available for audit |
| INV-010 | Append-only call log | sequence and predecessor/hash linkage cannot be rewritten |
| INV-011 | Terminal closure | closed communication cannot return to active state |
| INV-012 | Correction without rewrite | corrections are linked new records; sealed source records remain unchanged |
| INV-013 | Transfer uniqueness | one incoming authorization can yield at most one successful accepted transfer |
| INV-014 | No false transfer success | pending/failed/unknown acknowledgement is not represented as accepted |
| INV-015 | Single agent assignment | one availability output can be consumed for only one assignment |
| INV-016 | No automatic availability | UTXO-03 never issues an availability output by itself |
| INV-017 | Readiness-gated availability | ONLINE plus institutional readiness is required |
| INV-018 | OTS non-interference | OTS outage, delay or pending status never blocks call handling, dialogue, dispatch or closure |
| INV-019 | Evidence/identity separation | OTS does not authenticate endpoint, operator, training or truth of content |
| INV-020 | Privacy minimization | public manifests expose commitments/references, not raw caller identity, exact location, medical data, audio or transcript |
| INV-021 | Safe recovery | stale restore cannot resurrect spent call or agent outputs |
| INV-022 | Provenance | every state transition links to actor, authority, source event and time evidence |
| INV-023 | Institutional boundary | a local atomic transaction is not represented as cross-center consensus |
| INV-024 | Emergency fallback | ERX failure or routing uncertainty preserves institution-native 911 fallback |
| INV-025 | Separate case closure | call communication closure is not equivalent to CAD/incident resolution |
| INV-026 | No caller-side dependency | caller needs no ERX installation, account, key or protocol action |

## Approval

These invariants are a proposed Phase 1 baseline derived from ERX-PROT-001 v1.1, ERX-ATLAS-001 v1.1, UTXO-911-001 v1.0, ERX-ROADMAP-001 v1.0 and LAEV's explicit call-flow clarification. They are not approved until LAEV approves this exact version. No production or institutional certification is implied.
