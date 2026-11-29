# ERX-UTXO-ENGINE-001 — Institutional UTXO Engine Specification

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Status | FOUNDATION SPECIFICATION — DRAFT / LAEV APPROVAL PENDING |
| Phase | 1 — Normative closure and state model |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Purpose and scope

Specify the logical institutional UTXO model before implementation. This is not executable production code, a currency, a token, a blockchain, or an authorization to connect to a live 911 network. ERX adapts the single-use output, exact outpoint reference, unspent lookup, conditional spend and successor-state discipline of UTXO systems.

The first demonstrator is one institution under one authoritative transactional store. A local transaction is not global consensus. Multi-center authority is not enabled by this specification.

## 2. Controlling source model

Each admitted call has exactly three call-stage UTXO outputs and three phase evidence commitments:
- UTXO-01: incoming 911 request / authorized regional transfer.
- UTXO-02: authorized operator has answered, identified themselves, completed the initial protocol and begun caller intake.
- UTXO-03: operator ended the communication; terminal call closure.
- OTS-01/02/03: asynchronous commitments to the three corresponding phase manifests.

Operator availability is a separate agent lifecycle and never a fourth call UTXO. Dialogue, declaration, location updates, dispatch references and technical events are entries in the call log, not extra call UTXOs.

## 3. Logical UTXO record

Every output MUST contain or immutably reference:
- UTXO_ID: unique output identifier.
- CALL_ID or AGENT_ID: owning entity.
- SESSION_ID for call-scoped outputs.
- STAGE_ID and OUTPUT_TYPE.
- PREVIOUS_UTXO_ID where a predecessor is consumed.
- DOCUMENT_HASH / EVENT_HASH.
- ISSUER_ID.
- AUTHORIZATION_REFERENCE.
- CREATION_EVENT and CREATION_TIME.
- CONSUMPTION_STATUS (UNSPENT or SPENT).
- CONSUMPTION_REFERENCE and CONSUMPTION_TIME when spent.
- schema/protocol version and provenance reference.

The output record is separate from its event document. Sensitive caller content is not placed in a public UTXO identifier or OTS payload.

## 4. Call UTXO lifecycle

### UTXO-01 — incoming request / transfer authorization
Created once after an incoming request reaches the institution-authorized ERX ingress and is assigned a unique CALL_ID/SESSION_ID. It records the request, available origin/location facts, receiving endpoint and intended authorized regional destination. It is initially unspent while routing/transfer is pending.

The telephone/network transfer is performed by the existing institutional telephony system. Only authenticated successful acceptance by the authorized destination consumes UTXO-01. A failed, pending or timed-out attempt does not become a successful transfer. Retries are idempotent and invoke the institution-approved emergency fallback.

OTS-01 commits to the finalized phase-01 manifest for reception, location/routing facts and transfer outcome. It is queued after the phase event is durably recorded and is never a prerequisite for transfer.

### UTXO-02 — operator initial protocol
Created once after the assigned, institutionally authorized operator answers, states their name, performs the required presentation/greeting and initial protocol, and begins receiving the caller's declaration. It is linked to the same CALL_ID/SESSION_ID, authenticated operator, workstation/session and applicable protocol version.

OTS-02 commits to the finalized initial-protocol manifest. A spoken name alone does not authenticate the operator or prove training; institutional credentials and signed source events are required.

### UTXO-03 — conversation closure
When the responsible operator ends the conversation, the active communication-stage authorization is consumed once and a unique terminal UTXO-03 is created. The closure manifest commits to the final ordered call log, declaration, operator responses/actions, required inputs, dispatch references and final communication event.

OTS-03 commits to the finalized closure manifest and ordered log commitment. UTXO-03 is terminal for the communication; it does not mean the emergency incident/CAD case is closed and does not make the operator available.

## 5. Separate agent-availability UTXO lifecycle

The agent lifecycle is independent:
- AVAILABLE: an unspent availability output exists, created only after explicit operator ONLINE selection and institutional readiness confirmation.
- ASSIGNED/RESERVED: one assignment consumes that availability output exactly once.
- BUSY: agent is handling a call; no AVAILABLE output exists.
- OFFLINE / PAUSED / SIGNED_OUT: no AVAILABLE output.
- UNKNOWN / STALE / RECOVERY: fail closed for ERX assignment; institution-native emergency routing remains available.
- RELEASE_PENDING: call ended but operator has not selected ONLINE or readiness is not confirmed.
- AVAILABLE_AGAIN: a new output is issued only after a fresh ONLINE choice and readiness check.

The availability output has its own AGENT_ID and assignment references; it is not included in the three call UTXOs or three call OTS commitments.

## 6. Transaction boundary and UTXO mechanics

A valid transition MUST:
1. Resolve the exact outpoint (UTXO_ID / transaction reference and output index).
2. Validate CALL_ID/AGENT_ID, SESSION_ID, stage and output type.
3. Authenticate issuer and authority under the approved institutional profile.
4. Verify the predecessor is present and unspent.
5. Validate event ordering and transition preconditions.
6. Apply conditional spend and required successor creation atomically in the authoritative store.
7. Append immutable history and idempotency result.
8. Enqueue any phase evidence commitment in a durable outbox without calling OTS inline.

The consumed output remains in history and cannot be restored as spendable. Duplicate request IDs return the original result only when the canonical request content is identical; reuse with different content is rejected.

## 7. Boundaries and exclusions

No coin value, monetary conservation, mining, fees, mempool, public chain, consensus algorithm, caller app, phone-side cryptographic action, or replacement of telephony/CAD is specified. Cryptographic algorithms, credential formats, canonical JSON profile, durable database technology and federation protocol remain subject to their respective ADR approvals and later phases.

## 8. Approval

This specification translates source requirements into a proposed normative model. It is not approved until LAEV explicitly approves this exact version and its dependencies. No implementation or deployment authority is granted.
