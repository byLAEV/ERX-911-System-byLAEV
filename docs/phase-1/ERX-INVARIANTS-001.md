# ERX-INVARIANTS-001
## Formal Safety and Consistency Invariants

| Field | Value |
|---|---|
| Document ID | ERX-INVARIANTS-001 |
| Version | 0.1.0 |
| Status | DRAFT — REVIEW REQUIRED |
| Phase | 1 — Normative Closure and State Model |
| Work package | WP-1.5 |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Purpose

Define testable safety properties for ERX call UTXOs, agent-availability UTXOs, transition authorization, event history, timestamp evidence and recovery. These invariants define what must always remain true; they do not claim that the current prototype satisfies every property.

## 2. Notation

- C: set of call identifiers.
- A: set of institutional agent identifiers.
- U: set of all UTXO outputs.
- Uc: call-stage outputs; Ua: agent-availability outputs; Uc and Ua are disjoint.
- live(u): output u exists and is not consumed/revoked.
- spent(u): output u has one immutable consumption reference.
- active(c): call c has not reached communication closure.
- assignment(c): active assignment references for call c.
- assignment(a): active assignment references for agent a.
- auth(x, op): actor x is authorized by the relevant institution for operation op.
- event(e): immutable event record with unique identity and hash-chain position.
- ots(p): timestamp outbox/receipt evidence for phase p.
- committed(T): transition T committed durably.

For a given call c, the normative call output types are UTXO-01, UTXO-02 and UTXO-03. Agent availability is a distinct output type and is not a fourth call-stage output.

## 3. Core UTXO invariants

### INV-01 — Unique output identity
For any two distinct outputs u and v, their outpoints (txid, vout) MUST differ.
Acceptance test: attempt to insert duplicate outpoint; storage rejects it.

### INV-02 — Single consumption
For every output u, the number of successful consumption events is at most one:
COUNT(successful_spends(u)) <= 1.
Acceptance test: sequential and concurrent attempts against one outpoint yield at most one committed spend.

### INV-03 — Current unconsumed input
A transition that consumes u is valid only if u exists, matches the expected entity and output type, and is live at the authoritative commit point.
Acceptance test: absent, wrong-entity, wrong-type, stale and already-consumed outpoints are rejected without side effects.

### INV-04 — Atomic transition
For every transition T that consumes an input and creates successor/evidence effects, either all effects required by T commit or none do:
committed(T) => {consume(input), append(event), create(successor if defined), persist(outbox if defined)}
not committed(T) => none of those effects is visible as a partial transition.
Acceptance test: inject failures at each persistence boundary and verify rollback/no orphan effects.

### INV-05 — Idempotent replay
Same operation identity + same canonical request returns the original result and creates no additional effect. Same operation identity + different request is rejected.
Acceptance test: replay identical request; compare outpoint, event count and outbox count; then replay altered request under same ID and require rejection.

### INV-06 — Semantic uniqueness independent of event ID
A caller cannot bypass one-time semantics by changing event_id. For each CALL_ID, there is at most one UTXO-01, one UTXO-02, and one UTXO-03.
Acceptance test: attempt multiple distinct event IDs for each phase-creation operation; only one output of that phase may exist.

### INV-07 — Consumed history is immutable
A consumed output remains auditable with its original identity and consumption reference. It cannot be deleted, reset to live, or overwritten by ordinary transition or recovery.
Acceptance test: attempt delete, update spent reference, or restore stale row; reject or quarantine.

### INV-08 — Entity and predecessor binding
A successor and its predecessor must reference the same authorized entity/call lifecycle unless a separately approved transfer protocol explicitly defines a cross-entity handoff.
Acceptance test: substitute an outpoint from another call or agent; reject.

## 4. Call lifecycle invariants

### INV-09 — Three call-stage output ceiling
For every call c:
count(UTXO-01 for c) <= 1;
count(UTXO-02 for c) <= 1;
count(UTXO-03 for c) <= 1.
No agent-availability output may be counted as a call-stage output.
Acceptance test: run full lifecycle and every early-close branch; enumerate outputs by type.

### INV-10 — UTXO-02 follows approved contact-outcome rule
UTXO-02 is created atomically when the contact outcome satisfies the LAEV-approved SC-01 issuance rule. Option A requires an identified operator acceptance; Option B permits a completed contact-attempt result including NO_RESPONSE. The output must encode the actual outcome and never imply a human response that did not occur.
Acceptance test: execute both no-answer and authenticated-acceptance scenarios under the LAEV-selected SC-01 option; verify exactly one UTXO-02 at the approved point, no fabricated operator identity, and correct OTS-02 outcome. Wrong/unverified actors cannot create a VERIFIED_CONTACT result.

### INV-11 — UTXO-03 is terminal and unique
Once communication closure is committed, the call cannot transition back to an active communication state and no second UTXO-03 may be created.
Acceptance test: duplicate close with new event ID, post-close protocol completion and post-close ordinary event are rejected.

### INV-12 — Early closure does not fabricate protocol
If communication closes before a UTXO-02 contact outcome exists, the closure path consumes UTXO-01 and creates UTXO-03. If a contact outcome (including NO_RESPONSE under Option B) has created UTXO-02, closure consumes UTXO-02 and creates UTXO-03. OTS-02 must preserve the actual outcome.
Acceptance test: test early closure before contact outcome and closure after each SC-01 outcome permitted by LAEV; verify the correct predecessor is consumed, UTXO-03 is created once, and OTS-02 records the actual outcome.

### INV-13 — Communication closure is not incident closure
UTXO-03 proves only the communication lifecycle closure. It does not assert CAD case closure, dispatch completion, responder arrival or emergency resolution.
Acceptance test: ensure closure schema labels communication closure separately from incident status.

### INV-14 — Intermediate events do not mint call UTXOs
Location updates, dialogue references, dispatch references, routing metadata and exception observations append evidence but do not create additional call-stage UTXOs.
Acceptance test: append multiple intermediate events; call-stage UTXO count remains unchanged.

## 5. Agent availability and assignment invariants

### INV-15 — At most one live availability output per agent
For every agent a:
count(live(AGENT_AVAILABILITY outputs for a)) <= 1.
Acceptance test: repeated ONLINE, concurrent ONLINE and ONLINE/OFFLINE races preserve at most one live output.

### INV-16 — Assignment consumes availability once
An agent availability output can authorize at most one active assignment. An assignment consumes the exact output it references.
Acceptance test: attempt two assignment IDs against one output; exactly one can commit.

### INV-17 — Call and agent assignment are mutually unique
For every call c, count(active assignment(c)) <= 1. For every agent a, count(active assignment(a)) <= 1, unless a separately approved institutional role policy explicitly permits multiple simultaneous duties.
The call slot reservation and agent availability consumption must be one atomic institutional transaction.
Acceptance test: race two agents for one call and one agent for two calls, including separate DB connections/processes.

### INV-18 — Call closure does not release an agent
UTXO-03 does not create a new agent availability output. The operator remains OCCUPIED or RELEASE_PENDING until a separate explicit operator/institution release transition.
Acceptance test: close call and verify no AVAILABLE output appears automatically.

### INV-19 — Unknown is not available
Stale, missing, contradictory, revoked or unverifiable agent status cannot authorize assignment.
Acceptance test: force UNKNOWN/stale/revoked states and verify assignment is rejected.

## 6. Authority, evidence and OTS invariants

### INV-20 — Institutional authorization
No valid ERX output is created or consumed by an actor lacking the relevant institution's current authority for that operation.
Acceptance test: expired, revoked, wrong-institution and wrong-jurisdiction credentials are rejected. Boolean test stubs do not satisfy production acceptance.

### INV-21 — Evidence is not authority
An OTS receipt, event hash, call document or UTXO identifier alone does not prove the truth of the event contents or grant institutional authority.
Acceptance test: present valid hash/OTS proof with invalid actor authorization; transition remains rejected.

### INV-22 — Manifest immutability after commitment
A manifest whose hash is placed in an OTS commitment is immutable. Later events must be represented by a linked later manifest/version/commitment under the approved phase policy, not by editing the committed manifest.
Acceptance test: change any committed manifest field; hash verification fails; original remains retained.

### INV-23 — OTS is asynchronous and non-blocking
Failure or delay in timestamp submission/confirmation cannot prevent emergency answering, call transition or communication closure. PENDING must never be represented as CONFIRMED.
Acceptance test: simulate OTS outage throughout a full call lifecycle; call transitions complete and outbox remains pending/retriable.

### INV-24 — Three evidence phases are distinct
The phase evidence slots are OTS-01 for receipt, OTS-02 for the contact outcome and initial-protocol evidence, and OTS-03 for development/closure. OTS-02 records the actual contact result, including NO_RESPONSE if Option B is approved.
Acceptance test: inspect all branches and verify one unambiguous commitment record per phase according to the finally approved sealing rule.

## 7. Recovery, concurrency and provenance invariants

### INV-25 — No stale-backup resurrection
Restoring a backup cannot make a consumed/revoked output spendable again. If freshness cannot be proven against an authoritative monotonic history/checkpoint, ERX assignment and spend authorization are quarantined.
Acceptance test: restore a pre-spend snapshot and verify stale state cannot authorize a second spend.

### INV-26 — Concurrent serialization
All competing transitions against the same input or uniqueness slot are serialized at the authoritative persistence boundary; process-local mutexes alone are insufficient.
Acceptance test: concurrent writers from independent processes/connections; at most one winner and no partial side effects.

### INV-27 — Append-only event provenance
Every accepted transition and relevant observation has a unique event identity, source/actor attribution, time metadata, payload commitment and verifiable predecessor/hash-chain link where applicable.
Acceptance test: verify the complete event chain and detect altered, missing, reordered or duplicated entries.

### INV-28 — Correction does not rewrite history
A correction is a new linked record with authority and reason. It cannot replace the original event, mutate a sealed manifest or reopen a closed call.
Acceptance test: issue multiple corrections and verify original hash and terminal state remain unchanged.

### INV-29 — Cross-centre authority is not inferred
A message from another centre cannot authorize transfer, spend or successor creation until an explicit cross-centre protocol and authority mapping are approved.
Acceptance test: send an otherwise valid but unapproved foreign-centre acknowledgement; reject ERX state change.

### INV-30 — Fail-safe fallback
If ERX cannot establish a valid current state or authorization, it does not fabricate a positive result and the institution's approved emergency process remains available.
Acceptance test: disable ERX, database and OTS independently; confirm fallback path is not gated by the prototype.

## 8. Current verification status

The repository prototype has tests for a subset of these properties, including duplicate/replayed operations, double-spend rejection, cross-call outpoint substitution, wrong-phase reference, concurrent transfer attempts, two SQLite connections sharing one database, intermediate events not minting outputs, immutable closure log, OTS pending behavior, agent readiness, single-use agent availability and persistence across restart.

This is not full verification of INV-01 through INV-30. In particular, the inspected prototype does not yet bind assignment reservation atomically to a CALL_ID, does not demonstrate multi-host failover or stale-backup checkpoint protection, and uses authorization booleans rather than a production credential system. OTS-01 is queued on initial receipt and does not incorporate later transfer acceptance into its already committed manifest. These remain explicit gaps.

## 9. Acceptance status

WP-1.5 is DRAFT / REVIEW REQUIRED. The invariant set is enumerated and testable, but each invariant requires traceability to Roadmap/source clauses, an implementation-level test, evidence output and disposition of open decisions ERX-D-01 through ERX-D-08, including SC-01. No Phase 1 acceptance or Phase 2 authorization is claimed.

---
End of ERX-INVARIANTS-001.
