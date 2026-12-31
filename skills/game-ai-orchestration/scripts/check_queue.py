#!/usr/bin/env python3
"""Offline orchestration task ledger validation and triage; no network or mutations."""
import argparse, datetime as dt, json, re, sys
from pathlib import Path
from lease_gate import release_like, unresolved

STATES = {"ready","running","verifying","blocked","external_wait","complete","cancelled"}
OUTCOMES = {"success","retryable_failure","permission_required","service_unavailable","no_response","no_progress"}
def nonempty(v): return isinstance(v,str) and bool(v.strip())
def instant(s):
    if not isinstance(s,str): raise ValueError("time required")
    t=dt.datetime.fromisoformat(s.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t
def safe_time(v):
    try:return instant(v)
    except (ValueError,TypeError):return None
def check(data, asof):
    errors=[]; actions=[]; tasks={}
    if not isinstance(data,list): return {"valid":False,"errors":["ledger must be an array"],"actions":[]}
    lanes={}
    for i,t in enumerate(data):
        label=f"row {i+1}"
        if not isinstance(t,dict):errors.append(label+": task must be object");continue
        k=t.get("id")
        if not nonempty(k) or not re.fullmatch(r"[a-zA-Z0-9-]+",k) or k in tasks:errors.append(label+": invalid or duplicate task ID");continue
        tasks[k]=t
        kind=t.get('task_kind')
        if kind not in {'LOCAL','READ_ONLY','PUBLISHER_WRITE'}:errors.append(k+": explicit task_kind required")
        elif kind=='PUBLISHER_WRITE' and (not isinstance(t.get('release_identity'),dict) or set(t['release_identity'])!={'studio','platform','account','family','build_sha256','operation'}):errors.append(k+": publisher write needs exact release_identity")
        elif kind!='PUBLISHER_WRITE' and release_like(t):errors.append(k+": local/read-only conflicts with structured external write fields")
        for f in ("goal","owner","deliverable","next_action"):
            if not nonempty(t.get(f)):errors.append(k+": missing "+f)
        st=t.get("status")
        if st not in STATES:errors.append(k+": invalid status");continue
        if st in ("complete","cancelled","ready") and unresolved(t):errors.append(k+": unresolved operation/lease cannot be ready or terminal")
        for f in ("last_update","next_check"):
            if safe_time(t.get(f)) is None:errors.append(k+": invalid "+f)
        deadline=t.get("deadline")
        if deadline is not None and safe_time(deadline) is None:errors.append(k+": invalid deadline")
        ev=t.get("evidence")
        if not isinstance(ev,list) or any(not isinstance(x,dict) or not nonempty(x.get("reference")) or not nonempty(x.get("kind")) for x in ev): errors.append(k+": evidence items require kind and reference");ev=[]
        ac=t.get("acceptance")
        if not isinstance(ac,list) or not ac or any(not isinstance(x,dict) or not nonempty(x.get("criterion")) or type(x.get("verified")) is not bool for x in ac):errors.append(k+": missing explicit acceptance criteria");ac=[]
        if st=="complete" and (not ac or not all(x["verified"] for x in ac) or not any(x.get("kind") in ("independent_test","authoritative_readback","verified_artifact") for x in ev)): errors.append(k+": completion requires all criteria and verified evidence")
        if st=="ready" and not nonempty(t.get("lane")):errors.append(k+": ready task needs a work lane before claim")
        if st in ("running","verifying") or unresolved(t):
            lane=t.get("lane")
            if not nonempty(lane):errors.append(k+": active task needs owned lane")
            elif lane in lanes:errors.append(k+": shared active lane conflicts with "+lanes[lane])
            else:lanes[lane]=k
        if st=="blocked" and (not nonempty(t.get("blocker")) or not nonempty(t.get("recovery"))): errors.append(k+": blocked task requires evidence-grounded recovery")
        if st=="external_wait" and (not any(x.get("kind") in ("submission_receipt","send_receipt","authoritative_readback") for x in ev) or not nonempty(t.get("recovery"))):errors.append(k+": external wait needs actual receipt and next decision")
        attempts=t.get("attempts",[])
        if not isinstance(attempts,list):errors.append(k+": attempts must be array");continue
        last={}
        for n,a in enumerate(attempts):
            if not isinstance(a,dict) or not nonempty(a.get("route")) or a.get("outcome") not in OUTCOMES or not nonempty(a.get("evidence")): errors.append(k+": invalid attempt "+str(n));continue
            route=a["route"];previous=last.get(route)
            if previous and previous["outcome"]!="success" and not nonempty(a.get("changed_condition")):errors.append(k+": repeated failed route without changed condition: "+route)
            last[route]=a
    for k,t in tasks.items():
        deps=t.get("dependencies",[])
        if not isinstance(deps,list) or any(not isinstance(x,str) or x not in tasks or x==k for x in deps) or len(deps)!=len(set(deps)):errors.append(k+": invalid dependencies");continue
        st=t.get("status")
        open_deps=[x for x in deps if tasks[x].get("status")!="complete"]
        if st in ("running","verifying","complete") and open_deps: errors.append(k+": active or complete despite unmet dependency")
        due=safe_time(t.get("next_check")) ; deadline=safe_time(t.get("deadline"))
        if st in ("complete","cancelled"): continue
        if deadline and deadline<=asof:actions.append({"id":k,"action":"deadline_due","detail":t.get("next_action")})
        if st=="ready" and not open_deps and t.get("lane") not in lanes:actions.append({"id":k,"action":"release_preflight_required" if "release_identity" in t else "release_identity_required" if release_like(t) else "ready_for_owner","detail":t["next_action"]})
        elif st=="ready":continue
        elif due and due<=asof:actions.append({"id":k,"action":"check_now" if st in ("running","verifying","external_wait") else "resolve_or_replan","detail":t.get("next_action")})
    # Kahn's algorithm detects dependency cycles without recursive traversal.
    deps={k:set(d for d in t.get("dependencies",[]) if isinstance(d,str) and d in tasks)
          if isinstance(t.get("dependencies",[]),list) else set() for k,t in tasks.items()}
    incoming={k:len(v) for k,v in deps.items()}; outgoing={k:[] for k in tasks}
    for k,ds in deps.items():
        for d in ds:outgoing[d].append(k)
    pending=[k for k,n in incoming.items() if not n]; processed=0
    while pending:
        k=pending.pop();processed+=1
        for child in outgoing[k]:
            incoming[child]-=1
            if not incoming[child]:pending.append(child)
    if processed!=len(tasks): errors.append("dependency cycle detected; no claims until repaired")
    if errors: actions=[]
    return {"valid":not errors,"errors":errors,"count":len(tasks),"states":{s:sum(t.get("status")==s for t in tasks.values()) for s in sorted(STATES)},"actions":actions,"limitation":"Structural ledger only; inspect artifacts and authoritative receipts. No tasks dispatched or external operations performed."}
def main():
    p=argparse.ArgumentParser();p.add_argument("ledger",type=Path);p.add_argument("--as-of",required=True);args=p.parse_args()
    result=check(json.loads(args.ledger.read_text()),instant(args.as_of))
    print(json.dumps(result,ensure_ascii=False,indent=2));return 0 if result["valid"] else 1
if __name__=="__main__": sys.exit(main())
