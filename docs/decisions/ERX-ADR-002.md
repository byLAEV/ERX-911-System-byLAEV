# ERX-ADR-002 — Independent operator availability UTXO lifecycle

| Field | Value |
|---|---|
| Version | 0.4.0 |
| Status | ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29 |
| Authority | LAEV |
| Date | 2026-11-29 |


## Formal decision
LAEV authorized adoption of the recommended direction for this ADR on 2026-11-29. This adoption approves the architectural direction and stated boundaries in this version; it does not approve deferred implementation profiles, production deployment, institutional certification or any detail explicitly left for a later work package.

## 1. Governing requirement
Operator availability is a separate UTXO lifecycle from the three UTXOs and three OTS commitments belonging to each call. UTXO-03 closes the conversation; it does not automatically make the operator available.

After the operator hangs up/ends the call, the operator explicitly chooses ONLINE or OFFLINE. If ONLINE and institutionally eligible, the system creates a fresh one-time agent-availability UTXO. If OFFLINE, no AVAILABLE UTXO is created.

## 2. Lifecycle
- **AVAILABLE:** a valid, unconsumed availability UTXO exists, supported by the institution's current status.
- **ASSIGNED/RESERVED:** an incoming call has been assigned to that operator; the availability UTXO is consumed once so it cannot allocate a second concurrent call.
- **BUSY:** the operator is handling a call; no AVAILABLE UTXO exists.
- **OFFLINE/PAUSED:** the operator selected unavailable or institution status disallows calls; no AVAILABLE UTXO exists.
- **UNKNOWN/STALE/RECOVERY:** state cannot be trusted; fail closed for new ERX assignment, while preserving the institution's emergency routing/fallback.

After closure, only an explicit ONLINE choice plus institutional readiness can issue a new AVAILABLE UTXO. ONLINE selection is not proof by itself if the operator is still busy, paused, signed out or disqualified by institutional status.

## 3. Required invariants
- Availability UTXO is not a fourth call UTXO and has no call-phase OTS among OTS-01/02/03.
- One availability UTXO authorizes at most one assignment.
- Assignment consumes availability exactly once and is idempotent under retries.
- UTXO-03 does not automatically create availability.
- OFFLINE/PAUSED/BUSY/SIGNED_OUT/UNKNOWN/STALE means no spendable AVAILABLE state.
- A stale restore cannot resurrect a consumed availability UTXO.
- Availability failure must not interrupt or delay emergency service; institution-native dispatch fallback remains authoritative.

## 4. Alternatives
1. Explicit ONLINE/OFFLINE choice after each closed call with institution readiness gate — matches LAEV's described workflow.
2. Automatic availability on call closure — rejected; contradicts the operator's explicit choice.
3. Binary status without a single-use UTXO — rejected for the ERX allocation path because it cannot itself prevent double assignment.

## 5. Decision status
**ADOPTED BY LAEV — SCOPE-LIMITED — 2026-11-29.** The lifecycle requirements are clarified; state vocabulary, credential authority, lease/expiry and recovery semantics remain to be formally approved.

## 6. Dependencies
ADR-001 defines call closure. ADR-004 authenticates the operator and status event. ADR-005 addresses inter-center assignment. ADR-006 protects consumed availability during recovery. ADR-007 verifies availability separately from call evidence.

## 7. Sources
- UTXO-911-001 v1.0, sections 4.5 and 5.
- ERX-ROADMAP-001 v1.0, section 3.1.
- LAEV clarification in this project conversation, 2026-11-29.

## 8. History
- 2026-11-29 — v0.1.0 initial draft.
- 2026-11-29 — v0.2.0 prior interpretation.
- 2026-11-29 — v0.3.0 explicitly requires operator ONLINE/OFFLINE selection and fresh availability UTXO only for eligible ONLINE operators.

- 2026-11-29 — v0.4.0 adopted by LAEV, scope-limited; deferred specifications remain open.

---
