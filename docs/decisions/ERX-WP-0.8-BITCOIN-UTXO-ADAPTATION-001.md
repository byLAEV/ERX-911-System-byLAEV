# ERX-WP-0.8-BITCOIN-UTXO-ADAPTATION-001

Version: 0.2.0  
Status: IMPLEMENTATION PROTOTYPE — REVIEW REQUIRED  
Branch: wp-0.8-bitcoin-utxo-adaptation  
Date: 2026-11-29

## 1. Objective

Adapt the relevant Bitcoin Core UTXO mechanics to ERX-911 without importing monetary rules, mining, fees, Script execution or Bitcoin network consensus. The implementation is a controlled reference prototype, not production 911 software.

## 2. Bitcoin Core mechanisms mapped to ERX

| Bitcoin Core concept | ERX adaptation |
|---|---|
| `COutPoint`: transaction ID + output index | Unique ERX reference `{txid, vout}` |
| `Coin`: unspent output | Operational authorization with call ID, phase and spend state |
| `CCoinsViewCache::HaveCoin/GetCoin` | Verify that the exact predecessor exists and remains unspent |
| `CCoinsViewCache::SpendCoin` | Conditional consumption bound to transaction ID, output index, call ID and expected phase |
| `AddCoin` | Insert a unique successor output |
| `Consensus::CheckTxInputs` | Reject absent, spent, cross-call or wrong-phase inputs before transition |
| Transaction hash | SHA-256 of canonical JSON transition/manifest data in this prototype |
| Parent/child transaction graph | Explicit predecessor references where the lifecycle requires consumption; event hash chain for the complete call record |
| Mempool conflict handling | SQLite `BEGIN IMMEDIATE`, conditional spend and idempotency; no distributed mempool or consensus claim |

## 3. Correct three-phase lifecycle

1. **UTXO-01 — incoming request.** Created when a unique incoming request passes the institutional ingress and regional destination configuration checks. It represents pending authorized transfer. It is not consumed merely because a transfer is attempted.
2. **UTXO-01 consumption / OTS-01.** Only after the authorized regional destination authenticates and accepts the transfer is UTXO-01 consumed once. The acceptance event and phase-01 manifest are committed to the local OTS outbox. Failed or pending transfer attempts do not create a false acceptance or OTS-01 success commitment.
3. **UTXO-02 / OTS-02.** After the authorized operator answers, identifies themselves, completes the prescribed greeting/presentation and begins caller intake, UTXO-02 is created and its protocol manifest queued for OTS.
4. **Dialogue.** Declaration, location, operator responses, form inputs and dispatch events append to the same ordered call log. They do not mint additional call UTXOs or phase OTS commitments.
5. **UTXO-03 / OTS-03.** When the operator ends the conversation, UTXO-02 is consumed and terminal UTXO-03 is created. OTS-03 commits to the final ordered call-log hash and closure event.
6. **Availability.** Operator ONLINE plus institutional readiness creates a separate single-use agent-availability UTXO. OFFLINE/BUSY/PAUSED/unknown creates no available output. A new assignment consumes the availability output once.

See `ERX-WP-0.8-UTXO-TRANSITION-SPEC-001.md` for the complete state transition table.

## 4. Atomicity, replay and evidence

Each state mutation runs inside a SQLite transaction. A conditional predecessor spend must match the exact call and phase and affect one row. The event, successor (when applicable), OTS outbox commitment and idempotency result are written atomically. Event IDs cannot be reused with different payloads. Dialogue event IDs are also checked for exact duplicate content.

OTS is queued locally and is not contacted from the emergency call path. The current code does not submit to OpenTimestamps or verify a proof. A future worker must operate independently and must never gate call progress.

## 5. Scope deliberately not copied

Bitcoin value conservation, coinbase maturity, proof-of-work, block production, fee policy, Bitcoin Script, mempool replacement and chain reorganization semantics do not solve ERX's institutional single-use authorization problem and are excluded.

## 6. Files and tests

- `erx_utxo/core.py`: SQLite UTXO state, transfer acceptance, protocol completion, closure, event log, OTS outbox and operator availability.
- `tests/test_utxo_core.py`: phase ordering, transfer acceptance, three OTS commitments, replay, double-spend, concurrent transfer, cross-call substitution, operator readiness and persistent restart.
- `docs/decisions/ERX-WP-0.8-UTXO-TRANSITION-SPEC-001.md`: normative implementation reference pending review.
- Run: `python -m unittest discover -s tests -v`.

## 7. Security and production limitations

Authorization booleans are test seams, not cryptographic authentication. This prototype lacks signed institutional credentials, hardware-backed key custody, production database hardening, anti-rollback recovery, multi-center authority/finality, telecom/CAD integration, actual OTS submission/proof verification, privacy and retention controls, observability, disaster recovery and external security review. SQLite guarantees apply to one authoritative store only.

## 8. Acceptance boundary

A passing CI run demonstrates the defined UTXO transition behavior in a controlled local prototype. It does not establish institutional readiness, safety certification, live 911 compatibility or production suitability. WP-0.8 remains subject to its eight pending ADR decisions and formal acceptance gates.

## 9. Primary Bitcoin Core references

- `src/coins.h`: `Coin`, `COutPoint` and `CCoinsViewCache`.
- `src/coins.cpp`: `GetCoin`, `HaveCoin`, `AddCoin`, `SpendCoin`.
- `src/consensus/tx_verify.cpp`: `CheckTxInputs`.
- `src/txmempool.cpp`: `isSpent` and conflicting-input tracking.

Bitcoin Core is MIT-licensed. ERX is a clean adaptation of documented mechanics and behavior, not copied Bitcoin Core source.
