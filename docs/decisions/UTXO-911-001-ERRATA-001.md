# UTXO-911-001-ERRATA-001 — Clarification of the Three Call UTXO Outputs

| Field | Value |
|---|---|
| Document ID | UTXO-911-001-ERRATA-001 |
| Version | 1.0.0 |
| Status | DESIGN ERRATA — LAEV REQUIREMENT CLARIFICATION |
| Date | 2026-11-29 |
| Applies to | UTXO-911-001 v1.0 |
| Project | ERX byLAEV — 911 Double-Spend System |

## 1. Purpose
This errata preserves UTXO-911-001 v1.0 and clarifies the spendable-output count so that its wording is not interpreted as creating an additional fourth call-stage UTXO.

## 2. Controlling interpretation
Each individual incoming 911 call has exactly three call-stage UTXO outputs:

1. **UTXO-01 — Incoming call / authorized transfer.** The incoming request creates the unique initial call UTXO. The system validates the institution-authorized 911 receiving endpoint and authorized regional destination. It transfers the call through the institutional telephone/network bypass. Successful authenticated acceptance by the authorized destination consumes UTXO-01 exactly once. The transfer/acceptance is an event in phase 1; it does not create an extra spendable acceptance UTXO in addition to the three defined call stages.
2. **UTXO-02 — Operator initial protocol completed.** After the authorized operator answers, identifies themselves, performs the required presentation and initial communication protocol, and begins receiving the caller's declaration, the protocol-stage UTXO is created/transitioned once.
3. **UTXO-03 — Conversation closure.** When the operator ends the conversation, the active communication authorization is consumed once and the unique closure UTXO is created.

The three phase records correspond to OTS-01, OTS-02 and OTS-03 respectively. Operator availability remains a separate agent-lifecycle UTXO and is not counted as a call-stage output.

## 3. Interpretation of earlier wording
Where UTXO-911-001 v1.0 describes consuming the incoming-call UTXO upon acceptance and producing an "acceptance UTXO", that acceptance is to be represented as the successful authenticated transfer/acceptance event and transition evidence within UTXO-01's phase. It must not be counted as an additional fourth call-stage UTXO. The next call-stage output is UTXO-02 for completion of the operator's initial protocol.

This clarification does not erase the original source text. It establishes a traceable interpretation for WP-0.8 and subsequent implementation specifications. If LAEV later chooses to change the three-output model, that requires a new explicit versioned decision.

## 4. OTS boundary
OTS-01/02/03 are commitments to the three corresponding JSON phase manifests. OTS submissions occur after the corresponding phase event and do not authorize or gate call transfer, answering, protocol, dispatch or closure. Pending/unavailable OTS is an evidence status only.

## 5. Operator availability
After UTXO-03 closes the conversation, the operator chooses ONLINE or OFFLINE. A separate one-time agent-availability UTXO is issued only for ONLINE plus institutional readiness. It is consumed on a later assignment. OFFLINE/BUSY/PAUSED/unknown means no AVAILABLE output.

## 6. Source hierarchy and dependencies
This errata is a derivative clarification for WP-0.8. It must be read with:
- UTXO-911-001 v1.0 (preserved source).
- ERX-ROADMAP-001 v1.0.
- ERX-WP-0.8-CLARIFICATION-001 v1.1.0.
- ERX-ADR-001 through ERX-ADR-008 v0.3.0.

## 7. Approval status
This document records LAEV's explicit requirement clarification from 2026-11-29. It is not evidence of institutional approval, production certification or completed implementation.

---
End of errata.
