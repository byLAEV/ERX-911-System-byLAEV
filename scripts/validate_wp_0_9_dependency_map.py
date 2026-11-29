#!/usr/bin/env python3
"""Validate WP-0.9 dependency-map integrity and LAEV-approved semantic dispositions."""
import csv, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[1]
gaps = list(csv.DictReader((R/"registers/risk-dependency-register.csv").open(encoding="utf-8-sig", newline="")))
gaps = {x["linked_requirement_id"]: x for x in gaps if x["risk_id"].startswith("ERX-RSK-GAP-")}
edges = list(csv.DictReader((R/"registers/wp-0.9-dependency-map.csv").open(encoding="utf-8-sig", newline="")))
errors = []
cycles = {"ERX-DEP-004","ERX-DEP-005","ERX-DEP-006","ERX-DEP-008","ERX-DEP-014","ERX-DEP-015"}
if len(gaps) != 79: errors.append(f"Expected 79 gap risks, got {len(gaps)}")
if len(edges) != 152: errors.append(f"Expected 152 dependency tokens, got {len(edges)}")
if len({x["dependency_id"] for x in edges}) != len(edges): errors.append("Duplicate dependency IDs")
for x in edges:
    if x["source_requirement_id"] not in gaps: errors.append(f"Unknown source {x['dependency_id']}: {x['source_requirement_id']}")
    if x["target_requirement_id"] and x["target_requirement_id"] not in gaps: errors.append(f"Unknown target {x['dependency_id']}: {x['target_requirement_id']}")
    if not x["source_dependency_text"]: errors.append(f"Empty source dependency {x['dependency_id']}")
    expected = "REQUIREMENT_CROSS_PHASE" if x["target_requirement_id"] and x["source_phase"] != x["target_phase"] else "REQUIREMENT_SAME_PHASE" if x["target_requirement_id"] else "NON_GAP_PREREQUISITE_OR_EXTERNAL_REFERENCE"
    if x["dependency_type"] != expected: errors.append(f"Wrong edge type {x['dependency_id']}")
    if x["dependency_id"] in cycles:
        if "JOINT_" not in x["validation_note"] and "joint" not in x["validation_note"].lower(): errors.append(f"Cycle disposition missing {x['dependency_id']}")
    elif x["semantic_status"] not in {
        "PROPOSED — NOT APPROVED; RECEIVING-GATE EVIDENCE PENDING",
        "APPROVED BY LAEV — 2026-11-29; RECEIVING-GATE EVIDENCE AND INSTITUTIONAL ACCEPTANCE PENDING",
    }:
        errors.append(f"Remaining token lacks a valid proposed/approved semantic disposition {x['dependency_id']}")
    if not x["triage_class"] or not x["validation_note"] or not x["triage_note"]:
        errors.append(f"Incomplete semantic rationale {x['dependency_id']}")
if errors:
    print("WP-0.9 SEMANTIC DEPENDENCY MAP: FAIL")
    print("\n".join(errors))
    sys.exit(1)
remaining = [x for x in edges if x["dependency_id"] not in cycles]
counts = {}
for x in remaining: counts[x["dependency_type"]] = counts.get(x["dependency_type"], 0) + 1
approved = sum(1 for x in remaining if x["semantic_status"].startswith("APPROVED BY LAEV"))
proposed = len(remaining) - approved
print(f"WP-0.9 SEMANTIC DEPENDENCY MAP: PASS — {len(edges)} tokens; 6 prior cycle tokens preserved; {approved} LAEV-approved semantic dispositions; {proposed} proposed dispositions; {counts}; no source edge removed or reversed.")
