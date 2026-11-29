# ERX-SOURCE-CONFLICTS-001
## Normative Source Conflict Register — Phase 1

| Field | Value |
|---|---|
| Document ID | ERX-SOURCE-CONFLICTS-001 |
| Version | 0.1.0 |
| Status | OPEN — LAEV DECISION REQUIRED |
| Phase | 1 — Normative Closure and State Model |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Purpose

Record source conflicts that affect the meaning of the institutional UTXO sequence. No source is silently overridden and no implementation choice is presented as an approved LAEV decision.

## 2. SC-01 — Meaning and issuance condition of UTXO-02 when no operator answers

### Source A — acceptance-triggered UTXO-02

**ERX-ROADMAP-001 v1.0, Phase 1, section 4.3 (first functional demonstration):**
- An agent accepts the call.
- UTXO-01 is consumed and UTXO-02 is created.
- Development is recorded.
- UTXO-02 is consumed and UTXO-03 is created.

**UTXO-911-001 v1.0, sections 2.5 and 3.1:**
- UTXO-01 is consumed when an operator receives and accepts the request.
- A new call-acceptance UTXO is created.
- Stage 2 begins when the operator receives and accepts the call and records the initial protocol.

**Interpretation A:** UTXO-02 represents an accepted call/contact by an identified operator. If no operator accepts, UTXO-02 is not created. A no-answer attempt is an exception/observation and does not constitute acceptance.

### Source B — contact-attempt-outcome UTXO-02

**ERX-ATLAS-001 v1.0, LÁMINA 03, "Establecimiento del contacto y autenticación del agente":**
- The flow branches on whether an agent answered.
- If no agent answers, the system records NO RESPUESTA and does not invent a professional identity or conversation.
- The flow then continues to create JSON 02, sign it, consume UTXO-01, create UTXO-02, hash JSON 02 and request OTS-02.
- The result is described as UTXO-02 — institutional contact and the result of authentication and initial protocol.

**ERX byLAEV v1.0, section 7, steps 14–16:**
- JSON 02 may contain agent identity when applicable, professional authentication result, protocol version, response time, start of substantive attention if it existed, incidents and contact status.
- It explicitly says the state may represent verified human contact, unverified contact, or an attempt without response.
- UTXO-01 is consumed and UTXO-02 is created atomically.
- OTS-02 commits JSON 02.

**Interpretation B:** UTXO-02 represents the outcome of the institutional contact attempt, not exclusively a successful human acceptance. It may be created with a NO_RESPONSE or UNVERIFIED outcome, without inventing an operator or conversation.

### 3. Why the conflict is material

The two interpretations produce different valid transaction histories for the same no-answer scenario:

| Event | Interpretation A | Interpretation B |
|---|---|---|
| No operator answers | UTXO-01 remains active while routing/queue continues; no UTXO-02 until an operator accepts | JSON 02 records NO_RESPONSE; consume UTXO-01 and create UTXO-02 representing the failed contact attempt |
| Later retry to another operator | Requires an explicit retry/routing rule while UTXO-01 remains current | Requires a rule for whether the same UTXO-02 can be superseded, whether a new attempt is an event under it, or whether a new call cycle is needed |
| OTS-02 | Not reached until an operator accepts and initial protocol is recorded | Can timestamp a no-response outcome as a completed contact-attempt record |
| UTXO-03 | Closure before acceptance may consume UTXO-01 directly | Closure after a no-response UTXO-02 would consume UTXO-02 |

This affects UTXO creation conditions, transition ordering, retry/rerouting, OTS-02 semantics, failure paths and acceptance tests. It cannot be settled by code convenience.

## 4. Related clarification — UTXO-02 timing when an operator answers

Both source families require the acceptance/contact result to be documented and linked to UTXO-01. The implementation should not create UTXO-02 only after the entire initial protocol if the accepted-call transition is already defined to consume UTXO-01 and create UTXO-02. The precise boundary between "agent accepted", "initial protocol began", and "initial protocol completed" must be stated in the approved event schema and OTS-02 manifest.

## 5. Required LAEV decision

Select the normative meaning of UTXO-02:

- **Option A — Acceptance output:** UTXO-02 is created only when an identified, authorized human operator accepts the call. No-answer attempts remain observations while UTXO-01 remains the active call output until acceptance or terminal closure.
- **Option B — Contact-attempt outcome output:** UTXO-02 is created when the institutional contact attempt reaches a recorded outcome, including VERIFIED_CONTACT, UNVERIFIED_CONTACT or NO_RESPONSE. A retry/reroute policy must then specify how subsequent attempts are represented without double-spending or inventing additional call-stage UTXOs.

LAEV must also determine the permitted retry/rerouting behavior after NO_RESPONSE. No default is selected in this register.

## 6. Interim safety boundary

Until LAEV records the decision:
- Do not claim the no-answer path is normatively settled.
- Do not create a second acceptance or second active call output from the same UTXO-01.
- Do not invent an operator identity or conversation.
- Preserve every no-answer attempt as an append-only event with source/time provenance.
- Keep the institution's approved call queue, overflow and emergency fallback independent of ERX.
- Do not treat OTS confirmation as a prerequisite for emergency handling.

## 7. Acceptance status

SC-01 is OPEN. WP-1.2, WP-1.3, WP-1.4 and WP-1.5 cannot be accepted as normatively complete until this conflict and its retry consequences are dispositioned by LAEV.

---
End of ERX-SOURCE-CONFLICTS-001.
