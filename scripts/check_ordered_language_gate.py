#!/usr/bin/env python3
"""Optional fictional-testable declaration checker, not evidence authentication."""
import argparse,json,math,re
from pathlib import Path
def exact(o,keys):
    return isinstance(o,dict) and set(o)==set(keys.split())
def sha(s):
    return isinstance(s,str) and bool(re.fullmatch('[a-f0-9]{64}',s))
def ident(s):
    return s.strip().casefold() if isinstance(s,str) else ''
def order(o):
    return isinstance(o,list) and len(o)==2 and all(isinstance(i,str) and i.strip() and i!='UNDO' for i in o) and len(set(o))==2
def check(r):
    issues=[]
    def need(ok,issue):
        if not ok and issue not in issues:issues.append(issue)
    if not exact(r,'schema candidate_sha256 environment_sha256 order positive negative recovery recovery_compensation_observed blind') or type(r['schema']) is not int or r['schema']!=1 or not order(r['order']):
        return ['record-shape']
    need(sha(r['candidate_sha256']) and sha(r['environment_sha256']),'identity')
    required=r['order']
    def history(p):
        if not exact(p,'events trace_sha256 final_state_sha256 settlement_granted') or not isinstance(p['events'],list) or not p['events']:
            need(False,'record-shape');return None
        need(sha(p['trace_sha256']) and sha(p['final_state_sha256']) and type(p['settlement_granted']) is bool,'record-shape')
        events=p['events']; seen=set(); hashes=set(); effective={}; last=-1
        for e in events:
            if not exact(e,'id ms action undo evidence_sha256 ordinary_ui visible_effect') or not isinstance(e['id'],str) or not e['id'].strip() or e['id'] in seen or type(e['ms']) is not int or e['ms']<=last or not sha(e['evidence_sha256']) or e['evidence_sha256'] in hashes or e['ordinary_ui'] is not True or e['visible_effect'] is not True:
                need(False,'event-history');return None
            seen.add(e['id']);hashes.add(e['evidence_sha256']);last=e['ms']
            if e['action']=='UNDO':
                if not isinstance(e['undo'],str) or e['undo'] not in effective:
                    need(False,'event-history');return None
                del effective[e['undo']]
            elif e['action'] in required and e['undo'] is None and e['action'] not in effective.values():
                effective[e['id']]=e['action']
            else:
                need(False,'event-history');return None
        return list(effective.values())
    p,n,rec=(r[k] for k in ('positive','negative','recovery'))
    a,b,c=map(history,(p,n,rec))
    if all(isinstance(x,dict) and exact(x,'events trace_sha256 final_state_sha256 settlement_granted') for x in (p,n,rec)):
        need(p['final_state_sha256']==n['final_state_sha256']==rec['final_state_sha256'],'matched-final-state')
        need(a==required and p['settlement_granted'] is True,'ordered-positive')
        need(b==required[::-1] and n['settlement_granted'] is False,'ordered-negative')
        prefix=n['events']; full=rec['events']
        prefix_ok=isinstance(prefix,list) and isinstance(full,list) and len(full)>len(prefix) and full[:len(prefix)]==prefix
        need(prefix_ok,'recovery-prefix')
        genuine_undo=prefix_ok and any(isinstance(e,dict) and e.get('action')=='UNDO' and e.get('undo') in [x.get('id') for x in prefix if isinstance(x,dict)] for e in full[len(prefix):])
        need(c==required and rec['settlement_granted'] is True and r['recovery_compensation_observed'] is True and genuine_undo,'ordered-recovery')
    else:need(False,'record-shape')
    blind=r['blind']
    if not exact(blind,'tester_id maker_id unaided layout_sha256 changed_layout_sha256 only_instruction_changed before after no_answer_cue claims_learning_gain'):
        return issues+['record-shape']
    need(bool(ident(blind['tester_id'])) and bool(ident(blind['maker_id'])) and ident(blind['tester_id'])!=ident(blind['maker_id']) and blind['unaided'] is True and sha(blind['layout_sha256']) and blind['layout_sha256']==blind['changed_layout_sha256'] and blind['only_instruction_changed'] is True and blind['no_answer_cue'] is True,'blind-contrast')
    need(blind['claims_learning_gain'] is False,'blind-semantics')
    x,y=blind['before'],blind['after']
    if not all(exact(t,'request_sha256 trace_sha256 expected_order observed_order basis basis_evidence_sha256') for t in (x,y)):
        return issues+['record-shape']
    need(all(sha(t['request_sha256']) for t in (x,y)) and x['request_sha256']!=y['request_sha256'] and x['expected_order']==required and y['expected_order']==required[::-1],'blind-contrast')
    need(all(t['observed_order']==t['expected_order'] and t['basis']=='EXPLAINED_BEFORE_FEEDBACK' and sha(t['basis_evidence_sha256']) for t in (x,y)) and x['basis_evidence_sha256']!=y['basis_evidence_sha256'],'blind-semantics')
    traces=[t.get('trace_sha256') for t in (p,n,rec,x,y) if isinstance(t,dict)]
    need(len(traces)==5 and all(map(sha,traces)) and len(set(traces))==5,'trace-identity')
    return issues
def unique(pairs):
    result={}
    for key,value in pairs:
        if key in result:raise ValueError('duplicate')
        result[key]=value
    return result
def reject_constant(_):
    raise ValueError('nonfinite')
def finite_float(value):
    result=float(value)
    if not math.isfinite(result):raise ValueError('nonfinite')
    return result
def read_record(path):
    with path.open('rb') as f:
        raw=f.read(2_000_001)
    if len(raw)>2_000_000:raise ValueError('size')
    return json.loads(raw,object_pairs_hook=unique,parse_constant=reject_constant,parse_float=finite_float)
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('record',type=Path)
    args=parser.parse_args()
    try:issues=check(read_record(args.record))
    except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError):issues=['record-shape']
    print(json.dumps(dict(status='HOLD' if issues else 'MEASUREMENTS_CONSISTENT_ONLY',issue_codes=issues,owner_delivery_approved=False,release_approved=False,learning_gain_verified=False,manual_review=['same-frozen-candidate-owner-and-semantic-reports','original-visible-events-undo-compensation-and-replay','unchanged-layout-blind-language-contrast-and-reason','exclude-tool-waits-under-existing-owner-gates']),ensure_ascii=False))
    return int(bool(issues))
if __name__=='__main__':raise SystemExit(main())
