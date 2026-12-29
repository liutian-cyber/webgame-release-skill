#!/usr/bin/env python3
"""Offline, original post-launch funnel triage. No network, accounts or writes."""
import argparse
import datetime as dt
import json
import re
import sys
from decimal import Decimal

STAGES = ("impressions","clicks","launches","qualified_plays","ad_impressions")
STATES = {"draft","uploaded","review","approved","creator_published","qualification","public_verified","indexed_verified","distribution_verified","unknown"}
ALLOWED = {"title_alias","platform","build","state","day","utc_offset","period_kind","period_complete","observed_at","source_kind","aligned_ctr","aligned_qualification","metrics"}
METRIC_FIELDS = set(STAGES) | {"average_seconds","estimated_revenue","settled_revenue","received_revenue","currency"}
def validate(r):
    errors=[]
    if not isinstance(r,dict): return ["row must be an object"]
    if set(r) != ALLOWED: errors.append("row fields must be exact; never include account/user data")
    for k in ("title_alias","platform","build"):
        if not isinstance(r.get(k),str) or not r[k].strip() or len(r[k])>80:
            errors.append(k+" must be a nonempty short alias")
    if not isinstance(r.get("state"),str) or r["state"] not in STATES: errors.append("unknown release state")
    try:
        day=r.get("day")
        if not isinstance(day,str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}",day): raise ValueError()
        dt.date.fromisoformat(day)
    except (ValueError,TypeError): errors.append("day must be YYYY-MM-DD")
    offset=r.get("utc_offset")
    if not isinstance(offset,str) or not re.fullmatch(r"[+-](0[0-9]|1[0-4]):[0-5][0-9]",offset) or (offset[1:3]=="14" and offset[-2:]!="00"):
        errors.append("utc_offset must be explicit +/-HH:MM within 14 hours")
    try:
        if not dt.datetime.fromisoformat(r.get("observed_at","").replace("Z","+00:00")).tzinfo: raise ValueError()
    except (AttributeError,ValueError,TypeError): errors.append("observed_at must include timezone")
    if not isinstance(r.get("period_kind"),str) or r["period_kind"] not in ("calendar_day","platform_day","rolling","unknown"):
        errors.append("period_kind invalid")
    if not isinstance(r.get("source_kind"),str) or r["source_kind"] not in ("platform","qa","synthetic","unknown"): errors.append("source_kind invalid")
    for k in ("period_complete","aligned_ctr","aligned_qualification"):
        if type(r.get(k)) is not bool: errors.append(k+" must be bool")
    m=r.get("metrics")
    if not isinstance(m,dict): return errors+["metrics must be object"]
    if set(m)!=METRIC_FIELDS: errors.append("all metric fields required; missing=JSON null")
    for k in STAGES:
        n=m.get(k)
        if n is not None and (type(n) is not int or n<0): errors.append(k+" must be nonnegative integer or null")
    for k in ("average_seconds","estimated_revenue","settled_revenue","received_revenue"):
        n=m.get(k)
        if n is not None and (type(n) not in (int,float) or n<0 or not Decimal(str(n)).is_finite()):
            errors.append(k+" must be finite nonnegative number or null")
    currency=m.get("currency")
    if currency is not None and (not isinstance(currency,str) or not re.fullmatch(r"[A-Z]{3}",currency)):
        errors.append("currency must be ISO-style three uppercase letters or null")
    if any(m.get(k) is not None for k in ("estimated_revenue","settled_revenue","received_revenue")) and currency is None:
        errors.append("money metrics require currency")
    if not errors:
        for flag,n,d in (("aligned_ctr","clicks","impressions"),("aligned_qualification","qualified_plays","launches")):
            if r[flag] and m[n] is not None and m[d] is not None and m[n]>m[d]:
                errors.append("aligned funnel count exceeds denominator: "+n)
    return errors

def decide(r):
    errors=validate(r)
    if errors: return {"valid":False,"errors":errors}
    m=r["metrics"]; result={"valid":True,"scope":r["period_kind"],"source_kind":r["source_kind"],"rates":{},"actions":[]}
    if r["source_kind"]!="platform":
        result["actions"].append("NOT LIVE PLAYER EVIDENCE: "+r["source_kind"])
    if r["period_kind"]!="calendar_day" or not r["period_complete"]:
        result["actions"].append("Do not call this a complete local-day result.")
    if r["state"] not in ("public_verified","indexed_verified","distribution_verified"):
        result["actions"].append("Verify official player entry before claiming public launch.")
    for flag,n,d,label,min_n in (("aligned_ctr","clicks","impressions","ctr",100),("aligned_qualification","qualified_plays","launches","qualified_share",30)):
        numerator,denominator=m[n],m[d]
        if not r[flag] or numerator is None or denominator in (None,0):
            result["rates"][label]=None
            continue
        rate=numerator/denominator
        result["rates"][label]=round(rate,4)
        if denominator<min_n:
            result["actions"].append(label+": insufficient sample for rate threshold")
        elif label=="ctr" and rate<.02:
            result["actions"].append("Investigate listing/cover/placement; starter heuristic only")
        elif label=="qualified_share" and rate<.5:
            result["actions"].append("Investigate activation/loading/first action/ads; no causal claim")
    if m["qualified_plays"] is None or m["qualified_plays"]<30:
        result["actions"].append("Insufficient qualified-play sample for duration verdict.")
    if any(x is not None for x in (m["estimated_revenue"],m["settled_revenue"],m["received_revenue"])):
        result["actions"].append("Keep estimated, settled and received money separate.")
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument("path");p.add_argument("--strict",action="store_true")
    args=p.parse_args()
    try:
        with open(args.path,encoding="utf-8") as f:
            rows=json.load(f,parse_constant=lambda x: (_ for _ in ()).throw(ValueError("nonfinite JSON")))
    except (OSError,ValueError) as e: p.error(str(e))
    if not isinstance(rows,list): p.error("file must contain a list")
    output=[decide(r) for r in rows]
    print(json.dumps(output,ensure_ascii=False,indent=2))
    return 1 if args.strict and any(not r["valid"] for r in output) else 0
if __name__=="__main__": sys.exit(main())
