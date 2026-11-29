# ERX-PHASE-0-OPEN-ITEM-DEFERRAL-REGISTER-001
## Phase 0 open-item classification and controlled deferral register

| Field | Value |
|---|---|
| Document ID | ERX-PHASE-0-OPEN-ITEM-DEFERRAL-REGISTER-001 |
| Version | 1.0.0 |
| Date | 2026-11-29 |
| Status | APPROVED PROJECT-LEVEL DEFERRAL REGISTER — NOT RISK ACCEPTANCE |
| Project authority | LAEV — Design and Project Approval Authority |
| Scope | Phase 0 exit-gate disposition and receiving-phase routing |

## 1. Purpose and governing rule

This register records matters identified during Phase 0 that are intentionally carried into their receiving work packages or phases. It distinguishes a controlled deferral from resolution, waiver, institutional acceptance, independent assurance or operational authorization.

LAEV's project-level approval controls ERX project sequencing and documentary scope only. It cannot appoint a receiving institution, qualified legal/privacy authority, independent reviewer or institutional residual-risk accepting authority. Those authorities must act separately within their competence before the relevant gate.

A deferred item remains OPEN until its receiving authority produces the specified evidence. No deferred item is represented as technically solved merely because Phase 0 is closed.

## 2. Controlled deferrals

| Deferral ID | Open item / canonical evidence | Current state | Accountable project authority | Required receiving role / authority | Receiving phase or gate | Required closure evidence |
|---|---|---|---|---|---|---|
| DEF-001 | ERX-IMPL-PROPOSAL-001; foundational source register / DOC-ISS-003 | NOT LOCATED / UNVERIFIED; absence is not inferred beyond inspected repository and supplied sources | LAEV | Source custodian / project authority | Before the first receiving deliverable that depends on this proposal; reassess at Phase 3 architecture gate | Original source located and integrity-checked, or a formally approved source disposition showing it is not required |
| DEF-002 | ERX-CONSENSUS-001 v0.1; DOC-ISS-011 | Proposal for review; not approved or operational | LAEV | Protocol owner and competent participating institutions | Phase 1 for normative decision; Phase 8 before any multi-institution coordination | Approved specification of participants, authority, validator/acceptance rules, conflicts, finality and inter-centre reconciliation, or documented exclusion from the selected deployment |
| DEF-003 | 85 source requirement candidates / 110 individual records; canonical requirements registers | Source fidelity 85/85 VERIFIED; child semantic review 110/110 VERIFIED; records remain candidates and NOT_APPROVED as normative baseline | LAEV | Normative state-model lead; competent project approval authority | Phase 1 — normative closure and state model | Explicit baseline decision on exact register versions/blobs, approved normative status, resolved scope and linked acceptance criteria |
| DEF-004 | 79 ERX-RSK-GAP records and 79 gap-linked requirements; risk register | All 79 OPEN; each has a receiving phase, mitigation proposal, closure condition and role-only unappointed execution owner | LAEV | Receiving-phase accountable lead and, where institutional, competent institutional authority | Phases 1–11 as individually recorded in `registers/risk-dependency-register.csv` | Receiving-phase specification, implementation or control evidence; named owner appointment; tests/review where required; explicit risk disposition by competent authority |
| DEF-005 | 8 ADR-001–ADR-008 | ADOPTED_SCOPE_LIMITED; implementation and institutional exclusions remain binding | LAEV | Relevant receiving-phase technical owner; institutional authority where applicable | Receiving phases specified by each ADR and its linked requirements | Evidence that the selected option satisfies its stated conditions; any deferred decision formally reopened and approved before dependent work |
| DEF-006 | 9 residual risks ERX-RSK-001–009 | OPEN; residual records now have role, impact domain, assessment boundary and receiving-phase routing; likelihood remains NOT_ASSESSED | LAEV | Role stated per risk; institutional or independent authority where specified | Phase 1, 2, 3, 5, 6, 8 and 9 as recorded per risk; ERX-RSK-009 is a roll-up of the 79 gap risks | Risk-specific evidence and competent disposition; no blanket closure by this register |
| DEF-007 | WP-0.10 institutional and functional appointments | Role model and RACI approved; individual/institution appointments remain UNASSIGNED or NOT APPOINTED | LAEV | Appointing institution, qualified professional or authorized project appointing party | Before the corresponding receiving phase, review, integration or operation begins | Written appointment and acceptance, scope, competence/authority, effective date and conflict declaration where applicable |
| DEF-008 | Independent technical assurance | Reviewer NOT_ASSIGNED; no independent audit or assurance claimed | LAEV | Independent, conflict-free technical reviewer | Phase 9 audit/recovery gate and earlier where a work package requires independent review | Named appointment, defined scope, evidence access, review report, findings and disposition |
| DEF-009 | Repository controls: PR #39, live branch protection, access roster, backup/restore, license | PR #39 OPEN/unmerged and excluded from main; live protection/access/backup evidence not established; no license inferred | LAEV | Repository administrator and independent recovery/control reviewer as appropriate | Before controlled implementation/release; backup/restore evidence before any continuity claim | PR disposition without silently merging; live settings/access evidence; successful restore exercise; explicit license decision |
| DEF-010 | WP-0.9 dependency receiving gates: 146 approved semantic dispositions and six prior cycle dispositions | 152 tokens inventoried; 146 semantic dispositions approved; receiving-gate evidence pending; six cycle tokens retain their prior joint-specification dispositions | LAEV | Each receiving-phase lead and competent institutional authority | Phase 1–11 as stated in the canonical dependency map | Evidence that each source/target is co-specified, accepted or otherwise satisfied at its receiving gate; preserve the six prior cycle dispositions and their limits |

## 3. Risk and authority safeguards

1. All 88 risks remain OPEN. Their likelihood values remain NOT_ASSESSED. The 79 gap-risk severity/priority baseline is LAEV-approved as a provisional qualitative baseline; it is not a probability estimate or a claim of mitigation effectiveness.
2. The nine WP-0.8 residual risks retain their recorded severity/priority where supported; their likelihood remains NOT_ASSESSED. ERX-RSK-009 is an aggregate pointer and must not be assigned an inferred aggregate severity.
3. LAEV is the accountable design/project authority for project-level routing and sequencing. A role-only execution owner is not an appointed person.
4. Institutional operational, legal/privacy, regulatory and residual-risk decisions remain with competent institutions or qualified authorities. This register does not accept those risks on their behalf.
5. Independent review remains NOT_PERFORMED until a distinct reviewer is appointed and a report is recorded.
6. Open PR #39 is not part of the accepted main history. Its open state is disclosed; it is not treated as a Phase 0 deliverable or merged change.
7. The absence of ERX-IMPL-PROPOSAL-001 is bounded to the inspected source/repository scope and is not proof that no copy exists elsewhere.

## 4. Phase 0 closure interpretation

The ERX-ROADMAP-001 Phase 0 criterion is that existing requirements be identified, classified and linked to a documentary source or clearly identified new decision. The canonical candidate population is source-linked and classified; source-fidelity evidence covers 85/85 candidates, individual semantic review covers 110/110 records, and unresolved gaps/decisions/dependencies are inventoried and routed.

The open items above do not become resolved by Phase 0 closure. They are controlled receiving-phase work. Phase 0 closure is therefore a project-preparation/documentary milestone only and does not certify technical implementation, security, institutional readiness, legal compliance, independent assurance, production deployment or live 911 operation.

## 5. Review and change control

Each receiving phase must revalidate its assigned entries against the then-current source registers, name its accountable execution owner before execution, update review dates and evidence references, and retain an explicit OPEN status until its closure condition is met. Changes follow ERX-VERSION-AND-CHANGE-CONTROL-001 v0.1.0.

---
End of register.
