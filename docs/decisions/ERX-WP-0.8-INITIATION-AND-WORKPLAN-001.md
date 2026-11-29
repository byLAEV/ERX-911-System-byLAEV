# ERX-WP-0.8-INITIATION-AND-WORKPLAN-001

| Field | Value |
|---|---|
| Document ID | ERX-WP-0.8-INITIATION-AND-WORKPLAN-001 |
| Version | 0.1.0 |
| Status | EXECUTION INITIATED — INITIAL ADR REGISTER DRAFTED |
| Date | 2026-11-29 |
| Project | ERX byLAEV — 911 Double-Spend System |
| Branch | wp-0.8-architecture-decisions |
| Authority | LAEV |

## 1. Purpose
Execute the already-approved WP-0.8 scope by converting the eight WP-0.7 decision candidates into controlled Architecture Decision Records (ADRs). Each record contains context, problem, alternatives, status, rationale, consequences, sources, owner and history. This work does not silently amend foundational sources or authorize Phase 1 implementation.

## 2. Entry gate
The current main branch records WP-0.7 as COMPLETED / ACCEPTED on 2026-11-29 under acceptance determination v1.4.0; WP-0.3 and WP-0.6 are COMPLETED / ACCEPTED. The WP-0.7 candidate register routes ERX-DEC-CAND-001 through -008 to WP-0.8 and names LAEV as accountable decision authority. WP-0.8 scope was approved 2026-11-24. All requirement candidates remain NOT_APPROVED unless separately approved.

## 3. 911 flow as design context
1. **Receipt / waiting:** the call enters an institution-authorized 911 receiving endpoint. Record call ID, receiver identity, routing metadata and location information as available. Create the initial single-use call state and OTS-01 commitment for the receipt/waiting JSON manifest.
2. **Waiting:** the call remains in the receipt/waiting stage while an operator is located. OTS submission and confirmation are asynchronous; neither may delay handling.
3. **Operator acceptance / initial protocol:** an institution-authenticated operator accepts the call. Link operator ID, workstation, institution, call and session. The operator identifies themselves verbally and performs the institution's initial greeting/intake protocol. Record a signed protocol-start event and OTS-02 commitment.
4. **Declaration / dialogue:** operator completes institution-defined screen inputs while conducting the call. Append ordered event references and preserve provenance; keep sensitive content under institutional custody.
5. **Call closure:** consume the active call state once, consolidate the final manifest and produce OTS-03 commitment. Telephone-call closure is distinct from closure of the emergency incident or dispatch operation.
6. **Agent availability:** use a separate availability UTXO lifecycle. Create a new AVAILABLE output only after an authorized check confirms the operator is actually ready. BUSY, PAUSED, signed-out, unavailable or unknown must not create AVAILABLE.
7. **Next call:** assignment consumes one valid AVAILABLE output; the same output cannot authorize two incompatible concurrent assignments.

## 4. Authenticity and evidence boundaries
OTS proves that a commitment existed no later than its timestamped anchoring and supports later integrity verification. OTS alone does not prove that a caller used a genuine 911 network, that an endpoint belongs to an authorized institution, or that an operator is trained. Those claims require institution-controlled endpoint credentials, authenticated operator identity, authorization/qualification records and signed events. Caller ID or caller-provided metadata alone is not proof of genuine routing.

ERX must never reject, delay, disconnect or deprioritize an emergency call because ERX, a database replica, connectivity to OTS or timestamp finality is unavailable. Locally durable evidence may be queued and anchored later. Do not put raw caller identity, exact location, medical details, audio or transcript into public OTS metadata; timestamp commitments to protected manifests.

## 5. UTXO separation
**Communication cycle:** RECEIVED/WAITING → ACCEPTED/INITIAL_PROTOCOL → IN_PROGRESS → CLOSED, with exception and transfer paths pending ADR-001/005. Approved DP-02 remains controlling: acceptance is an authenticated event/sub-state in atomic UTXO-01→02, not an extra fourth spendable output.

**Agent cycle:** AVAILABLE → RESERVED/ASSIGNED → BUSY → RELEASE_PENDING → AVAILABLE, with PAUSED/UNAVAILABLE and UNKNOWN/RECOVERY paths pending ADR-002. These names are candidate labels, not adopted protocol states.

## 6. OTS evidence map
- OTS-01: receipt/waiting manifest.
- OTS-02: authenticated operator acceptance and initial protocol-start manifest.
- OTS-03: final call closure manifest.
Each proof is linked to manifest hash, call ID and session ID. OTS PENDING/RETRYING/UNAVAILABLE is an evidence status, not a call state or reason to block service.

## 7. Workplan execution
| Activity | Execution output |
|---|---|
| 0.8.1 | This controlled initiation and ADR format |
| 0.8.2 | Eight ADRs mapped one-to-one to WP-0.7 candidates |
| 0.8.3–0.8.4 | Context and problem recorded per ADR |
| 0.8.5 | Alternatives recorded per ADR |
| 0.8.6 | Adopted/PENDING status explicit; initial decisions remain PENDING |
| 0.8.7–0.8.8 | Rationale and consequences recorded |
| 0.8.9–0.8.10 | Approved and pending decisions distinguished; none falsely approved |
| 0.8.11 | History retained in each ADR and register |

## 8. Acceptance criteria
- Each material decision has context, problem, alternatives, decision/status, rationale, consequences, sources, owner and history.
- Eight candidate decisions map to eight ADRs or documented dispositions.
- CSV register matches ADR records.
- No pending option is presented as approved.
- Adopted decisions require explicit LAEV decision evidence.
- Superseded records remain accessible.
- Closeout identifies pending matters and confirms no unauthorized implementation.

## 9. Current status
WP-0.8 execution has been initiated on the branch above. Eight ADR drafts and a machine-readable register are being established. All eight decisions remain PENDING. WP-0.8 is IN_PROGRESS, not COMPLETED. Phase 1, implementation, production deployment and institutional operation are not authorized by this record.

---
End of ERX-WP-0.8-INITIATION-AND-WORKPLAN-001
