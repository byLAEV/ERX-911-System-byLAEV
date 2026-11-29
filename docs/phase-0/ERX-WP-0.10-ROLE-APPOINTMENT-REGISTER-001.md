# ERX-WP-0.10 — Governance Role and Appointment Register

| Field | Value |
|---|---|
| Document ID | ERX-WP-0.10-ROLE-APPOINTMENT-REGISTER-001 |
| Version | 1.0.0 |
| Status | CONTROLLED REGISTER — APPOINTMENTS NOT EVIDENCED |
| Work package | WP-0.10 — Governance and Responsibilities |
| Project | ERX-911-System-byLAEV |
| Design and project authority | LAEV |
| Date | 2026-11-29 |

## 1. Purpose

This register converts the role definitions in ERX-GOVERNANCE-MODEL-001 and registers/governance-raci.csv into an auditable appointment-control record. It does not appoint a person or institution. A role is not an appointment, and a RACI assignment is not proof of authority.

## 2. Appointment register

| Role / authority | Scope | Current appointment status | Required appointment evidence | Interim control |
|---|---|---|---|---|
| Design and Project Approval Authority — LAEV | Project scope, design baseline, project-level work-package decisions | RECORDED — project authority | Exact LAEV decision/approval record linked to version or commit | Authority limited to project decisions; no institutional authority implied |
| Protocol owner | Protocol specification, invariants, state model and transition contracts | UNASSIGNED | Named individual, accepted scope, competence/authority statement, effective date | Work remains design documentation; no operational protocol approval |
| Software owner | Software architecture, implementation and change proposals | UNASSIGNED | Named individual, accepted scope, repository access basis, effective date | No production implementation authorization |
| Security owner | Security architecture, threat model and security controls | UNASSIGNED | Named individual, competence evidence, conflict declaration and scope | Security claims remain unverified absent review evidence |
| Validation/test owner | Test strategy, conformance evidence and test execution | UNASSIGNED | Named executor, method, environment, version, evidence and result | Tests must identify actual executor; automated CI is not independent assurance |
| Institutional operations owner | Emergency-service workflow, dispatch/CAD integration and operational procedures | NOT APPOINTED — RECEIVING INSTITUTION REQUIRED | Written appointment/authorization by the competent receiving 911 institution | No institutional workflow approval, integration, call routing or operation |
| Privacy/legal/compliance owner | Jurisdictional privacy, retention, disclosure and regulatory assessment | UNASSIGNED — QUALIFIED AUTHORITY REQUIRED | Named accountable professional/office, jurisdiction, scope and written acceptance | No legal or regulatory compliance claim |
| Independent technical reviewer | Independent review of specified artifacts and evidence | NOT ASSIGNED | Named reviewer, defined scope, access to evidence, independence/conflict declaration, findings and disposition | No independent review or assurance claimed |
| Risk owner | Treatment and monitoring of a specific risk | UNASSIGNED PER RISK unless register says otherwise | Risk ID, named owner, authority, treatment, review date and evidence | All risks remain open unless the authoritative risk register records otherwise |
| Residual-risk accepting authority | Acceptance of specified residual exposure | NOT APPOINTED / NOT EVIDENCED | Competent named authority, explicit risk IDs, rationale, duration, fallback and review date | LAEV project authority does not accept institutional residual risks |

## 3. Appointment acceptance protocol

Each appointment record must contain:
1. Unique appointment ID.
2. Exact role and bounded scope.
3. Person or institution's legal/organizational identity as appropriate.
4. Evidence that the appointing party has authority to make the appointment.
5. Written acceptance by the appointee.
6. Effective date, term or review date, and revocation/succession mechanism.
7. Competence and conflict-of-interest declaration where relevant.
8. Related RACI activities, risks, requirements and deliverables.
9. Repository evidence reference and immutable revision.

Incomplete appointments remain UNASSIGNED or PENDING_EVIDENCE; they must not be promoted by inference.

## 4. Separation of authority

- LAEV retains design and project-level approval authority as already recorded.
- Receiving 911 institutions alone determine their operational ownership, institutional integration and authorization within their jurisdiction.
- Qualified legal/privacy authorities determine professional assessments within their competence.
- Independent assurance requires a reviewer distinct from the author/implementer for the reviewed scope.
- Risk acceptance must be made by the authority competent for that risk; project-level design authority is not a substitute.

## 5. Release conditions for WP-0.10

The governance model may be considered documentary-complete when:
- The governance model, approval classes, review/comment procedure and RACI are internally consistent.
- This appointment register identifies all roles and explicitly records missing appointments.
- Every RACI A/R assignment is scoped and does not imply an appointment where none exists.
- The governance baseline receives LAEV's explicit approval of an exact version.
- Any independent review is described accurately as pending unless completed with evidence.

Institutional appointments may remain outstanding as explicit limitations only if the acceptance decision says so and no operational authority is inferred. This documentary acceptance cannot authorize institutional integration or operation.

## 6. Current determination

**Role definitions:** DOCUMENTED.  
**Role-based responsibility matrix:** DOCUMENTED.  
**Individual/institution appointments:** NOT EVIDENCED except LAEV's existing project-level authority.  
**Independent reviewer:** NOT ASSIGNED.  
**Governance baseline approval:** PENDING LAEV exact-version approval.  
**WP-0.10:** IN_PROGRESS — appointment-control register prepared; formal governance approval and any applicable appointments remain open.

---
End of register.
