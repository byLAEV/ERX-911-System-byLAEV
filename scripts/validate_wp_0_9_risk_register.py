#!/usr/bin/env python3
"""Validate WP-0.9 risk population, source linkage and rating boundaries."""
import csv,pathlib,sys
R=pathlib.Path(__file__).resolve().parents[1]
risk=list(csv.DictReader((R/"registers/risk-dependency-register.csv").open(encoding="utf-8-sig",newline="")))
links=list(csv.DictReader((R/"registers/wp-0.9-child-risk-linkage.csv").open(encoding="utf-8-sig",newline="")))
gaps=[x for x in risk if x["risk_id"].startswith("ERX-RSK-GAP-")]
errors=[]
if len(risk)!=88: errors.append(f"Expected 88 total risks; found {len(risk)}")
if len(gaps)!=79: errors.append(f"Expected 79 gap risks; found {len(gaps)}")
if len({x["linked_requirement_id"] for x in gaps})!=79: errors.append("Gap requirement IDs are not unique")
if len(links)!=110: errors.append(f"Expected 110 child links; found {len(links)}")
for x in gaps:
 for k in ("source","impact","mitigation","closure_condition","existing_controls","control_evidence","residual_exposure","review_date","required_owner_role","rating_rationale"):
  if not x.get(k): errors.append(f"{x['risk_id']} missing {k}")
 if x["severity"] not in ("CRITICAL","HIGH","MEDIUM","LOW"): errors.append(f"Invalid severity {x['risk_id']}: {x['severity']}")
 if x["likelihood"]!="NOT_ASSESSED": errors.append(f"Unsupported likelihood asserted for {x['risk_id']}")
 if x["priority"] not in ("P1_PROVISIONAL","P2_PROVISIONAL","P3_PROVISIONAL"): errors.append(f"Invalid provisional priority {x['risk_id']}: {x['priority']}")
 if x["status"]!="OPEN": errors.append(f"Gap risk improperly closed: {x['risk_id']}")
if errors:
 print("WP-0.9 RISK REGISTER: FAIL");print("\n".join(errors));sys.exit(1)
print(f"WP-0.9 RISK REGISTER: PASS — {len(risk)} total risks; {len(gaps)} source-linked provisional qualitative assessments; 110 child links; likelihood not invented; all gaps remain OPEN.")
