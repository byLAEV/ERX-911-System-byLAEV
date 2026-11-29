# WP-0.8 — Conformance correction and closeout evidence

**Status:** IMPLEMENTATION CORRECTION SUBMITTED — ACCEPTANCE PENDING  
**Branch:** `wp-0.8-conformance-closeout`  
**Baseline:** WP-0.8 architecture decisions adopted by LAEV, scope-limited, 2026-11-29.

## Controlling invariants

- Three call UTXO stage types; UTXO-02 exists only when the authorized operator actually completes the initial protocol.
- Three OTS phase commitments are always represented. OTS-02 records either COMPLETED or NOT_REACHED.
- Every device-to-center disconnect creates terminal UTXO-03 and OTS-03, including before operator answer.
- A NOT_REACHED phase never fabricates a UTXO-02.
- OTS remains asynchronous and does not block emergency call handling.
- Operator availability remains a separate lifecycle and is not a fourth call UTXO.

## Correction made in this branch

The prototype's previous close_call implementation required a phase-02 outpoint unconditionally. This contradicted the adopted early-disconnect rule.

The corrected implementation:
1. Consumes UTXO-02 when it exists.
2. When phase 02 was never reached, records OTS-02 with state NOT_REACHED and creates no UTXO-02.
3. Creates UTXO-03 and OTS-03 for the communication disconnect.
4. Rejects a fabricated phase-02 outpoint on early closure.
5. Keeps the close event and OTS outbox writes in the same SQLite transaction.

## Validation added

- Early disconnect after authorized transfer but before operator answer.
- Exactly two call UTXOs in that path (phase 01 and terminal phase 03), with three OTS phase records.
- Explicit NOT_REACHED in OTS-02 and closure manifest.
- Rejection of fabricated phase-02 outpoint.
- Normal closure after protocol completion still consumes phase 02 and emits phase 03.
- Existing double-spend, replay, concurrency, persistence and availability tests retained.

## Acceptance gate — not self-certified

WP-0.8 remains unaccepted until GitHub Actions passes on the final PR head, all eight ADRs and the decision register are verified against the controlling clarification, and the final traceability report is reviewed. This prototype uses an SQLite single-authority model and boolean authorization stubs; it does not establish production-grade distributed consensus, institutional identity, cryptographic credential verification, or a live OpenTimestamps submission.

## Deferred scope

Production cryptographic profiles, institutional credential integration, external OTS submission/verification, telecom/CAD interoperability, deployment certification and distributed multi-authority consensus remain outside this WP-0.8 prototype acceptance.
