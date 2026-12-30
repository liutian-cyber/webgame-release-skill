#!/usr/bin/env python3
"""Optional narrow declaration check of first-scene readiness order, never SDK verification."""
import argparse,json,math,re
from pathlib import Path
def exact(v,keys):return isinstance(v,dict) and set(v)==set(keys.split())
def sha(v):return isinstance(v,str) and bool(re.fullmatch('[a-f0-9]{64}',v))
def integer(v):return type(v) is int and 0<=v<=2**53-1
def text(v):return isinstance(v,str) and bool(v.strip())
def check(r):
    if not exact(r,'schema candidate_sha256 environment_sha256 documented_sdk_version documented_api_verified attempt_id boot_ms first_scene reported official_pack claims_host_passed') or type(r['schema']) is not int or r['schema']!=1:return ['record-shape']
    issues=[]
    def need(ok,issue):
        if not ok and issue not in issues:issues.append(issue)
    need(sha(r['candidate_sha256']) and sha(r['environment_sha256']) and text(r['attempt_id']) and integer(r['boot_ms']),'identity')
    need(text(r['documented_sdk_version']) and r['documented_api_verified'] is True,'version-api')
    boot=r['boot_ms'];s=r['first_scene'];a=r['reported'];p=r['official_pack']
    if not exact(s,'attempt_id kind visible_ms actionable_ms real_visible real_hit_verified evidence_sha256') or not exact(p,'exit_code errors unresolved_warnings evidence_sha256') or not isinstance(a,list):return issues+['record-shape']
    need(s['attempt_id']==r['attempt_id'] and s['kind'] in ('WELCOME','FIRST_PLAYABLE','RESPONSIVE_LOADING','RESPONSIVE_RETRY') and s['real_visible'] is True and s['real_hit_verified'] is True and sha(s['evidence_sha256']) and integer(boot) and integer(s['visible_ms']) and integer(s['actionable_ms']) and boot<=s['visible_ms']<=s['actionable_ms'],'actual-first-scene')
    need(len(a)==1,'ready-once')
    for event in a:
        if not exact(event,'attempt_id method timestamp_ms measurement_ms cost_ms evidence_sha256'):
            need(False,'record-shape');continue
        need(event['attempt_id']==r['attempt_id'] and sha(event['evidence_sha256']) and integer(event['timestamp_ms']) and integer(s['actionable_ms']) and s['actionable_ms']<=event['timestamp_ms'],'ready-order')
        method=event['method']
        need(method in ('DIRECT','DEFERRED_CALLBACK'),'version-api')
        if method=='DIRECT':
            m=event['measurement_ms'];c=event['cost_ms']
            need(integer(m) and integer(s['actionable_ms']) and integer(event['timestamp_ms']) and s['actionable_ms']<=m<=event['timestamp_ms'],'ready-order')
            need(integer(boot) and integer(m) and integer(c) and m>=boot and c==m-boot,'ready-cost')
        elif method=='DEFERRED_CALLBACK':
            need(event['measurement_ms'] is None and event['cost_ms'] is None,'ready-cost')
    need(type(p['exit_code']) is int and p['exit_code']==0 and type(p['errors']) is int and p['errors']==0 and sha(p['evidence_sha256']),'official-pack')
    need(isinstance(p['unresolved_warnings'],list) and not p['unresolved_warnings'],'unresolved-warning')
    need(r['claims_host_passed'] is False,'host-claim')
    return issues
def unique(pairs):
    d={}
    for k,v in pairs:
        if k in d:raise ValueError('duplicate key')
        d[k]=v
    return d
def reject_constant(_):raise ValueError('nonfinite')
def finite_float(value):
    v=float(value)
    if not math.isfinite(v):raise ValueError('nonfinite')
    return v
def read_record(path):
    with path.open('rb') as f:raw=f.read(2_000_001)
    if len(raw)>2_000_000:raise ValueError('size')
    return json.loads(raw,object_pairs_hook=unique,parse_constant=reject_constant,parse_float=finite_float)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('record',type=Path);a=p.parse_args()
    try:issues=check(read_record(a.record))
    except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError):issues=['record-shape']
    print(json.dumps(dict(status='HOLD' if issues else 'MEASUREMENTS_CONSISTENT_ONLY',issue_codes=issues,host_compatibility_verified=False,release_approved=False,manual_review=['current-official-sdk-and-observed-pack-diagnostics','actual-first-scene-hit-and-same-attempt-time','official-preview-and-host-warnings','separate-owner-approval-and-product-gates']),ensure_ascii=False))
    return int(bool(issues))
if __name__=='__main__':raise SystemExit(main())
