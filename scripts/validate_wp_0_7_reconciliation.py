#!/usr/bin/env python3
"""WP-0.7 structural, child-phase and gap-applicability reconciliation gate."""
from __future__ import annotations
import csv,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(name):
    with (ROOT/name).open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
def main():
    try:
        parents=read("registers/requirements-traceability.csv")
        children=read("registers/requirement-identification-register.csv")
        phases=read("registers/wp-0.7-individual-phase-allocation.csv")
        criteria=read("registers/wp-0.7-individual-verification-mapping.csv")
        phase_reviews=read("registers/wp-0.7-individual-phase-review.csv")
        gap_reviews=read("registers/wp-0.7-individual-gap-applicability.csv")
        gap_text=(ROOT/"docs/phase-0/ERX-WP-0.7-PENDING-SPECIFICATION-REGISTER-001.md").read_text(encoding="utf-8")
    except Exception as exc:
        print("WP-0.7 RECONCILIATION: BLOCKED",exc);return 1
    errors=[]
    if len(parents)!=85 or len(children)!=110:errors.append("Expected 85 source candidates and 110 individual records.")
    for name,rows in [("phase allocation",phases),("verification mapping",criteria),("phase review",phase_reviews),("gap applicability",gap_reviews)]:
        if len(rows)!=110:errors.append(f"Expected 110 rows in {name}; found {len(rows)}.")
    open_ids=set();nogap_ids=set()
    for line in gap_text.splitlines():
        if not line.startswith("| ERX-REQ-"):continue
        rid=line.split("|")[1].strip()
        if "OPEN — SPECIFIED / ROUTED, NOT CLOSED" in line:open_ids.add(rid)
        if "NO_GAP_WITH_EVIDENCE — candidate scope only" in line:nogap_ids.add(rid)
    if len(open_ids)!=79 or len(nogap_ids)!=6 or open_ids&nogap_ids or len(open_ids|nogap_ids)!=85:
        errors.append("Gap inventory must be exactly 79 OPEN plus 6 no-gap candidate dispositions.")
    p={x["requirement_id"]:x for x in parents};c={x["individual_requirement_id"]:x for x in children}
    maps=[]
    for rows in [phases,criteria,phase_reviews,gap_reviews]:
        m={x["individual_requirement_id"]:x for x in rows};maps.append(m)
        if set(m)!=set(c):errors.append("A child register does not exactly match all 110 individual IDs.")
    if len(p)!=85 or len(c)!=110 or set(p)!=open_ids|nogap_ids:errors.append("Canonical IDs are duplicated or gap coverage differs.")
    if errors:
        print("WP-0.7 RECONCILIATION: BLOCKED")
        for e in errors:print("-",e)
        return 1
    ph,vr,pr,gr=maps
    for cid,ch in c.items():
        pid=ch["parent_candidate_id"];parent_row=p.get(pid)
        if not parent_row:errors.append(f"{cid}: missing parent {pid}");continue
        target=parent_row["assigned_phase"];a=ph[cid];v=vr[cid];r=pr[cid];g=gr[cid]
        if a["parent_candidate_id"]!=pid or a["inherited_primary_phase"]!=target:errors.append(f"{cid}: phase parent/target mismatch")
        if a["allocation_status"]!="PRELIMINARY — NOT_APPROVED" or a["child_phase_review"]!="INHERITED — CHILD SCOPE REVIEW REQUIRED":errors.append(f"{cid}: phase approval boundary changed")
        if r["parent_candidate_id"]!=pid or r["assigned_primary_phase"]!=target or not r["review_basis"]:errors.append(f"{cid}: child phase review incomplete")
        if r["review_status"] not in ["REVIEWED — ATOMIC PARENT/CHILD ALIGNMENT; PRELIMINARY ONLY","REVIEWED — CHILD SCOPE AND INHERITANCE; PRELIMINARY ONLY"]:errors.append(f"{cid}: invalid phase review status")
        if v["parent_candidate_id"]!=pid or v["source_id"]!=ch["source_id"] or v["source_version"]!=ch["source_version"] or v["source_locator"]!=ch["source_locator"] or v["individual_statement"]!=ch["individual_requirement_statement"]:errors.append(f"{cid}: verification lineage mismatch")
        if v["approval_status"]!="NOT_APPROVED_BY_WP-0.7":errors.append(f"{cid}: verification approval boundary changed")
        expected="OPEN — SPECIFIED / ROUTED, NOT CLOSED" if pid in open_ids else "NO_GAP_WITH_EVIDENCE — CANDIDATE SCOPE ONLY"
        app="APPLIES — PARENT GAP LINKED; CHILD-SPECIFIC CLOSURE REQUIRED" if pid in open_ids else "NO_ADDITIONAL_CHILD_GAP — ATOMIC PARENT SCOPE"
        if g["parent_candidate_id"]!=pid or g["parent_gap_status"]!=expected or g["child_gap_applicability"]!=app:errors.append(f"{cid}: gap applicability does not match parent disposition")
        if g["review_status"]!="REVIEWED — APPLICABILITY MAPPED; NO GAP CLOSED":errors.append(f"{cid}: invalid gap review status")
        if g["accountable_owner"]!="LAEV — accountable design authority" or g["phase_execution_owner"]!="TO_BE_DESIGNATED_BY_LAEV":errors.append(f"{cid}: owner authority boundary mismatch")
    if errors:
        print("WP-0.7 RECONCILIATION: BLOCKED")
        for e in errors:print("-",e)
        return 1
    print("WP-0.7 RECONCILIATION: PASS")
    print("85 source candidates; 110 individual records; 110 child phase reviews; 110 child gap-applicability mappings.")
    print("79 gaps remain OPEN; 6 no-gap dispositions; no gap closed and no baseline approved.")
    return 0
if __name__=="__main__":sys.exit(main())
