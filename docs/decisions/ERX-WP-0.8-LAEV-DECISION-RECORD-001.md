# ERX-WP-0.8-LAEV-DECISION-RECORD-001

| Field | Value |
|---|---|
| Version | 0.4.0 |
| Status | EIGHT ADR DIRECTIONS ADOPTED — WP-0.8 CLOSEOUT PENDING |
| Work package | WP-0.8 |
| Authority | LAEV |
| Date | 2026-11-29 |

## Purpose

Record LAEV's authorization, on 2026-11-29, to adopt the eight recommended ADR directions on a scope-limited basis. The exact adopted ADR versions and content identifiers are recorded below; ADR-001 and ADR-003 were clarified to implement LAEV's subsequent early-disconnect instruction. Deferred implementation profiles remain open. LAEV's clarification resolves the incomplete-call closure rule: any device-to-center disconnect triggers UTXO-03/OTS-03; earlier phases that did not occur are marked NOT_REACHED.

## Adopted decision package

| ADR | Adopted direction | Scope boundary / deferred detail |
|---|---|---|
| ADR-001 — Call lifecycle | Adopt exactly three call-stage UTXOs: incoming/authorized transfer; operator initial protocol completed; conversation closure. Treat successful transfer acceptance as an event in phase 1, not a fourth output. Any subsequent communication disconnect triggers UTXO-03/OTS-03, including an early disconnect; uncompleted prior phases are NOT_REACHED. | See ADR v0.4.0 for deferred details; no production or institutional deployment approval. |
| ADR-002 — Availability | Adopt a separate agent-availability UTXO lifecycle. Issue only after operator selects ONLINE and the institution confirms readiness; consume once on assignment. | See ADR v0.4.0 for deferred details; no production or institutional deployment approval. |
| ADR-003 — Manifests and OTS | Adopt three phase JSON manifests, one append-only call log, and exactly three phase commitments. Keep OTS asynchronous and outside emergency path. Defer exact schema, canonicalization and signature profile to Phase 2 decisions. | See ADR v0.4.0 for deferred details; no production or institutional deployment approval. |
| ADR-004 — Identity and trust | Require institution-managed trust anchors and signed endpoint, destination, operator and workstation events. Do not freeze a specific algorithm or certificate profile until institutional interoperability review. | See ADR v0.4.0 for deferred details; no production or institutional deployment approval. |
| ADR-005 — Transfer | Limit initial demonstrator to one institutional authority domain. Defer inter-center federation until mutual authentication, destination acceptance, origin relinquishment, timeout, partition and reconciliation are formally specified. | See ADR v0.4.0 for deferred details; no production or institutional deployment approval. |
| ADR-006 — Atomicity and recovery | Require atomic spend/create/history/idempotency/outbox, append-only logs, and quarantine/reconciliation after stale restore. Leave production database, replication, checkpoint authority and RPO/RTO open for later design. | See ADR v0.4.0 for deferred details; no production or institutional deployment approval. |
| ADR-007 — Verification | Require an independently executable verifier with separate results for UTXO, identity, log integrity and OTS. OTS pending must report INCOMPLETE, not INVALID. | See ADR v0.4.0 for deferred details; no production or institutional deployment approval. |
| ADR-008 — Consensus boundary | Adopt local institutional transaction authority for the first demonstrator; do not introduce distributed consensus or a blockchain of its own without a demonstrated multi-center need. | See ADR v0.4.0 for deferred details; no production or institutional deployment approval. |

## Cross-cutting unresolved item

**Resolved by LAEV clarification — 2026-11-29:** The three-stage format does not change. The device-to-center communication disconnect is the closure event and always triggers UTXO-03 and its OTS-03 closure evidence, even if the call disconnects at the beginning. Earlier phases that did not occur are marked NOT_REACHED in the closure record; their UTXOs/OTS are not fabricated. Thus the final closure UTXO exists for every disconnected call, while the evidence truthfully identifies which preceding phases actually happened.

## Approval record

| ADR | LAEV decision | Exact approved version / blob | Date | Evidence |
|---|---|---|---|---|
| ADR-001 | APPROVED — SCOPE-LIMITED | v0.5.0 / cfd128fa7a6a14af6404f07d20a59bdcf1afb9b5 | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-002 | APPROVED — SCOPE-LIMITED | v0.4.0 / 821c0301ba8b43a988b1cc25ea5d3e14e706336b | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-003 | APPROVED — SCOPE-LIMITED | v0.5.0 / f16eb2d1121fab4dec24205022c89ddb9cf29ded | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-004 | APPROVED — SCOPE-LIMITED | v0.4.0 / 5128785a71b5ad0a520ae369ca2d1d1a8227d4b7 | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-005 | APPROVED — SCOPE-LIMITED | v0.4.0 / 12b3bade58a8e6562860bf6c76bb48eb6b4795f0 | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-006 | APPROVED — SCOPE-LIMITED | v0.4.0 / 69f952bce3af14f7ac616dd693547e7e37b0ff18 | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-007 | APPROVED — SCOPE-LIMITED | v0.4.0 / 0f77c337175b1424420b2d2c3709606831acf54e | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |
| ADR-008 | APPROVED — SCOPE-LIMITED | v0.4.0 / b9116641af0a76e5a437060f8e1c7bf12a335bbc | 2026-11-29 | LAEV authorization in project conversation; ADR v0.4.0 commit |

## Closeout rule

WP-0.8 cannot be marked COMPLETED / ACCEPTED until the eight decisions are explicitly recorded, the ADR files and decision register are synchronized to the exact approved versions, the technical review and traceability checks pass, and the WP-0.8 acceptance/closeout evidence is published.

No PR merge, Phase 0 closure, Phase 1 authorization, production implementation, OTS integration, or institutional deployment is implied by this record.
