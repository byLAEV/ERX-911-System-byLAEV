# ERX-WP-0.8-BITCOIN-UTXO-ADAPTATION-001

Version: 0.1.0  
Status: IMPLEMENTATION PROTOTYPE — REVIEW REQUIRED  
Branch: wp-0.8-bitcoin-utxo-adaptation  
Date: 2026-11-29

## 1. Objective
Adapt relevant Bitcoin Core UTXO mechanics to ERX-911 without importing monetary rules, blockchain consensus, mining, fees or Script execution. This is a controlled prototype, not production 911 software.

## 2. Bitcoin Core mechanisms mapped to ERX
| Bitcoin Core | ERX adaptation |
|---|---|
| COutPoint: transaction ID + output index | UTXO reference {txid, vout} |
| Coin: unspent output and spent state | Operational authorization record with phase and spent marker |
| CCoinsViewCache::HaveCoin/GetCoin | Check predecessor existence and unspent status |
| CCoinsViewCache::SpendCoin | Conditional atomic consumption of predecessor |
| AddCoin | Insert unique successor output; reject overwrite |
| Consensus::CheckTxInputs | Reject missing/spent inputs before transition |
| Transaction hash | SHA-256 of canonical ERX transition envelope |
| Parent/child transaction graph | Phase 01→02→03 predecessor references and event hash chain |
| Mempool conflicting-input tracking | Single-authority SQLite transaction and conditional spend; no distributed consensus claim |

## 3. Not imported
Value conservation, coinbase maturity, proof-of-work, block production, fee policy, Bitcoin Script, mempool replacement and chain reorganization semantics are not needed for one-time institutional authorization and are excluded.

## 4. ERX lifecycle
Exactly three call UTXOs: 01 incoming call/authorized transfer; 02 operator initial protocol; 03 conversation closure. Exactly three asynchronous OTS phase commitments. Dialogue, location and dispatch updates append to one call log and do not mint more call UTXOs or OTS commitments. Agent availability is a separate UTXO lifecycle, not a fourth call UTXO.

## 5. Atomicity and replay
One database transaction conditionally marks the predecessor spent only when spent_by is NULL, then creates successor, ordered event, OTS outbox item and idempotency result. A unique event ID returns the original result for an identical retry and rejects reuse with a different payload. Concurrent attempts cannot both consume the same predecessor in this single-authority prototype.

## 6. OTS boundary
The prototype only queues a pending commitment. It does not submit to OpenTimestamps or claim a timestamp proof. A future worker submits asynchronously; emergency handling never waits for it.

## 7. Files and tests
- erx_utxo/core.py: UTXO state, transitions, idempotency, event log, OTS outbox and availability lifecycle.
- tests/test_utxo_core.py: lifecycle, replay, cross-call reference substitution, double spend, concurrent spend, authorization, OTS non-blocking and availability tests.
- Run: python -m unittest discover -s tests -v

## 8. Limitations and security gates
Authorization booleans in the tests stand in for a future institutional credential verifier; they are not cryptographic authentication. This prototype lacks signed credentials, production database hardening, anti-rollback recovery, multi-center authority/finality, approved canonical schemas, real OTS submission, telecom/CAD integration, privacy controls, observability and disaster recovery. SQLite guarantees apply only to one authoritative database. Do not treat this as production-ready or as a Bitcoin consensus implementation.

## 9. Acceptance boundary
Passing controlled tests demonstrates unique outpoints, single consumption, atomic successor creation, idempotent retry and an independent evidence outbox outside Bitcoin. It does not establish institutional readiness or safety certification.

## 10. Primary Bitcoin Core references
- src/coins.h: Coin, COutPoint and CCoinsViewCache definitions.
- src/coins.cpp: GetCoin, HaveCoin, AddCoin and SpendCoin.
- src/consensus/tx_verify.cpp: CheckTxInputs validation of missing/spent inputs.
- src/txmempool.cpp: isSpent and conflicting-input tracking.

Bitcoin Core is MIT-licensed. This is a clean adaptation of concepts and behavior, not copied Bitcoin Core source.
