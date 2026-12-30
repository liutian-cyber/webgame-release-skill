#!/usr/bin/env python3
"""Optional consistency checker for local split-license character LOD declarations."""
import json,re,sys,unicodedata
from pathlib import Path
ROLES={'face','eyes','hands','joints'}
SCOPES=('ISOLATED_ASSET','INTEGRATED_SOFTWARE_VIEWPORT','INTEGRATED_PHYSICAL_DEVICE')
def sha(v):return isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v) is not None
def key(v):
    if not isinstance(v,str) or len(v)>240 or any(unicodedata.category(c) in ('Cc','Cf') for c in v):return None
    return ' '.join(unicodedata.normalize('NFKC',v).casefold().split()) or None
def obj(v,fields):return isinstance(v,dict) and set(v)==set(fields.split())
def integer(v):return type(v) is int and 0<=v<=10**9
def size(v):return isinstance(v,list) and len(v)==2 and all(type(n) is int and 0<n<=16384 for n in v)
def box(v,sz,display,min_css):
    if not size(sz) or not size(display) or not size(min_css) or not isinstance(v,list) or len(v)!=4 or not all(integer(n) for n in v):return False
    x,y,w,h=v
    return w>0 and h>0 and x+w<=sz[0] and y+h<=sz[1] and not (x==0 and y==0 and [w,h]==sz) and w*display[0]>=min_css[0]*sz[0] and h*display[1]>=min_css[1]*sz[1]
def unique(pairs):
    d={}
    for k,v in pairs:
        if k in d:raise ValueError()
        d[k]=v
    return d
def reject(_):raise ValueError()
def check(v):
    err=set()
    if not obj(v,'scope physical_device tool asset_inventory source_sha256 candidate_sha256 loader_evidence_sha256 source_triangles candidate_triangles source_immutable animated_claim runtime_animation_count motion_evidence_sha256 use_case_plan_sha256 planned_roles comparisons'):
        return {'record-shape'}
    scope=v['scope']
    if scope not in SCOPES:err.add('scope')
    dev=v['physical_device']
    if scope=='INTEGRATED_PHYSICAL_DEVICE':
        if not obj(dev,'device_identity_sha256 session_sha256 device_evidence_sha256') or not all(sha(dev[k]) for k in ('device_identity_sha256','session_sha256','device_evidence_sha256')):err.add('device-evidence')
        elif len(set(dev.values()))!=3:err.add('device-evidence')
    elif dev is not None:err.add('device-evidence')
    t=v['tool']
    if not obj(t,'version official_release_evidence code_license code_license_evidence bundled_asset_license bundled_license_evidence local_authoring tool_code_in_runtime claims_all_output_cc0 output_scope'):err.add('tool-record')
    else:
        if not key(t['version']) or not all(sha(t[k]) for k in ('official_release_evidence','code_license_evidence','bundled_license_evidence')):err.add('tool-license')
        if t['code_license']!='GPL-3.0-or-later' or t['bundled_asset_license']!='CC0-1.0':err.add('tool-license')
        if t['local_authoring'] is not True or t['tool_code_in_runtime'] is not False or t['claims_all_output_cc0'] is not False or t['output_scope']!='GRAPHICAL_DATA_ONLY':err.add('tool-separation')
    a=v['asset_inventory'];ids=[]
    if not isinstance(a,list) or not 1<=len(a)<=200:err.add('asset-rights')
    else:
        for r in a:
            if not obj(r,'asset_id origin license license_evidence commercial_rights_reviewed attribution_evidence'):err.add('asset-rights');continue
            aid=key(r['asset_id']);lic=key(r['license'])
            if aid is None:err.add('asset-identity')
            else:ids.append(aid)
            if not lic or lic in {'unknown','pending','none','n/a','unlicensed','unresolved','not reviewed','unspecified'} or not sha(r['license_evidence']) or r['commercial_rights_reviewed'] is not True:err.add('asset-rights')
            origin=r['origin']
            if origin not in ('BUNDLED_CC0','ORIGINAL','THIRD_PARTY'):err.add('asset-rights')
            elif origin=='BUNDLED_CC0' and r['license']!='CC0-1.0':err.add('asset-rights')
            elif origin=='ORIGINAL' and r['license']!='PROJECT_OWNED_REVIEWED':err.add('asset-rights')
            elif origin=='THIRD_PARTY':
                if r['license'] not in ('CC0-1.0','CC-BY-4.0','CC-BY-3.0','CC-BY-2.5','CC-BY-2.0','CC-BY-1.0'):err.add('asset-rights')
                if r['license']!='CC0-1.0' and not sha(r['attribution_evidence']):err.add('asset-rights')
            if r['attribution_evidence'] is not None and not sha(r['attribution_evidence']):err.add('asset-rights')
        if len(ids)!=len(set(ids)):err.add('asset-identity')
    if any(not sha(v[k]) for k in ('source_sha256','candidate_sha256','loader_evidence_sha256','use_case_plan_sha256')) or v['source_sha256']==v['candidate_sha256'] or v['source_immutable'] is not True:err.add('master-evidence')
    if not integer(v['source_triangles']) or not integer(v['candidate_triangles']) or not 0<v['candidate_triangles']<v['source_triangles']:err.add('lod-count')
    n=v['runtime_animation_count'];m=v['motion_evidence_sha256']
    if type(v['animated_claim']) is not bool or not integer(n) or (v['animated_claim'] and (n==0 or not sha(m))) or (m is not None and not sha(m)):err.add('animation-scope')
    roles=v['planned_roles'];rows=v['comparisons'];reviewed=set();plan={}
    if not isinstance(roles,list) or len(roles)!=4:err.add('roi-coverage')
    else:
        for r in roles:
            if not obj(r,'role expected_visible min_display_css plan_evidence_sha256') or not isinstance(r['role'],str) or r['role'] not in ROLES or type(r['expected_visible']) is not bool or not size(r['min_display_css']) or min(r['min_display_css'])<4 or not sha(r['plan_evidence_sha256']):err.add('roi-coverage');continue
            if r['role'] in plan:err.add('roi-coverage')
            plan[r['role']]=r
    if set(plan)!=ROLES or any(not plan.get(x,{}).get('expected_visible') for x in ('face','eyes')):err.add('roi-coverage')
    if not isinstance(rows,list) or not 1<=len(rows)<=100:err.add('comparison')
    else:
        for row in rows:
            if not obj(row,'before_context_sha256 after_context_sha256 before_frame_sha256 after_frame_sha256 actual_scope device_session_sha256 viewport_css before_native_px after_native_px review_sha256 regions'):err.add('comparison');continue
            if row['actual_scope']!=scope or row['actual_scope'] not in SCOPES:err.add('comparison-scope')
            if scope=='INTEGRATED_PHYSICAL_DEVICE':
                if not isinstance(dev,dict) or not sha(row['device_session_sha256']) or row['device_session_sha256']!=dev.get('session_sha256'):err.add('device-evidence')
            elif row['device_session_sha256'] is not None:err.add('device-evidence')
            if not sha(row['before_context_sha256']) or row['before_context_sha256']!=row['after_context_sha256'] or not size(row['viewport_css']) or not size(row['before_native_px']) or row['before_native_px']!=row['after_native_px']:err.add('matched-context')
            if not all(sha(row[k]) for k in ('before_frame_sha256','after_frame_sha256','review_sha256')):err.add('comparison-evidence')
            rs=row['regions'];seen=[];visible={}
            if not isinstance(rs,list) or len(rs)!=4:err.add('roi-coverage');continue
            for rr in rs:
                if not obj(rr,'role status before_crop_sha256 after_crop_sha256 before_source_frame_sha256 after_source_frame_sha256 before_box_px after_box_px occlusion_reason occlusion_evidence_sha256 structure_preserved review_sha256'):err.add('roi-coverage');continue
                role=rr['role']
                if not isinstance(role,str) or role not in ROLES:err.add('roi-coverage');continue
                seen.append(role)
                if not sha(rr['review_sha256']) or rr['before_source_frame_sha256']!=row['before_frame_sha256'] or rr['after_source_frame_sha256']!=row['after_frame_sha256']:err.add('roi-visible')
                if rr['status']=='VISIBLE_REVIEWED':
                    min_css=plan.get(role,{}).get('min_display_css')
                    if not sha(rr['before_crop_sha256']) or not sha(rr['after_crop_sha256']) or rr['before_crop_sha256'] in (row['before_frame_sha256'],row['after_frame_sha256']) or rr['after_crop_sha256'] in (row['before_frame_sha256'],row['after_frame_sha256']) or not box(rr['before_box_px'],row['before_native_px'],row['viewport_css'],min_css) or not box(rr['after_box_px'],row['after_native_px'],row['viewport_css'],min_css) or rr['structure_preserved'] is not True or rr['occlusion_reason'] is not None or rr['occlusion_evidence_sha256'] is not None:err.add('roi-visible')
                    else:reviewed.add(role);visible[role]=rr
                elif rr['status']=='NOT_VISIBLE_REVIEWED':
                    if any(rr[k] is not None for k in ('before_crop_sha256','after_crop_sha256','before_box_px','after_box_px','structure_preserved')) or not key(rr['occlusion_reason']) or key(rr['occlusion_reason']) in ('unknown','n/a','none','not visible','occluded') or not sha(rr['occlusion_evidence_sha256']):err.add('roi-visible')
                else:err.add('roi-visible')
            if set(seen)!=ROLES or len(seen)!=len(set(seen)):err.add('roi-coverage')
            for a in ('face','eyes'):
                for b in ('hands','joints'):
                    if a not in visible or b not in visible:continue
                    if any(visible[a][k]==visible[b][k] for k in ('before_box_px','after_box_px','before_crop_sha256','after_crop_sha256')):err.add('roi-cross-group')
    if not ({'face','eyes'}|{r for r,p in plan.items() if p['expected_visible']})<=reviewed:err.add('roi-coverage')
    return err
def main():
    try:
        if len(sys.argv)!=2:raise ValueError()
        p=Path(sys.argv[1])
        if p.stat().st_size>1024*1024:raise ValueError()
        v=json.loads(p.read_text(encoding='utf-8'),object_pairs_hook=unique,parse_constant=reject)
        errors=check(v)
    except (OSError,ValueError,TypeError,RecursionError,OverflowError):errors={'invalid-record'}
    if errors:print('HOLD',','.join(sorted(errors)));return 1
    print('CONSISTENT DECLARATIONS ONLY; declared scope='+v['scope']+'; not authenticated, licensed or approved; independent review and prior gates required');return 0
if __name__=='__main__':sys.exit(main())
