#!/usr/bin/env python3
"""Optional offline declaration consistency only; never authenticates or approves art."""
import json, math, re, sys, unicodedata
from pathlib import Path

def finite(n): return type(n) in (int,float) and math.isfinite(n)
def digest(v): return isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v) is not None
def name(v): return isinstance(v,str) and 0<len(v.strip())<=120
def semantic_key(v):
    if not name(v) or any(unicodedata.category(c) in ('Cc','Cf') for c in v):return None
    return ' '.join(unicodedata.normalize('NFKC',v).casefold().split()) or None
def shape(v,keys): return isinstance(v,dict) and set(v)==set(keys.split())
def vector(v,n): return isinstance(v,list) and len(v)==n and all(finite(x) for x in v)
def rect(v): return vector(v,4) and v[0]<v[2] and v[1]<v[3]
def inside(a,b): return b[0]<=a[0]<a[2]<=b[2] and b[1]<=a[1]<a[3]<=b[3]
def reject_constant(_): raise ValueError('invalid number')
def unique_object(items):
    out={}
    for k,v in items:
        if k in out: raise ValueError('duplicate field')
        out[k]=v
    return out
def check(v):
    issues=set()
    if not shape(v,'candidate_sha256 scope viewport_css comparison_context_sha256 states anchor_tolerance_css contact labels independent_review_sha256'):return {'record-shape'}
    scope=v['scope']; isolated=scope=='ISOLATED_ASSET'
    if scope not in ('ISOLATED_ASSET','INTEGRATED_SOFTWARE_VIEWPORT','INTEGRATED_PHYSICAL_DEVICE'):issues.add('scope')
    if not all(digest(v[k]) for k in ('candidate_sha256','comparison_context_sha256','independent_review_sha256')):issues.add('evidence')
    size=v['viewport_css'];valid_size=vector(size,2) and all(type(x) is int and 0<x<=10000 for x in size)
    if not valid_size:issues.add('viewport')
    tol=v['anchor_tolerance_css']
    if not finite(tol) or not 0<=tol<=4:issues.add('anchor-tolerance')
    rows=v['states'];states=[];expected=[];crops=[];frames=[];traces=[];anchors=[]
    if not isinstance(rows,list) or not 2<=len(rows)<=100: issues.add('states')
    else:
        for r in rows:
            if not shape(r,'state expected_visual observed_visual visual_crop_sha256 frame_sha256 anchor_css non_target_stable distinguishable_without_label action_trace_sha256'):
                issues.add('state-shape');continue
            sk,ek=semantic_key(r['state']),semantic_key(r['expected_visual'])
            if sk is None or ek is None or r['expected_visual']!=r['observed_visual']:issues.add('state-mapping')
            else: states.append(sk);expected.append(ek)
            if not digest(r['visual_crop_sha256']) or not digest(r['frame_sha256']):issues.add('state-evidence')
            else:crops.append(r['visual_crop_sha256']);frames.append(r['frame_sha256'])
            tr=r['action_trace_sha256']
            if not digest(tr):
                if not isolated or tr is not None:issues.add('state-evidence')
            else:traces.append(tr)
            if r['non_target_stable'] is not True or r['distinguishable_without_label'] is not True:issues.add('state-visible')
            if not vector(r['anchor_css'],2) or not valid_size or not all(0<=x<limit for x,limit in zip(r['anchor_css'],size)):issues.add('anchor-drift')
            else:anchors.append(r['anchor_css'])
        if any(len(set(a))!=len(rows) for a in (states,expected,crops,frames)):issues.add('state-identity')
        if not isolated and len(set(traces))!=len(rows):issues.add('state-evidence')
        if anchors and finite(tol) and any(math.dist(a,b)>tol for i,a in enumerate(anchors) for b in anchors[i+1:]):issues.add('anchor-drift')
    c=v['contact']
    if c is not None:
        if not shape(c,'applicable contact_observed occlusion_observed frame_sha256 review_sha256'):issues.add('contact')
        elif c['applicable'] is True:
            if c['contact_observed'] is not True or c['occlusion_observed'] is not True or not digest(c['frame_sha256']) or not digest(c['review_sha256']):issues.add('contact')
        elif c['applicable'] is False:
            if c['contact_observed'] is not None or c['occlusion_observed'] is not None or c['frame_sha256'] is not None or not digest(c['review_sha256']):issues.add('contact')
        else:issues.add('contact')
    elif not isolated:issues.add('contact')
    labels=v['labels']
    if not isinstance(labels,list) or len(labels)>200 or (not isolated and not labels):issues.add('labels')
    else:
        for r in labels:
            if not shape(r,'role text_rect_css clip_rect_css visible readable frame_sha256'):issues.add('labels');continue
            if not name(r['role']) or r['visible'] is not True or r['readable'] is not True or not digest(r['frame_sha256']):issues.add('labels')
            a,b=r['text_rect_css'],r['clip_rect_css']
            if not rect(a) or not rect(b) or not valid_size or not inside(a,b) or not inside(a,[0,0,*size]):issues.add('label-clip')
    return issues

def main():
    try:
        if len(sys.argv)!=2:raise ValueError()
        p=Path(sys.argv[1])
        if p.stat().st_size>1024*1024:raise ValueError()
        v=json.loads(p.read_text(encoding='utf-8'),parse_constant=reject_constant,object_pairs_hook=unique_object)
        issues=check(v)
    except (OSError,ValueError,TypeError,RecursionError,OverflowError):issues={'invalid-record'}
    if issues:
        print('HOLD',','.join(sorted(issues)));return 1
    print('CONSISTENT DECLARATIONS ONLY; declared scope='+v['scope']+'; not authenticated or approved; independent review, earlier gates and rights still required');return 0
if __name__=='__main__':sys.exit(main())
