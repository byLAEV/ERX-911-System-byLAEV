# ERX-WP-0.9-RISK-RATING-FRAMEWORK-001

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Status | APPLIED — LAEV BASELINE APPROVED 2026-11-29; WP-0.9 FINAL ACCEPTANCE PENDING |
| Date | 2026-11-29 |
| Work package | WP-0.9 |
| Authority | LAEV |

## 1. Purpose

Propose a consistent qualitative severity, likelihood and priority method for the ERX-911 risk register. This is a decision proposal only. It does not assign approved scores or replace LAEV's authority.

## 2. Severity definitions

| Level | Definition for ERX-911 |
|---|---|
| CRITICAL | Credible failure could cause or conceal an emergency call loss, unauthorized/false dispatch, replay of a consumed call/availability state, systemic corruption of authoritative evidence, or exposure of highly sensitive emergency data at a scale that defeats institutional safeguards. |
| HIGH | Failure could materially impair call routing, operator eligibility, jurisdiction enforcement, single-use state integrity, evidence authenticity, recovery, or institutional trust, but is bounded and has a defined containment path. |
| MEDIUM | Failure primarily degrades a supporting function, audit convenience, interoperability or recoverability without directly defeating emergency continuity or core authenticity controls; compensating procedures exist. |
| LOW | Limited documentation/usability/administrative issue with negligible effect on emergency continuity, authorization, state integrity, privacy or evidence validity. |
| UNASSESSED | Available evidence does not support a defensible severity determination. |

Severity is consequence-based, not a probability estimate. Assess the worst credible consequence supported by the source and architecture; do not assume a worst imaginable scenario without a causal path.

## 3. Likelihood

Use only:
- FREQUENT / LIKELY / POSSIBLE / UNLIKELY / RARE when operational exposure, incident history, testing or defensible reliability data supports the classification.
- NOT_ASSESSED when such evidence is absent.

Do not translate design uncertainty, missing specification or code existence into likelihood. No annualized probability is inferred.

## 4. Priority

| Priority | Proposed rule |
|---|---|
| P1 — Gate-critical | Must be specified, controlled or explicitly accepted before the next dependent design, integration, shadow-pilot or institutional gate. Includes credible threats to call continuity, authorization, single-use integrity, privacy or authoritative evidence. |
| P2 — Pre-integration | Must be resolved before cross-system integration or controlled operational rehearsal; no immediate current gate is blocked by the documentary baseline. |
| P3 — Planned control | Can be scheduled for a later controlled work package with an explicit owner, due gate and fallback. |
| UNASSESSED | Insufficient reviewed information to place the item. |

Priority is an action-order decision and is not computed by multiplying severity and likelihood. Any matrix or override must be expressly approved.

## 5. Required assessment record

Every rating decision must include: evidence basis, affected asset/process, initiating condition, consequence chain, existing control, residual exposure, rationale, reviewer, date and receiving gate. A proposed mitigation is not an existing control. A risk remains OPEN until objective closure evidence is verified.

## 6. Proposed review sequence

1. LAEV instructed continuation on 2026-11-29; the scale is applied provisionally in the WP-0.9 register, with final acceptance still pending.
2. Review the nine WP-0.8 residual risk records against the scale.
3. Review the 79 WP-0.7 gap-risk records individually.
4. Assign priority only where a receiving gate and consequence justify it.
5. Leave likelihood NOT_ASSESSED until operational evidence exists.
6. Record all overrides and decisions in a dated decision record.

## 7. Explicit limitations

This proposal does not constitute a quantitative risk assessment, external audit, safety case, legal opinion, institutional certification or production readiness determination.


## 8. Application record

The 79 open-gap risk records have received provisional source-based severity and priority ratings. Likelihood remains NOT_ASSESSED. See `ERX-WP-0.9-RATING-DECISION-001.md` for the decision basis and limitations.


## 9. Baseline approval and implementation configurability

LAEV approved the 79 qualitative severity/provisional-priority classifications as the WP-0.9 baseline on 2026-11-29. The baseline is the controlled initial configuration, not an immutable runtime constant. Implementation may support controlled, versioned configuration of ratings, thresholds, accountable roles and review conditions. Every change must preserve the prior value and record actor, timestamp, rationale, evidence and approval reference. No configuration change may silently mark an open risk or requirement as closed. Likelihood remains NOT_ASSESSED until supported by evidence.
