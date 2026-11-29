# WP-0.8 — Ingress and disconnect conformance addendum

**Status:** CORRECTION IN REVIEW  
**Baseline:** WP-0.8 accepted architecture and SQLite reference implementation; this addendum addresses ingress-stage evidence timing and disconnect before transfer acceptance.

## Additional controlling checks

- OTS-01 is committed when the incoming request is first received, as specified in UTXO-911-001 v1.0 §2.4.
- The incoming UTXO-01 remains spendable until authorized transfer acceptance.
- If the device disconnects before transfer acceptance, the terminal close consumes the pending UTXO-01 so it cannot later be replayed as a live call.
- The phase-01 evidence remains truthful: `RECEIVED_NOT_TRANSFERRED`.
- OTS-02 is committed as `NOT_REACHED`; UTXO-02 is not fabricated.
- UTXO-03 and OTS-03 record the terminal disconnect.
- A later transfer attempt against the consumed UTXO-01 is rejected.

## Regression tests

The added test covers disconnect before regional acceptance, all three OTS commitments, phase-01/phase-02 status, terminal UTXO-03, consumption of UTXO-01 and rejection of transfer replay.

This addendum does not broaden WP-0.8 into production deployment or institutional certification.
