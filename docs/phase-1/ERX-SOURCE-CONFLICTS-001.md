# ERX-SOURCE-CONFLICTS-001
## Normative Source Conflict Register — Phase 1

| Field | Value |
|---|---|
| Document ID | ERX-SOURCE-CONFLICTS-001 |
| Version | 0.2.0 |
| Status | SC-01 SEMANTICALLY RESOLVED BY LAEV CLARIFICATION; SOURCE TRACEABILITY RETAINED |
| Phase | 1 — Normative Closure and State Model |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Purpose

Preserve the historical source discrepancy and record its controlling semantic resolution. This register does not erase or rewrite the original source documents.

## 2. SC-01 — UTXO-02 versus contact-attempt evidence

The earlier source texts could be read as assigning the no-answer/contact-attempt record to UTXO-02. LAEV's clarification **ERX-UTXO-OTS-CLARIFICATION-002 v1.0.0** establishes the controlling separation:

- UTXOs are single-use authorization/state outputs; they do not serve as the event narrative or timestamp record.
- OTS manifests record and cryptographically timestamp what actually happened.
- UTXO-02 is an authorization for the operator-attention stage. It is not a no-answer record, a contact-attempt record, or a transcript.
- A no-answer or early-disconnect event is preserved in evidence and proceeds to terminal closure without fabricating an operator identity or creating a false operator-attention stage.

Accordingly, the earlier apparent conflict is resolved at the semantic level. The historical source passages remain in the record for traceability; they must be interpreted through the later LAEV clarification for Phase 1 implementation.

## 3. Controlling three-UTXO / three-OTS sequence

1. **UTXO-01 — ingress gate:** authorizes entry of the incoming call into the ERX call lifecycle.
2. **OTS-01 — ingress evidence:** records the call's entry, available origin/location, receipt time and authorized metadata; this evidence exists regardless of whether an operator later answers.
3. **UTXO-02 — operator-attention authorization:** enables the operator-attention stage when an operator answers, presents/identifies herself and performs the initial institutional protocol.
4. **OTS-02 — operator/protocol evidence:** records only the operator response, presentation and protocol events that actually occurred. If the call disconnects before this stage, OTS-02 is NOT_REACHED / absent as an operator-attention event.
5. **UTXO-03 — terminal closure output:** records the terminal state of the call lifecycle. Early disconnect must be closable without UTXO-02 having been activated.
6. **OTS-03 — closure evidence:** timestamps the final communication outcome and links the evidence that exists, including OTS-01 and OTS-02 when applicable.

## 4. Required early-disconnect path

When the caller disconnects or the communication is cut before operator answer/presentation/initial protocol:

- Preserve OTS-01.
- Do not issue or claim operator-attention authorization UTXO-02.
- Do not fabricate OTS-02 operator/protocol evidence.
- Execute the terminal closure transition and produce UTXO-03 exactly once.
- Create OTS-03, linked to the same CALL_ID/SESSION_ID and to OTS-01.
- Mark the operator stage NOT_REACHED.
- Do not make emergency handling wait for OTS submission or confirmation.

The transition must consume the currently active call output and create one terminal UTXO-03. A duplicate close request must be idempotent and must not create another terminal output.

## 5. Remaining implementation decisions

The semantic conflict SC-01 is resolved. The following implementation details remain open and must not be confused with SC-01:

- Exact atomic transaction boundary between consumption of the active call output and creation of UTXO-03.
- Retry/rerouting policy before operator acceptance, including whether multiple routing attempts are append-only events under the same call lifecycle.
- Canonical OTS manifest schemas, privacy/retention policy and timestamp retry/outbox behavior.
- Institutional credentials and authorization profile for operator presentation.
- Cross-centre authority and reconciliation rules.

## 6. Safety boundary

- No duplicate spend, replay, or second terminal UTXO-03 for the same CALL_ID.
- No false operator identity, answer, or protocol.
- OTS availability/confirmation is not a precondition for live emergency handling.
- Existing institutional call queues, dispatch and fallback remain independent of ERX.
- If the current call output or authority cannot be verified, quarantine the ERX transition and preserve the institution's approved fallback.

## 7. Acceptance status

SC-01 is semantically resolved by ERX-UTXO-OTS-CLARIFICATION-002. This does not by itself close WP-1.1 through WP-1.5, prove implementation correctness, pass tests, establish production security, or authorize Phase 2/live 911 integration.

---
End of ERX-SOURCE-CONFLICTS-001.
