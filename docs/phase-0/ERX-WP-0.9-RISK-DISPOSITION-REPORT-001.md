# ERX-WP-0.9-RISK-DISPOSITION-REPORT-001

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Date | 2026-11-29 |
| Status | DISPOSITION BASELINE — OPEN RISKS RETAINED |
| Work package | WP-0.9 — Risk and Dependency Register |
| Canonical source | `registers/risk-dependency-register.csv` |

## 1. Executive disposition

All 88 risk records have a controlled disposition. The 79 WP-0.7 gap risks have source-linked consequence, qualitative severity, provisional priority, mitigation proposal, required receiving role, closure condition and residual exposure. The nine WP-0.8 residual risks retain their prototype/documentary limitations and mitigation actions.

**Disposition is not closure.** All 79 gap risks and all nine residual risks remain OPEN. Likelihood remains NOT_ASSESSED. Proposed mitigations are not credited as existing controls, and no mitigation effectiveness is claimed.

## 2. Population and rating baseline

| Measure | Result |
|---|---:|
| Total risk records | 88 |
| WP-0.8 residual risks | 9 |
| WP-0.7 parent-gap risks | 79 |
| Child applicability links | 110 |
| CRITICAL gap risks | 22 |
| HIGH gap risks | 53 |
| MEDIUM gap risks | 4 |
| P1_PROVISIONAL | 64 |
| P2_PROVISIONAL | 15 |
| OPEN risk records | 88 |
| Likelihood assessments | 0 — NOT_ASSESSED |

The severity and provisional-priority classifications for all 79 gap risks were approved by LAEV as the 2026-11-29 baseline. This is a qualitative consequence classification, not a probability estimate or institutional acceptance of operational risk.

## 3. Disposition of the nine WP-0.8 residual risks

| Risk ID | Disposition | Required receiving action / closure evidence |
|---|---|---|
| ERX-RSK-001 | OPEN — PRODUCTION AUTHENTICATION DEFERRED | Replace prototype boolean authorization with institution-controlled credentials, signatures, revocation and independent verification; test authorized/unauthorized cases. |
| ERX-RSK-002 | OPEN — SINGLE-AUTHORITY BOUNDARY | Preserve the explicit SQLite single-authority limitation. Define multi-authority topology, failure model and reconciliation before any multi-center claim; adversarial tests required. |
| ERX-RSK-003 | OPEN — LIVE OTS NOT IMPLEMENTED | Implement and test asynchronous submission, retry, proof persistence, update and independent verification; pending must never be called anchored. |
| ERX-RSK-004 | OPEN — PRODUCTION DATA/CRYPTO PROFILE DEFERRED | Approve versioned schemas, canonicalization, domain separation, digest and signature envelope; cross-implementation test vectors required. |
| ERX-RSK-005 | OPEN — INSTITUTIONAL PRIVACY CONTROLS REQUIRED | Approve data classification, minimization, access, retention, audit and correction policy; verify against representative manifests. |
| ERX-RSK-006 | OPEN — TELECOM/CAD NOT INTEGRATED | Use controlled test environment and institution-approved interface/fallback exercise; no live emergency connection without authority. |
| ERX-RSK-007 | OPEN — AUTHORITATIVE AGENT AVAILABILITY NOT INTEGRATED | Specify authoritative readiness source, freshness/lease, expiry, revocation, stale-state behavior and single assignment; test busy/offline/recovery cases. |
| ERX-RSK-008 | OPEN — INDEPENDENT AUDIT NOT PERFORMED | Appoint competent independent reviewer, define scope and evidence package, receive report and disposition findings. |
| ERX-RSK-009 | OPEN — WP-0.7 GAP POPULATION TRACKED | All 79 gaps are now individually linked to risks, children, receiving phases and dependency tokens. Keep open until semantic dispositions are approved and all references/owners are reconciled; then close only by recorded decision. |

## 4. Disposition of the 79 gap risks

The authoritative individual list remains in `docs/phase-0/ERX-WP-0.9-RISK-TREATMENT-COMPLETION-MATRIX-001.md`; detailed source, mitigation, control evidence, residual exposure, review date, role and closure condition remain in the canonical CSV.

Every gap risk receives this treatment:
1. Retain OPEN until its receiving phase approves the linked specification/decision.
2. Preserve severity and provisional priority baseline; likelihood stays NOT_ASSESSED until operational data exists.
3. Treat `NOT_EVIDENCED_IN_ACCEPTED_WP-0.7_BASELINE` as an evidence-boundary statement, not proof that no external/informal control exists.
4. Do not count proposed mitigation as an existing control or verified reduction of exposure.
5. Require appointed receiving-phase owner, evidence-backed implementation/verification, residual exposure review and LAEV closure decision.
6. Keep any risk affecting call admission, single consumption, concurrency, institutional identity, operator availability, privacy, OTS independence, continuity, transfer or recovery as a release gate until its acceptance criteria are met.

## 5. Risk treatment and escalation

| Condition | Required treatment |
|---|---|
| CRITICAL / P1_PROVISIONAL | Must be addressed in the receiving phase before that phase releases dependent implementation or operation. No risk acceptance by an unappointed role. |
| HIGH / P1_PROVISIONAL | Must have a specified control, test evidence and accountable receiving authority before dependent release. |
| HIGH / P2_PROVISIONAL | Must be resolved before the corresponding verifier, integration, testing, pilot or homologation gate. |
| MEDIUM / P1_PROVISIONAL | Must be included in the early specification gate and have a documented test or bounded deferral. |
| Likelihood NOT_ASSESSED | Do not calculate or imply risk probability; collect exposure/incident/reliability data when operationally available. |
| No named institutional owner | Keep role-only mapping; escalate appointment to WP-0.10 and receiving institution. |
| No institutional control evidence | Mark NOT_EVIDENCED; obtain policy/configuration/test evidence before institutional acceptance. |
| Residual exposure not accepted | Keep OPEN; no production, live routing, dispatch or shadow-pilot authorization follows from this report. |

## 6. Appointment and authority boundary

The role fields are accountable receiving-role requirements, not named appointments. LAEV's design-authority rating approval does not appoint an emergency center, telecom provider, privacy authority, regulator, operational risk owner or independent auditor. No institution is represented as having accepted ERX or its residual risks.

## 7. Result

The documentary disposition of all 88 risk records is complete as a controlled working baseline. Risk closure is **0/88**. All 88 remain OPEN; likelihood is NOT_ASSESSED; independent assurance and institutional appointments remain outstanding. This report does not authorize implementation, production deployment, emergency call routing, dispatch, institutional integration or shadow operation.
