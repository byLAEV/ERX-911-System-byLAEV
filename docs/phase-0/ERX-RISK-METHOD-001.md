# ERX-RISK-METHOD-001 — Risk and Dependency Identification Method

| Field | Value |
|---|---|
| Work package | WP-0.9 — Risk and Dependency Register |
| Version | 0.1.1 |
| Status | CONTROLLED WORKING METHOD — WP-0.9 IN PROGRESS |
| Authority | LAEV |
| Date | 2026-11-29 |

## 1. Purpose

Establish a traceable, evidence-based method to identify, classify, assign, mitigate and close documentary, architectural, technical, institutional and inter-phase risks and dependencies in ERX-911-System-byLAEV.

This method is a WP-0.9 working instrument. It does not replace source documents, approved ADRs, the Workplan or later technical specifications.

## 2. Required record fields

Each risk/dependency record must include:
- Stable, unique ID.
- Category and source reference.
- Description of the uncertain condition or failure scenario.
- Impact if it occurs.
- Priority and severity basis.
- Probability/likelihood assessment, or explicit NOT_ASSESSED when evidence is insufficient.
- Mitigation or control.
- Accountable owner and receiving work package where applicable.
- Status and review date.
- Objective closure condition and evidence reference.

## 3. Categories

- DOCUMENTARY: missing, contradictory, stale or untraceable project evidence.
- ARCHITECTURAL: unclear authority, lifecycle, state transition or component boundary.
- TECHNICAL: implementation, security, reliability, privacy, interoperability or recovery failure.
- INSTITUTIONAL: credentials, operational procedures, legal/regulatory approval or organizational readiness.
- DEPENDENCY: prerequisite, external service, receiving work package or unresolved decision required by another activity.

## 4. Impact and priority

Impact is described in terms of effects on emergency continuity, authenticity, single-use state integrity, evidence integrity, privacy, availability, recovery, interoperability or acceptance.

Severity uses CRITICAL, HIGH, MEDIUM, LOW or UNASSESSED. Priority uses P1, P2, P3 or UNASSESSED. Do not infer numerical likelihood from severity. When no operational evidence exists, record likelihood as NOT_ASSESSED and explain what evidence is needed.

A provisional priority may be assigned from the documented impact and urgency, but it must be marked PROVISIONAL until reviewed by LAEV. No risk is closed merely because a mitigation is proposed.

## 5. Status lifecycle

OPEN → MITIGATION_IN_PROGRESS → MITIGATED_PENDING_VERIFICATION → CLOSED.

Use DEFERRED only when a receiving work package or phase is identified and the deferral is approved. A deferred risk remains visible and is not treated as eliminated. BLOCKED may be used where a prerequisite prevents progress.

## 6. Dependency controls

A dependency record must identify:
- The deliverable or decision that is required.
- The work package or external party that supplies it.
- The receiving work package/activity.
- The effect if unavailable.
- The fallback or mitigation.
- The condition that releases the dependency.

## 7. Evidence rules

- Link every entry to a repository source, decision, requirement, test, or explicit project record.
- Distinguish source-derived risks from new risks inferred from the current prototype.
- Preserve original records and append updates; do not silently rewrite history.
- Do not claim independent review, production validation, probability or mitigation effectiveness without evidence.
- Carry unresolved WP-0.7 specification gaps into WP-0.9 for impact/dependency assessment; do not silently promote them into approved requirements.

## 8. Initial scope boundary

The initial register begins with residuals explicitly disclosed by WP-0.8 acceptance and the controlling ADRs. It is an initial baseline, not a declaration that every one of the 79 WP-0.7 specification gaps has already been individually assessed.


## 9. Individual WP-0.7 gap risk assessment

The derivative WP-0.9 assessment contains 79 unique parent-gap risk records and 110 child-to-parent/no-gap links. It preserves all source locators and receiving phases. Impact domains and consequences are classified descriptively. Severity and provisional priority have been approved by LAEV as the 2026-11-29 baseline. Likelihood remains NOT_ASSESSED for all 79 because operational evidence is absent; absence of evidence is not converted into a fabricated score.

See `docs/phase-0/ERX-WP-0.9-GAP-RISK-ASSESSMENT-001.md` and the two synchronized CSV registers.


## 10. LAEV-approved baseline and controlled configuration

LAEV approved the qualitative severity and provisional priority classifications for all 79 gap-risk records on 2026-11-29. The canonical register records this in `assessment_status=LAEV_APPROVED_BASELINE_2026-11-29`. This approval is limited to the qualitative rating baseline. It does not close risks, assign likelihood, prove control effectiveness, or appoint a person/institution as execution owner.

Implementation may expose configurable severity, priority, thresholds, accountable roles and review conditions. It must preserve the approved baseline and prior versions; every change must record actor, timestamp, reason, evidence and approval reference. Invalid values and silent risk closure/deletion must be rejected. A baseline change requires a versioned LAEV decision.
