#!/usr/bin/env python3
"""Check a narrow, self-reported renderer-optimization evidence record.
Offline standard library only. Never authenticates hashes, media, rights or release.
"""
import json, math, re, sys

def exact(o, fields):return isinstance(o,dict) and set(o)==set(fields.split())
def sha(s):return isinstance(s,str) and re.fullmatch(r'[0-9a-f]{64}',s) is not None
def positive_int(v):return type(v) is int and v>0
def nonneg_int(v):return type(v) is int and v>=0
def number(v):return type(v) in (int,float) and math.isfinite(v)
def text(v):return isinstance(v,str) and 0<len(v.strip())<=200
def dims(v):return isinstance(v,list) and len(v)==2 and all(positive_int(x) for x in v)
def same_names(a,b,keys):return all(a.get(k)==b.get(k) for k in keys)
def check(r):
    issues=[]
    def need(ok,code):
        if not ok and code not in issues:issues.append(code)
    if not exact(r,'schema renderer_revision counter_scope before after counter_source_sha256 matched_state_evidence_sha256 physical_fps_claim shadow materials captures claimed_visual_status review') or type(r.get('schema')) is not int or r.get('schema')!=1:
        return ['record-shape']
    need(text(r['renderer_revision']) and r['counter_scope'] in ('MAIN_INCLUDES_OFFSCREEN_EXCLUDES_SHADOW','MAIN_ONLY','ALL_PASSES') and sha(r['counter_source_sha256']),'counter-scope')
    need(r['physical_fps_claim'] is False,'physical-fps-claim')
    a,b=r['before'],r['after']
    fields='candidate_sha256 trace_sha256 scope counter_scope renderer_revision size dpr scene_key draws triangles'
    if not all(exact(x,fields) for x in (a,b)):return issues+['record-shape']
    for x in (a,b):
        need(x['counter_scope']==r['counter_scope'] and x['renderer_revision']==r['renderer_revision'],'counter-scope')
        need(sha(x['candidate_sha256']) and sha(x['trace_sha256']),'trace-identity')
        need(x['scope'] in ('SOFTWARE_BROWSER','HARDWARE_BROWSER','PHYSICAL_DEVICE','OTHER_DECLARED') and dims(x['size']) and number(x['dpr']) and x['dpr']>0 and text(x['scene_key']),'matched-comparison')
        need(positive_int(x['draws']) and positive_int(x['triangles']),'counter-values')
    need(a['candidate_sha256']!=b['candidate_sha256'] and a['trace_sha256']!=b['trace_sha256'],'trace-identity')
    need(sha(r['matched_state_evidence_sha256']) and same_names(a,b,('scope','size','dpr','scene_key')),'matched-comparison')
    if all(positive_int(x[k]) for x in (a,b) for k in ('draws','triangles')):
        need(b['draws']<=a['draws'] and b['triangles']<=a['triangles'] and (b['draws']<a['draws'] or b['triangles']<a['triangles']),'counter-reduction')
    s=r['shadow']
    if exact(s,'kind') and s['kind']=='UNCHANGED':pass
    elif exact(s,'kind static_projection_sha256 dynamic_source_sha256 unchanged_geometry_sha256 static_contains_dynamic_objects') and s['kind']=='STATIC_PLUS_LIVE_CONTACT':
        need(all(sha(s[k]) for k in ('static_projection_sha256','dynamic_source_sha256','unchanged_geometry_sha256')),'shadow-evidence')
        need(s['static_contains_dynamic_objects'] is False,'shadow-static-dynamic')
    else:need(False,'shadow-evidence')
    m=r['materials']
    if not isinstance(m,list) or len(m)>500 or (not m and isinstance(s,dict) and s.get('kind')=='UNCHANGED'):need(False,'material-record')
    else:
        for x in m:
            if exact(x,'kind asset_sha256 proof_sha256 decoded_pixels nonopaque_pixels other_alpha_sources_opaque geometry_preserved transparency_required') and x['kind']=='OPAQUE_ALPHA':
                need(sha(x['asset_sha256']) and sha(x['proof_sha256']) and positive_int(x['decoded_pixels']) and nonneg_int(x['nonopaque_pixels']) and x['nonopaque_pixels']==0 and x['other_alpha_sources_opaque'] is True and x['geometry_preserved'] is True and x['transparency_required'] is False,'alpha-authority')
            elif exact(x,'kind asset_sha256 proof_sha256 before_transmission after_transmission other_properties_preserved required_see_through') and x['kind']=='TRANSMISSION_TO_REFLECTION':
                # 0<factor<=1 is a physical-material factor range, not a universal safe threshold.
                # Whether a change preserves the intended optical effect is always a human visual decision.
                need(sha(x['asset_sha256']) and sha(x['proof_sha256']) and number(x['before_transmission']) and 0<x['before_transmission']<=1 and number(x['after_transmission']) and x['after_transmission']==0 and x['other_properties_preserved'] is True and x['required_see_through'] is False,'transmission-function')
            else:need(False,'material-record')
    c=r['captures']
    if not isinstance(c,list) or not 3<=len(c)<=200 or not all(exact(x,'progress capture_sha256 state_sha256 candidate_sha256 native_runtime') for x in c):need(False,'actual-motion-frames')
    else:
        good=all(number(x['progress']) and 0<=x['progress']<=1 and sha(x['capture_sha256']) and sha(x['state_sha256']) and x['candidate_sha256']==b['candidate_sha256'] and x['native_runtime'] is True for x in c)
        if good:
            vals=[x['progress'] for x in c]
            good=vals[0]==0 and vals[-1]==1 and vals==sorted(set(vals)) and len({x['capture_sha256'] for x in c})==len(c) and len({x['state_sha256'] for x in c})==len(c)
        need(good,'actual-motion-frames')
    rev=r['review']
    need(exact(rev,'independent verdict evidence_sha256') and rev['independent'] is True and rev['verdict']=='DIRECTION_ACCEPTED' and sha(rev['evidence_sha256']) and r['claimed_visual_status']=='DIRECTION_ACCEPTED','visual-hold')
    return issues
def main():
    if len(sys.argv)!=2:issues=['record-shape']
    else:
        try:
            with open(sys.argv[1],encoding='utf-8') as f:
                def unique(pairs):
                    o={}
                    for k,v in pairs:
                        if k in o:raise ValueError('duplicate key')
                        o[k]=v
                    return o
                issues=check(json.load(f,object_pairs_hook=unique,parse_constant=lambda v: (_ for _ in ()).throw(ValueError('non-finite'))))
        except (OSError,ValueError,TypeError,KeyError,OverflowError):issues=['record-shape']
    print(json.dumps({'status':'HOLD' if issues else 'MEASUREMENTS_CONSISTENT_ONLY','issue_codes':issues,'release_approved':False,'manual_review':['independent-actual-media-and-rights','real-device-if-required','full-gameplay-and-platform-gates']},ensure_ascii=False))
    return 1 if issues else 0
if __name__=='__main__':sys.exit(main())
