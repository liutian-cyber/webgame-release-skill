#!/usr/bin/env python3
"""Pure task lease state transitions, no external dispatch or side effects.

Use within the master-controlled ledger or test harness. A real external
effect must be read back via the actual provider; no automatic retry here.
"""
import copy, datetime as dt, uuid

def dtm(v):
    t=dt.datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None:raise ValueError("timezone required")
    return t
def task(ledger, key):
    a=[x for x in ledger if x.get("id")==key]
    if len(a)!=1:raise ValueError("task id must be unique")
    return a[0]
def owned(t, token, now):
    l=t.get("lease") or {}
    if t["status"] not in ("running","verifying") or l.get("token")!=token or not token:
        raise ValueError("stale or absent lease")
    if dtm(l["expires_at"])<=now:raise ValueError("expired lease; reconcile former worker first")
    return l
def release_like(t):
    # Explicit declaration is mandatory: absent/unknown type is not local permission.
    external_ops={'CREATE','SUBMIT','RESUBMIT','UPLOAD','UPDATE','PUBLISH','APPEAL','SEND','POST','PROMOTE','PURCHASE','DELETE','REGISTER','CONNECT'}
    structured_write=any(isinstance(t.get(k),str) and t[k].strip().upper() in external_ops for k in ('operation','action'))
    return (t.get('task_kind') not in {'LOCAL','READ_ONLY'} or 'release_identity' in t or
            ('external_write' in t and t.get('external_write') is not False) or structured_write)

def _require_nonrelease(t):
    if release_like(t):raise ValueError("task must be explicitly LOCAL or READ_ONLY; publisher writes use typed release wrapper")

def unresolved(t):
    return bool(t.get("lease") or t.get("stale_lease") or t.get("uncertain_effect"))

def claim(ledger,key,worker,now,minutes=15):
    """General non-release task lease. Release tasks require separate platform preflight."""
    _require_nonrelease(task(ledger,key))
    return _claim(ledger,key,worker,now,minutes)

def _claim(ledger,key,worker,now,minutes=15):
    """Internal lease transition; release wrapper recomputes the platform gate first."""
    if not worker or not isinstance(minutes,int) or not 1<=minutes<=60:raise ValueError("invalid worker or lease time")
    rows=copy.deepcopy(ledger);t=task(rows,key)
    if t.get("status")!="ready" or unresolved(t):raise ValueError("not ready; reconcile prior lease/effect")
    if any(task(rows,d).get("status")!="complete" or unresolved(task(rows,d)) for d in t.get("dependencies",[])):
        raise ValueError("unmet dependency")
    lane=t.get("lane")
    if not lane or any(x is not t and x.get("lane")==lane and (x.get("status") in ("running","verifying") or unresolved(x)) for x in rows):
        raise ValueError("lane occupied or missing")
    t["owner"]=worker;t["status"]="running";t["generation"]=t.get("generation",0)+1
    t["lease"]={"token":uuid.uuid4().hex,"expires_at":(now+dt.timedelta(minutes=minutes)).isoformat()}
    t["last_update"]=now.isoformat()
    return rows,t["lease"]["token"]
def heartbeat(ledger,key,token,now,minutes=15):
    _require_nonrelease(task(ledger,key))
    return _heartbeat(ledger,key,token,now,minutes)
def _heartbeat(ledger,key,token,now,minutes=15):
    rows=copy.deepcopy(ledger);t=task(rows,key);l=owned(t,token,now)
    if not isinstance(minutes,int) or not 1<=minutes<=60:raise ValueError("invalid lease extension")
    l["expires_at"]=(now+dt.timedelta(minutes=minutes)).isoformat()
    t["last_update"]=now.isoformat()
    return rows
def finish(ledger,key,token,now,acceptance,evidence):
    _require_nonrelease(task(ledger,key))
    return _finish(ledger,key,token,now,acceptance,evidence)
def _finish(ledger,key,token,now,acceptance,evidence):
    rows=copy.deepcopy(ledger);t=task(rows,key);owned(t,token,now)
    if t.get("stale_lease") or t.get("uncertain_effect"):raise ValueError("reconcile prior unresolved effect/worker before finish")
    if not acceptance or not all(x.get("verified") is True and x.get("criterion") for x in acceptance):
        raise ValueError("unverified acceptance")
    if [x["criterion"] for x in acceptance]!=[x["criterion"] for x in t["acceptance"]]:
        raise ValueError("criteria changed during execution")
    if not any(x.get("kind") in ("independent_test","authoritative_readback","verified_artifact") and x.get("reference") for x in evidence):
        raise ValueError("missing verification evidence")
    t.update(status="complete",acceptance=acceptance,evidence=evidence,lease=None,last_update=now.isoformat())
    return rows
def expire(ledger,key,now):
    """Expiry does not make a task safe to reassign. External work may still run."""
    rows=copy.deepcopy(ledger);t=task(rows,key);l=t.get("lease")
    if not l or t["status"] not in ("running","verifying") or dtm(l["expires_at"])>now:
        raise ValueError("not expired")
    t.update(status="blocked",blocker="lease expired; prior worker/output must be reconciled",
             recovery="confirm previous worker stopped; read actual provider state before retrying",
             stale_lease=l,lease=None,last_update=now.isoformat())
    return rows
def unknown_effect(ledger,key,token,now,evidence):
    rows=copy.deepcopy(ledger);t=task(rows,key);owned(t,token,now)
    if not evidence:raise ValueError("attempt evidence required")
    t.update(status="blocked",blocker="unknown external effect",recovery="inspect authoritative provider state before deciding any retry",
             uncertain_effect=True,lease=None,stale_lease=copy.deepcopy(t["lease"]),last_update=now.isoformat())
    t["evidence"].append({"kind":"attempt_evidence","reference":evidence})
    return rows
def reconcile_ready(ledger,key,now,stopped_evidence,effect_check=None):
    _require_nonrelease(task(ledger,key))
    return _reconcile_ready(ledger,key,now,stopped_evidence,effect_check)
def _reconcile_ready(ledger,key,now,stopped_evidence,effect_check=None):
    """Manual/master verified release only; never assume unanswered equals failed."""
    rows=copy.deepcopy(ledger);t=task(rows,key)
    if t.get("status")!="blocked" or t.get("lease") or not stopped_evidence:
        raise ValueError("task not safely released")
    if t.get("uncertain_effect") and effect_check!="verified_no_effect":
        raise ValueError("uncertain side effect; need provider readback proving no effect")
    t["evidence"].append({"kind":"release_reconciliation","reference":stopped_evidence})
    t.update(status="ready",lease=None,stale_lease=None,uncertain_effect=False,last_update=now.isoformat())
    return rows

def reconcile_existing(ledger,key,now,stopped_evidence,acceptance,evidence):
    """Record an already-existing effect from authoritative readback, never retry it.

    The coordinator must authenticate the provider evidence and verify all criteria.
    If criteria remain unmet, keep the task blocked and separate corrective work.
    """
    _require_nonrelease(task(ledger,key))
    rows=copy.deepcopy(ledger);t=task(rows,key)
    if t.get("status")!="blocked" or t.get("lease") or not t.get("uncertain_effect") or not stopped_evidence:
        raise ValueError("unknown effect must be reconciled and old worker stopped")
    if not acceptance or not all(x.get("verified") is True and x.get("criterion") for x in acceptance):
        raise ValueError("unverified acceptance")
    if [x["criterion"] for x in acceptance]!=[x["criterion"] for x in t["acceptance"]]:
        raise ValueError("criteria changed during execution")
    if not any(x.get("kind")=="authoritative_readback" and x.get("reference") for x in evidence):
        raise ValueError("need authoritative readback of existing effect")
    verified=t.get("evidence",[])+[{"kind":"release_reconciliation","reference":stopped_evidence}]+copy.deepcopy(evidence)
    t.update(status="complete",acceptance=copy.deepcopy(acceptance),evidence=verified,
             lease=None,stale_lease=None,uncertain_effect=False,last_update=now.isoformat())
    return rows
