#!/usr/bin/env python3
"""Offline reported diagnostic record validation; no browser, GPU, device or release certification."""
import json,math,re,sys
from pathlib import Path

def summarize(times):
    diffs=sorted(b-a for a,b in zip(times,times[1:]))
    if not diffs:return dict(interval_count=0,p50_ms=None,p95_ms=None,max_ms=None,over_50ms=None,over_100ms=None)
    # nearest-rank, record actual callback intervals, not frame-delivery timing
    def pct(p):return round(diffs[math.ceil(len(diffs)*p)-1],6)
    return dict(interval_count=len(diffs),p50_ms=pct(.5),p95_ms=pct(.95),max_ms=round(diffs[-1],6),over_50ms=sum(x>50 for x in diffs),over_100ms=sum(x>100 for x in diffs))

def check(d):
    issues=set();blocks=set()
    def obj(v,c):
        if not isinstance(v,dict):issues.add(c);return {}
        return v
    def text(v):return isinstance(v,str) and bool(v.strip())
    def num(v):return type(v) in (int,float) and math.isfinite(v) and v>=0
    def digest(v):return isinstance(v,str) and re.fullmatch(r'[0-9a-f]{64}',v) is not None
    def enum(v,opts,code):
        if v not in opts:issues.add(code)
    def boolean(row,keys,code):
        for k in keys:
            if type(row.get(k)) is not bool:issues.add(code)
    def need(row,keys,c):
        if not all(text(row.get(k)) for k in keys):issues.add(c)
    d=obj(d,'record')
    if type(d.get('schema')) is not int or d.get('schema')!=1:issues.add('schema')
    identity=obj(d.get('identity'),'identity')
    if not digest(identity.get('build_sha256')):issues.add('build-identity')
    need(identity,('route','environment','browser','input','viewport','starting_state','render_settings'),'identity')
    def tied(name):
        row=obj(d.get(name),name)
        if obj(row.get('identity'),name+'-identity')!=identity:issues.add(name+'-identity')
        return row
    h=obj(d.get('helper'),'helper')
    enum(h.get('scope'),('EXACT_CANDIDATE','PUBLIC_2D_AUXILIARY','UNKNOWN'),'helper-scope')
    if h.get('scope')!='EXACT_CANDIDATE':blocks.add('helper-scope')
    caps=('authorized','same_build_access','browser_ready','input_ready','artifact_readback')
    boolean(h,caps,'helper-capability')
    if any(h.get(k)is not True for k in caps):blocks.add('helper-capability')
    devices=('PHYSICAL_ANDROID','DESKTOP_GPU','DESKTOP_SOFTWARE','UNKNOWN')
    enum(h.get('device_class'),devices,'device-class')
    enum(d.get('target_device'),devices,'target-device')
    if h.get('device_class')=='UNKNOWN' or d.get('target_device')=='UNKNOWN' or h.get('device_class')!=d.get('target_device'):blocks.add('target-device-not-matched')
    cold=tied('cold');enum(cold.get('cache'),('COLD',),'cold-cache')
    statuses=('OBSERVED','TIMEOUT','BLOCKED','NOT_TESTED')
    enum(cold.get('status'),statuses,'cold-status')
    if cold.get('status')=='OBSERVED':need(cold,('network_evidence',),'cold-network-evidence')
    else:blocks.add('cold-network-unverified')
    def timed(name):
        row=tied(name);enum(row.get('cache'),('WARM',),name+'-cache')
        enum(row.get('status'),statuses,name+'-status')
        n=row.get('window_ms')
        if not num(n) or n>120000:issues.add(name+'-window');n=0
        if row.get('status')=='OBSERVED' and n<12000:issues.add(name+'-window')
        enum(row.get('state_transition'),('OBSERVED','UNOBSERVED'),name+'-state')
        return row,n
    run,window=timed('runtime')
    enum(run.get('capture'),('OFF',),'runtime-capture')
    if run.get('status')!='OBSERVED':blocks.add('runtime-incomplete')
    if run.get('state_transition')!='OBSERVED':blocks.add('runtime-state-unverified')
    if run.get('status')=='OBSERVED':need(run,('input_evidence','error_evidence'),'runtime-evidence')
    def times_ok(ts,w):
        return isinstance(ts,list) and len(ts)<=20000 and all(num(t) and t<=w for t in ts) and all(a<b for a,b in zip(ts,ts[1:]))
    ts=run.get('callback_ms')
    if not times_ok(ts,window):issues.add('callback-timestamps');ts=[]
    if len(ts)<2:blocks.add('callback-cadence-insufficient')
    g=obj(run.get('gpu_timing'),'gpu-timing')
    enum(g.get('support'),('SUPPORTED','UNSUPPORTED','UNKNOWN','DISJOINT'),'gpu-support')
    samples=g.get('samples_ms')
    if g.get('support')=='SUPPORTED':
        if not isinstance(samples,list) or not samples or len(samples)>20000 or not all(num(x) for x in samples):issues.add('gpu-samples')
    elif samples is not None:issues.add('gpu-samples')
    vis,vwindow=timed('visual')
    if vis.get('status')!='OBSERVED' or vis.get('state_transition')!='OBSERVED':blocks.add('visual-unverified')
    if vis.get('status')=='OBSERVED':
        if not isinstance(vis.get('native_resolution'),str) or re.fullmatch(r'[1-9][0-9]{0,4}x[1-9][0-9]{0,4}',vis['native_resolution']) is None:issues.add('native-resolution')
        need(vis,('decoded_review',),'decoded-review')
    frames=vis.get('frames')
    if not isinstance(frames,list) or len(frames)>20000 or any(not isinstance(f,dict) or not digest(f.get('sha256')) for f in frames):
        issues.add('frame-evidence');frames=[]
    fts=[f.get('t_ms') for f in frames]
    if not times_ok(fts,vwindow):issues.add('frame-timestamps');fts=[]
    distinct=len({f['sha256'] for f in frames})
    if distinct<2:blocks.add('visual-insufficient-distinct')
    return {'status':'HOLD' if issues else 'DIAGNOSTIC_RECORD_ONLY','issue_codes':sorted(issues),'declared_blockers':sorted(blocks),'callback_metrics':summarize(ts),'capture_frame_count':len(fts),'capture_distinct_frames':distinct,'capture_max_interval_ms':round(max(b-a for a,b in zip(fts,fts[1:])),6) if len(fts)>1 else None,'release_authorized':False,'gpu_cause_established':False,'physical_device_verified':False,'actual_presented_fps_verified':False,'visual_quality_verified':False}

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
        if not p.is_file() or p.stat().st_size>2097152:raise ValueError('input')
        d=json.loads(p.read_text(encoding='utf-8'),object_pairs_hook=pairs_unique,parse_constant=lambda x: (_ for _ in ()).throw(ValueError('non-finite')))
        out=check(d)
    except (OSError,UnicodeError,ValueError,TypeError,RecursionError,OverflowError):
        out={'status':'HOLD','issue_codes':['invalid-input'],'declared_blockers':[],'callback_metrics':summarize([]),'capture_frame_count':0,'capture_distinct_frames':0,'capture_max_interval_ms':None,'release_authorized':False,'gpu_cause_established':False,'physical_device_verified':False,'actual_presented_fps_verified':False,'visual_quality_verified':False}
    print(json.dumps(out,ensure_ascii=False));return 1 if out['status']=='HOLD' else 0
if __name__=='__main__':sys.exit(main())
