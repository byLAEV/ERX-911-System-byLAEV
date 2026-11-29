# ERX-VERSION-AND-CHANGE-CONTROL-001
## Project Version Planning, Change Review and Documentary Continuity

| Field | Value |
|---|---|
| Document ID | ERX-VERSION-AND-CHANGE-CONTROL-001 |
| Version | 0.1.0 |
| Date | 2026-11-29 |
| Status | APPROVED — LAEV, 2026-11-29 |
| Work package | WP-0.11 |
| Design and approval authority | LAEV |

## 1. Purpose and precedence
This procedure establishes project-wide change control, version planning, review, approval, history retention and documentary continuity. It supplements, but does not replace, the approved ERX-DOCUMENT-CONTROL-001 (WP-0.4) and ERX-REPOSITORY-GOVERNANCE-001 (WP-0.5). The approved document hierarchy and exact LAEV decisions govern any conflict. This working procedure cannot silently amend them.

## 2. Version principles
1. Document ID is persistent; version identifies a controlled revision.
2. Use semantic versions for controlled documents: MAJOR for incompatible approved meaning/scope changes; MINOR for approved additive/material baseline changes; PATCH for non-substantive corrections.
3. Working drafts may use 0.x.y. Version 1.0.0 requires explicit approval of the exact revision.
4. Software, API, schema and protocol versions may use separate policies; this procedure does not force document version semantics onto binaries or protocol state versions.
5. Never erase an approved baseline. Supersession is explicit and preserves the prior revision.
6. Git commit SHA identifies content; it is not substantive approval.
7. Document metadata, catalogue and approval record must agree for a controlled release.

## 3. Change classes
| Class | Description | Minimum review |
|---|---|---|
| EDITORIAL | Typographical/formatting correction without semantic effect | Author review; commit record |
| DOCUMENTARY | New document, metadata, cross-reference, index or register | Traceability and consistency review |
| REQUIREMENT | Requirement meaning, source interpretation, allocation or acceptance criteria | Source fidelity, impact analysis, LAEV decision |
| ARCHITECTURE | Protocol states, UTXO lifecycle, invariants, interfaces or ADR disposition | Cross-document impact, technical review, LAEV decision |
| SECURITY / SAFETY | Threat model, keys, trust, event integrity, emergency workflow or safety boundary | Security/safety review and explicit approval; independent review where required |
| OPERATIONAL / INSTITUTIONAL | Institutional responsibilities, telecom/CAD, dispatch or operational authority | Competent institution authorization; LAEV alone is insufficient |
| REGISTER / RISK | Risk, dependency, decision, requirement or evidence register | Referential-integrity validation and linked rationale/evidence |

## 4. Change lifecycle
1. Request: assign change ID; identify requester, date, affected IDs/paths/versions and outcome.
2. Classify the change and its authority/review requirements.
3. Analyze impact on sources, requirements, ADRs, UTXOs/states, interfaces, tests, risks, dependencies, institutions and downstream phases; record no-impact findings.
4. Propose on a dedicated branch and reviewable PR; do not silently overwrite an approved baseline.
5. Obtain role-appropriate technical, security, safety, institutional or independent review. Record unassigned reviewers as NOT_ASSIGNED.
6. LAEV decides project baselines within project authority. Institutional/regulatory decisions require the competent external authority.
7. Integrate the reviewed PR; capture PR number, merge commit, changed paths and validation status.
8. Release by updating version/status and the document register; link approval to the exact commit.
9. Retain prior versions, rejected proposals, comments and evidence.

## 5. Required change record
Each entry in registers/change-log.md records change ID; request date/requester; affected IDs/paths; prior version or baseline commit; class/rationale; impact analysis; reviewers/status; decision authority/date; PR and merge SHA; resulting version; validation evidence/result; and deferred conditions with owner, due date and fallback. Unknown values are NOT_RECORDED, NOT_ASSIGNED or NOT_APPLICABLE, never inferred.

## 6. Approval and emergency changes
No merge, CI pass or author assertion substitutes for approval. Changes to approved normative requirements, architecture decisions, security boundaries or institutional/operational responsibilities require an explicit decision by the competent authority. Emergency corrections still require a change ID, impact assessment, prompt review and retrospective approval.

## 7. Registers and continuity
- registers/document-register.csv is the canonical document catalogue.
- registers/change-log.md records change history and approval traceability.
- Requirement, decision, risk, dependency and evidence registers remain authoritative for their subjects.
- Preserve stable IDs, source references, row status and version metadata.
- A change-log entry does not replace an approval record or technical evidence.
- Rejected, withdrawn and superseded versions remain discoverable through Git history and explicit references.

## 8. GitHub controls
Controlled workflow: change request → dedicated branch → reviewable PR → applicable validation → explicit approval → merge → register/version update. Live branch-protection and permission configuration must be verified separately. This document does not claim branch protection or access reconciliation.

## 9. Limitations and approval
This procedure is approved by LAEV as a project-level documentary control baseline; see ERX-WP-0.11-LAEV-APPROVAL-AND-ACCEPTANCE-001 v1.0.0. It does not appoint reviewers, change GitHub permissions, prove backup/restore, authorize protocol/software changes, establish institutional acceptance or authorize Phase 1/production.
| Authority | Decision | Status | Date |
|---|---|---|---|
| LAEV | Approve version/change-control baseline | APPROVED | 2026-11-29 | See ERX-WP-0.11-LAEV-APPROVAL-AND-ACCEPTANCE-001 v1.0.0 |
| Independent reviewer | Review procedure | NOT_ASSIGNED | — | No independent review claimed |
---
End of ERX-VERSION-AND-CHANGE-CONTROL-001