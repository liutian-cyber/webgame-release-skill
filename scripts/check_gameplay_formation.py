#!/usr/bin/env python3
"""Validate a private gameplay design outline's reported structure only."""
import json,sys
from pathlib import Path

def check(d):
    issues=set(); blockers=set()
    def obj(v,name):
        if not isinstance(v,dict): issues.add(name);return {}
        return v
    def arr(v,name):
        if not isinstance(v,list) or not v: issues.add(name);return []
        return v
    def fields(row,names,code):
        ok=all(isinstance(row.get(k),str) and row[k].strip() for k in names)
        if not ok:issues.add(code)
        return ok
    def strings(v,code):
        vals=arr(v,code)
        if any(not isinstance(x,str) or not x.strip() for x in vals):issues.add(code);return []
        return vals
    d=obj(d,'record')
    if type(d.get('schema')) is not int or d.get('schema')!=1:issues.add('schema')
    a=obj(d.get('direction'),'direction')
    fields(a,('audience','player_intent','platform','budget_ceiling','prospect_evidence','stop_condition'),'direction')
    if a.get('prospect_status') not in ('hypothesis','observed','unknown'):issues.add('prospect-status')
    comp=arr(d.get('comparators'),'comparators')
    played=False
    for row in comp:
        c=obj(row,'comparator')
        fields(c,('title','identity','observation_limit'),'comparator')
        strings(c.get('evidence_refs'),'comparator-evidence')
        if c.get('access')=='HANDS_ON':
            fields(c,('normal_input','observed_result','observed_replay'),'hands-on-evidence')
            played=True
        elif c.get('access') not in ('UNAVAILABLE','REVIEW_ONLY'):issues.add('comparator-access')
    if not played:blockers.add('comparator-hands-on-unverified')
    names=[]
    for row in arr(d.get('team'),'team'):
        t=obj(row,'team')
        fields(t,('reviewer','proposal','tradeoff','objection'),'team')
        name=t.get('reviewer')
        if isinstance(name,str):names.append(name.strip().casefold())
    if len(set(names))<2 or len(set(names))!=len(names):issues.add('independent-reviewers')
    decision=obj(d.get('decision'),'decision')
    fields(decision,('selected','rationale','difference_from_comparator','dissent_resolution'),'decision')
    choices=strings(decision.get('alternatives'),'alternatives')
    if len(set(choices))<2 or decision.get('selected') not in choices:issues.add('alternatives')
    planned=strings(d.get('planned_level_ids'),'planned-levels')
    rows=arr(d.get('levels'),'levels')
    ids=[]; seen_mechanics=set()
    for row in rows:
        l=obj(row,'level')
        fields(l,('id','location','objective','new_mechanic','player_actions','resource_choices','difficulty_reason','fail_condition','retry','reward','ui_cues','reuse_rationale','success_condition'),'level-fields')
        ids.append(l.get('id'))
        m=l.get('new_mechanic')
        if isinstance(m,str):
            key=m.strip().casefold()
            if key in seen_mechanics and l.get('practice_reuse') is not True:issues.add('repeated-mechanic')
            seen_mechanics.add(key)
        if 'practice_reuse' in l and type(l['practice_reuse']) is not bool:issues.add('practice-reuse')
    if ids!=planned or len(set(planned))!=len(planned):issues.add('level-coverage')
    s=obj(d.get('first_slice'),'first-slice')
    fields(s,('level_id','onboarding','natural_completion','replay_question'),'first-slice')
    if not planned or s.get('level_id')!=planned[0]:issues.add('first-level')
    total=active=0
    for row in arr(s.get('steps'),'first-slice-steps'):
        st=obj(row,'first-slice-step');fields(st,('action',),'first-slice-step');n=st.get('seconds')
        if type(n) is not int or not 1<=n<=300 or type(st.get('meaningful')) is not bool:issues.add('duration');continue
        total+=n
        if st['meaningful']:active+=n
    if not 180<=active<=total<=300:issues.add('active-time-budget')
    gates=obj(d.get('gates'),'gates')
    for g in ('rights','art','prototype','owner_approval','platform'):
        state=gates.get(g)
        if state not in ('UNTESTED','BLOCKED','FAIL','REPORTED_PASS'):issues.add('gate-status')
        if state!='REPORTED_PASS':blockers.add(g+'-unverified')
    ads=obj(d.get('ads'),'ads')
    if ads.get('optional') is not True:issues.add('mandatory-ads')
    fields(ads,('ordinary_path','reward','failure'),'ad-fields')
    return {'status':'HOLD' if issues else 'OUTLINE_STRUCTURE_ONLY','issue_codes':sorted(issues),'declared_blockers':sorted(blockers),'implementation_authorized':False,'release_authorized':False,'evidence_authenticity_verified':False,'actual_playability_verified':False}

def pairs_unique(pairs):
    d={}
    for k,v in pairs:
        if k in d:raise ValueError('duplicate key')
        d[k]=v
    return d

def main():
    try:
        if len(sys.argv)!=2:raise ValueError('usage')
        p=Path(sys.argv[1])
        if not p.is_file() or p.stat().st_size>524288:raise ValueError('input')
        data=json.loads(p.read_text(encoding='utf-8'),object_pairs_hook=pairs_unique,parse_constant=lambda x: (_ for _ in ()).throw(ValueError('non-finite')))
        out=check(data)
    except (OSError,UnicodeError,ValueError,TypeError,RecursionError):
        out={'status':'HOLD','issue_codes':['invalid-input'],'declared_blockers':[],'implementation_authorized':False,'release_authorized':False,'evidence_authenticity_verified':False,'actual_playability_verified':False}
    print(json.dumps(out,ensure_ascii=False));return 1 if out['status']=='HOLD' else 0
if __name__=='__main__':sys.exit(main())
