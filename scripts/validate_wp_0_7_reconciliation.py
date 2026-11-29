#!/usr/bin/env python3
"""Deterministic cross-register reconciliation for WP-0.7 phase/criterion maps.

Checks structural consistency only. PRELIMINARY allocations remain unapproved;
this script does not close specification gaps or approve the WP-0.7 baseline.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRACE = ROOT / "registers/requirements-traceability.csv"
IDENTITY = ROOT / "registers/requirement-identification-register.csv"
PHASE = ROOT / "registers/wp-0.7-individual-phase-allocation.csv"
VERIFY = ROOT / "registers/wp-0.7-individual-verification-mapping.csv"
EXPECTED_PARENTS = 85
EXPECTED_CHILDREN = 110


def read(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def audit() -> list[str]:
    errors: list[str] = []
    try:
        parents, children, phases, criteria = (
            read(TRACE), read(IDENTITY), read(PHASE), read(VERIFY)
        )
    except (OSError, csv.Error) as exc:
        return [f"Cannot read reconciliation registers: {exc}"]

    if len(parents) != EXPECTED_PARENTS:
        errors.append(f"Expected {EXPECTED_PARENTS} source candidates; found {len(parents)}.")
    if len(children) != EXPECTED_CHILDREN:
        errors.append(f"Expected {EXPECTED_CHILDREN} individual records; found {len(children)}.")
    if len(phases) != EXPECTED_CHILDREN:
        errors.append(f"Expected {EXPECTED_CHILDREN} child phase rows; found {len(phases)}.")
    if len(criteria) != EXPECTED_CHILDREN:
        errors.append(f"Expected {EXPECTED_CHILDREN} child verification rows; found {len(criteria)}.")

    parent_ids = [r.get("requirement_id", "").strip() for r in parents]
    child_ids = [r.get("individual_requirement_id", "").strip() for r in children]
    if not all(parent_ids) or len(set(parent_ids)) != len(parent_ids):
        errors.append("Source candidate IDs are missing or duplicated.")
    if not all(child_ids) or len(set(child_ids)) != len(child_ids):
        errors.append("Individual requirement IDs are missing or duplicated.")

    parent_by_id = {r["requirement_id"].strip(): r for r in parents}
    phase_by_id = {r.get("individual_requirement_id", "").strip(): r for r in phases}
    criteria_by_id = {r.get("individual_requirement_id", "").strip(): r for r in criteria}
    child_by_id = {r.get("individual_requirement_id", "").strip(): r for r in children}

    for row in parents:
        rid = row.get("requirement_id", "<missing>")
        phase = (row.get("assigned_phase") or "").strip()
        basis = (row.get("phase_assignment_basis") or "").strip()
        if not phase or phase.startswith("UNALLOCATED") or "PENDING" in phase.upper():
            errors.append(f"{rid}: source candidate has no assigned primary phase.")
        if not basis or basis == "Phase allocation pending approved roadmap mapping":
            errors.append(f"{rid}: phase allocation basis is missing or stale.")

    if set(phase_by_id) != set(child_by_id):
        errors.append("Child phase register IDs do not exactly match the 110 individual records.")
    if set(criteria_by_id) != set(child_by_id):
        errors.append("Child verification mapping IDs do not exactly match the 110 individual records.")

    for cid, child in child_by_id.items():
        parent_id = (child.get("parent_candidate_id") or "").strip()
        parent = parent_by_id.get(parent_id)
        phase = phase_by_id.get(cid)
        criterion = criteria_by_id.get(cid)
        if not parent:
            errors.append(f"{cid}: parent candidate {parent_id!r} does not resolve.")
            continue
        if not phase or not criterion:
            continue

        expected_phase = (parent.get("assigned_phase") or "").strip()
        if (phase.get("parent_candidate_id") or "").strip() != parent_id:
            errors.append(f"{cid}: phase allocation parent does not match identification register.")
        if (phase.get("inherited_primary_phase") or "").strip() != expected_phase:
            errors.append(f"{cid}: child phase differs from its canonical parent's phase.")
        if (criterion.get("parent_candidate_id") or "").strip() != parent_id:
            errors.append(f"{cid}: verification mapping parent does not match identification register.")

        for field in ("source_id", "source_version", "source_locator"):
            if (criterion.get(field) or "").strip() != (child.get(field) or "").strip():
                errors.append(f"{cid}: verification mapping {field} differs from child identification.")
        if (criterion.get("individual_statement") or "").strip() != (child.get("individual_requirement_statement") or "").strip():
            errors.append(f"{cid}: verification mapping statement differs from child identification.")
        for field in ("parent_verification_criterion", "parent_verification_method"):
            if not (criterion.get(field) or "").strip():
                errors.append(f"{cid}: missing {field}.")

        # These statuses are intentionally preliminary: the gate verifies their
        # consistency and must never promote them to approved/accepted.
        if (phase.get("allocation_status") or "").strip() != "PRELIMINARY — NOT_APPROVED":
            errors.append(f"{cid}: child phase allocation approval boundary changed.")
        if (phase.get("child_phase_review") or "").strip() != "INHERITED — CHILD SCOPE REVIEW REQUIRED":
            errors.append(f"{cid}: child-specific phase review must remain visibly pending.")
        if (criterion.get("approval_status") or "").strip() != "NOT_APPROVED_BY_WP-0.7":
            errors.append(f"{cid}: verification mapping approval boundary changed.")

    return errors


def main() -> int:
    errors = audit()
    if errors:
        print("WP-0.7 CROSS-REGISTER RECONCILIATION: BLOCKED")
        print(f"Findings: {len(errors)}")
        for error in errors:
            print(f"- {error}")
        return 1
    print("WP-0.7 CROSS-REGISTER RECONCILIATION: PASS")
    print("85/85 source candidates have assigned preliminary phases.")
    print("110/110 child phase and verification mappings match their canonical parents.")
    print("All child allocations and criteria remain explicitly PRELIMINARY / NOT APPROVED.")
    print("This structural gate does not close the 79 gaps or approve the WP-0.7 baseline.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
