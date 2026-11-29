# ERX-WP-0.8-UTXO-TRANSITION-SPEC-001

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Status | IMPLEMENTATION REFERENCE — REVIEW REQUIRED |
| Work package | WP-0.8 |
| Branch | wp-0.8-bitcoin-utxo-adaptation |
| Date | 2026-11-29 |

## 1. Purpose

Define the executable transition order for one ERX-911 call. This specification preserves the controlling requirement: exactly three call UTXO stages and three phase OTS commitments. Operator availability is a separate UTXO lifecycle.

## 2. Correct distinction: creation, consumption and evidence

UTXO-01 is created when the incoming 911 request is accepted by ERX's verified ingress boundary. It represents a pending authorized regional transfer. It is **not** consumed merely because a transfer was attempted.

When the institution-authorized regional destination authenticates and accepts the transfer, UTXO-01 is consumed exactly once. That accepted-transfer event generates the OTS-01 manifest commitment. If transfer is pending or rejected, UTXO-01 remains unspent; retries use the same idempotency identity and cannot create another call or a false acceptance record.

After the real operator answers, identifies themselves and completes the prescribed initial greeting/presentation and begins intake of the caller's declaration, UTXO-02 is created and OTS-02 is queued. The operator identity and protocol execution must be backed by institutional authentication and source-event signatures in a production adapter.

During the dialogue, declaration, location, screen inputs and dispatch, ordered events are appended to the same call log. They do not create extra call UTXOs or phase OTS commitments.

When the operator ends the conversation, UTXO-02 is consumed and UTXO-03 is created. The OTS-03 manifest commits to the final ordered call-log hash and closure event. UTXO-03 is terminal and remains unspent as the record of the completed call; it is not a new authorization to continue the call.

## 3. State transition table

| Step | Preconditions | UTXO effect | Evidence effect |
|---|---|---|---|
| Incoming request | Authenticated institutional 911 ingress and authorized regional destination configuration | Create UTXO-01 | Append INCOMING_911_REQUEST; no OTS yet |
| Regional transfer accepted | Authorized destination acceptance authenticated | Consume UTXO-01 exactly once | Append REGIONAL_TRANSFER_ACCEPTED; queue OTS-01 |
| Operator initial protocol | Transfer accepted; authenticated operator; required greeting and intake steps completed | Create UTXO-02 | Append protocol event; queue OTS-02 |
| Dialogue/location/dispatch | Active call session | No call UTXO minted or consumed | Append ordered events to call log |
| Conversation closed | Authorized operator; UTXO-02 unspent; terminal event received | Consume UTXO-02; create terminal UTXO-03 | Append closure event; hash ordered log; queue OTS-03 |
| Operator online | Operator selects online and institution confirms readiness | Create separate availability UTXO | Agent availability record |
| Operator offline/busy/paused/unknown | Any non-ready status | No available UTXO; revoke existing unassigned availability output if present | Agent status record |
| New assignment | Agent has unspent availability UTXO | Consume availability UTXO once; agent becomes BUSY | Assignment record |

## 4. OTS non-interference invariant

OTS submission is not performed inside the call transition. Each phase transition durably inserts its manifest and hash into a local outbox in the same database transaction as the relevant UTXO/event mutation. A separate worker may submit those commitments later and update delivery/proof status. The call state machine never waits for network access, confirmation or retry.

This prototype creates pending outbox records only. It does not claim that OpenTimestamps submission, Bitcoin anchoring or proof verification is implemented.

## 5. Bitcoin UTXO adaptation boundary

ERX reuses the abstract mechanics of unique outpoints, unspent-output lookup, single consumption, successor creation and validation before state mutation. ERX does not copy Bitcoin monetary semantics, mining, fees, value conservation, Script, mempool or chain consensus.

A call's three phase UTXO records are a finite operational state machine, not a currency. The separate availability UTXO prevents one operator from being assigned to two incoming calls simultaneously within the authoritative store.

## 6. Current prototype constraints

- SQLite is the single-authority transactional store for this reference implementation.
- Credential booleans are test seams, not production authentication.
- No multi-center distributed consensus or failover guarantee is implemented.
- No telecom/911 carrier bypass, CAD/dispatch or workstation integration is implemented.
- No OTS network worker or proof verifier is implemented.
- No production retention, encryption-at-rest, key custody, disaster recovery or external security certification is claimed.
- The current closure manifest commits to the ordered event hash list; sensitive event payloads remain outside the public OTS manifest.

## 7. Reproducible test command

`python -m unittest discover -s tests -v`

The suite tests phase ordering, transfer acceptance, no OTS before acceptance, three phase commitments, no extra UTXOs for dialogue/location, double-spend and replay rejection, concurrent acceptance through one and two database connections, cross-call and wrong-phase references, operator readiness/assignment, event-ID collision, post-closure immutability and persistence across process restart. The latest recorded CI run executed 22 tests successfully on Python 3.12.

## 8. Acceptance boundary

This code is an exploratory, bounded reference prototype; it does not authorize Phase 1, live 911 integration or operational deployment. It may claim a passing reference implementation only when the CI run for the current branch head passes. The formal WP-0.8 package remains subject to its eight pending ADR decisions and LAEV approval. It may not claim production readiness, institutional authentication, live emergency compatibility or complete WP-0.8 closure while the eight ADRs remain pending or the required approval and external integration gates remain open.
