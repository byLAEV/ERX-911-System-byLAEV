#!/usr/bin/env python3
"""Deterministic integrity checks for the WP-0.9 gap-risk baseline."""
import csv, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
risk=list(csv.DictReader((ROOT/"registers/risk-dependency-register.csv").open(encoding="utf-8-sig",newline="")))
links=list(csv.DictReader((ROOT/"registers/wp-0.9-child-risk-linkage.csv").open(encoding="utf-8-sig",newline="")))
gaps=[r for r in risk if r["risk_id"].startswith("ERX-RSK-GAP-")]
errors=[]
if len(gaps)!=79: errors.append(f"Expected 79 gap-risk rows; found {len(gaps)}")
if len({r["linked_requirement_id"] for r in gaps})!=79: errors.append("Gap-risk requirement IDs are not unique")
if len(links)!=110: errors.append(f"Expected 110 child links; found {len(links)}")
risk_ids={r["risk_id"] for r in gaps}
for r in links:
    rid=r["linked_risk_id"]
    if rid.startswith("ERX-RSK-GAP-") and rid not in risk_ids:
        errors.append(f"Orphan child risk link: {r['individual_requirement_id']} -> {rid}")
for r in gaps:
    if not all(r[k] for k in ("source","description","receiving_phase","impact_domain","closure_condition","linked_requirement_id")):
        errors.append(f"Incomplete traceability fields: {r['risk_id']}")
    if r["severity"]!="UNASSESSED" or r["likelihood"]!="NOT_ASSESSED" or r["priority"]!="UNASSESSED":
        errors.append(f"Unsupported risk score asserted: {r['risk_id']}")
if errors:
    print("WP-0.9 GAP-RISK VALIDATION: FAIL")
    print("\n".join("- "+e for e in errors))
    sys.exit(1)
print(f"WP-0.9 GAP-RISK VALIDATION: PASS — {len(gaps)} unique parent gap risks; {len(links)} child links; six no-gap dispositions excluded; no unsupported severity/likelihood/priority values.")
