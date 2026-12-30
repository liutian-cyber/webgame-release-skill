#!/usr/bin/env python3
"""Original offline report of submitted UI measurements; never prints input values."""
import hashlib,json,math,re,sys,unicodedata
from datetime import date
from pathlib import Path

issues=[]
review=set()
HEX=re.compile(r"#[0-9a-fA-F]{6}")
SHA=re.compile(r"[0-9a-f]{64}")
STATES={"normal","pressed","selected","disabled","loading"}

def fail(code): issues.append(code)
def obj(v,keys):
    if not isinstance(v,dict) or set(v)!=set(keys.split()):
        fail("record-shape"); return False
    return True
def note(v): return isinstance(v,str) and bool(v.strip())
def digest(v): return isinstance(v,str) and SHA.fullmatch(v) is not None
def number(v,minimum=0):
    return type(v) in (int,float) and math.isfinite(v) and v>minimum
def rgb_luma(h):
    rgb=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    rgb=[a/12.92 if a<=0.04045 else ((a+0.055)/1.055)**2.4 for a in rgb]
    return sum(a*b for a,b in zip(rgb,(.2126,.7152,.0722)))
def ratio(a,b):
    x,y=sorted((rgb_luma(a),rgb_luma(b))); return (y+.05)/(x+.05)

def integer(v,minimum=1): return type(v) is int and v>=minimum
def finite(v): return type(v) in (int,float) and math.isfinite(v)
def valid_extent(v): return isinstance(v,list) and len(v)==4 and all(finite(n) for n in v) and v[0]<v[2] and v[1]<v[3]
def valid_date(v):
    try: return isinstance(v,str) and date.fromisoformat(v).isoformat()==v
    except ValueError: return False

def alias_key(v):
    if not note(v) or any(unicodedata.category(c) in {"Cc","Cf"} for c in v): return None
    key=unicodedata.normalize("NFKC",v).strip().casefold()
    return key or None

def check_live(s,comparisons):
    # This is intentionally a record-consistency check, never a claim that submitted evidence is truthful or commercial art is good.
    review.add("independent-live-scene-review")
    if not obj(s,"comparison_index scope actual_runtime_capture same_camera_state native_display_size motion_candidate_sha256 motion_samples foreground reflection geospatial route"): return
    ix=s['comparison_index']
    if not integer(ix,0) or ix>=len(comparisons) or s['scope'] not in {"ISOLATED_RUNTIME","INTEGRATED_GAME","PHYSICAL_DEVICE_GAME"} or any(s[k] is not True for k in ('actual_runtime_capture','same_camera_state','native_display_size')):
        fail('live-scene-native-evidence')
    if integer(ix,0) and ix<len(comparisons):
        chosen=comparisons[ix]
        if not isinstance(chosen,dict) or not isinstance(chosen.get('after'),dict) or not digest(s['motion_candidate_sha256']) or s['motion_candidate_sha256']!=chosen['after'].get('candidate_sha256'): fail('live-scene-candidate-binding')
    samples=s['motion_samples']; times=[]; caps=[]; states=[]
    if not isinstance(samples,list) or len(samples)<2: fail('live-scene-motion')
    else:
        for v in samples:
            if not obj(v,"elapsed_ms capture_sha256 action_state_sha256"): continue
            if not finite(v['elapsed_ms']) or v['elapsed_ms']<0 or not digest(v['capture_sha256']) or not digest(v['action_state_sha256']): fail('live-scene-motion');continue
            times.append(v['elapsed_ms']);caps.append(v['capture_sha256']);states.append(v['action_state_sha256'])
        if len(times)!=len(samples) or any(a>=b for a,b in zip(times,times[1:])) or len(set(caps))<2 or len(set(states))<2: fail('live-scene-motion')
    f=s['foreground']
    if f is not None and obj(f,"kind camera_constraint view_lock_evidence_sha256 live_state_binding_sha256 unsupported_view_behavior"):
        if f['kind']!='FIXED_CAMERA_COMPOSITE' or f['camera_constraint']!='FIXED_RELATIVE_FOREGROUND' or not digest(f['view_lock_evidence_sha256']) or not digest(f['live_state_binding_sha256']) or f['unsupported_view_behavior'] not in {'HIDE_OVERLAY','SWITCH_VERIFIED_VIEW'}: fail('fixed-foreground-scope')
    r=s['reflection']
    if r is not None and obj(r,"kind target_px draws_off draws_on triangles_off triangles_on refresh_interval_ms measurement_scope metric p95_ms budget_p95_ms sample_evidence_sha256 first_target_sha256 moved_target_sha256 device_fps_claim"):
        sz=r['target_px']; counts=['draws_off','draws_on','triangles_off','triangles_on']
        if r['kind']!='LIVE_SECOND_RENDER' or not isinstance(sz,list) or len(sz)!=2 or not all(integer(n) for n in sz) or not all(integer(r[k],0) for k in counts) or not number(r['refresh_interval_ms']) or not digest(r['sample_evidence_sha256']): fail('reflection-measurement')
        elif r['draws_on']<=r['draws_off'] or r['triangles_on']<=r['triangles_off']: fail('reflection-measurement')
        if not digest(r['first_target_sha256']) or not digest(r['moved_target_sha256']) or r['first_target_sha256']==r['moved_target_sha256']: fail('reflection-motion-evidence')
        if r['measurement_scope'] not in {'SOFTWARE_BROWSER','HARDWARE_DESKTOP','PHYSICAL_DEVICE'} or r['metric'] not in {'CPU_SUBMIT_MS','FRAME_PACING_MS','READBACK_WALL_MS'} or not number(r['p95_ms']) or not number(r['budget_p95_ms']): fail('reflection-measurement')
        elif r['p95_ms']>r['budget_p95_ms']: fail('reflection-budget-overrun')
        if type(r['device_fps_claim']) is not bool or (r['device_fps_claim'] and (r['measurement_scope']!='PHYSICAL_DEVICE' or r['metric']!='FRAME_PACING_MS')): fail('reflection-device-fps-scope')
    g=s['geospatial']
    if g is not None and obj(g,"reference_crs registered_crs reference_extent registered_extent reference_date source_date date_difference_review_sha256 source_asset_sha256 registered_texture_sha256 license_evidence_sha256 attribution attribution_evidence_sha256 texture_source_pixel_m elevation_source_pixel_m claimed_texture_pixel_m claimed_elevation_pixel_m"):
        a,b=g['reference_extent'],g['registered_extent']
        if not note(g['reference_crs']) or g['reference_crs']!=g['registered_crs'] or not valid_extent(a) or not valid_extent(b): fail('geospatial-registration')
        elif not(a[0]<=b[0]<b[2]<=a[2] and a[1]<=b[1]<b[3]<=a[3]): fail('geospatial-registration')
        if not valid_date(g['reference_date']) or not valid_date(g['source_date']) or (g['reference_date']!=g['source_date'] and not digest(g['date_difference_review_sha256'])) or (g['date_difference_review_sha256'] is not None and not digest(g['date_difference_review_sha256'])): fail('geospatial-date-review')
        if not all(digest(g[k]) for k in ('source_asset_sha256','registered_texture_sha256','license_evidence_sha256')) or not note(g['attribution']) or (g['attribution']!='NONE_REQUIRED_BY_VERIFIED_LICENSE' and not digest(g['attribution_evidence_sha256'])) or (g['attribution_evidence_sha256'] is not None and not digest(g['attribution_evidence_sha256'])): fail('geospatial-rights-evidence')
        res=('texture_source_pixel_m','elevation_source_pixel_m','claimed_texture_pixel_m','claimed_elevation_pixel_m')
        if not all(number(g[k]) for k in res) or g['claimed_texture_pixel_m']<g['texture_source_pixel_m'] or g['claimed_elevation_pixel_m']<g['elevation_source_pixel_m']: fail('geospatial-resolution-claim')
    q=s['route']
    if not obj(q,"budget_minutes elapsed_minutes decision technical_status maker_id reviews"): return
    if not number(q['budget_minutes']) or not finite(q['elapsed_minutes']) or q['elapsed_minutes']<0 or q['decision'] not in {'CONTINUE','HOLD','ADVANCE_PRIVATE_GATE'}: fail('live-scene-route-record')
    elif (q['elapsed_minutes']>q['budget_minutes'] and q['decision']!='HOLD') or (q['elapsed_minutes']>=q['budget_minutes'] and q['decision']=='CONTINUE'): fail('live-scene-route-budget')
    if q['decision']=='HOLD': fail('live-scene-route-hold')
    if q['technical_status']!='PASS': fail('live-scene-technical-hold')
    rows=q['reviews']; ids=[]; verdicts=[]
    maker=alias_key(q['maker_id'])
    if maker is None or not isinstance(rows,list) or len(rows)<2: fail('live-scene-review-independence');return
    for v in rows:
        if not obj(v,"reviewer_id verdict evidence_sha256 observation"): continue
        key=alias_key(v['reviewer_id'])
        if key is None or key==maker or not digest(v['evidence_sha256']) or not note(v['observation']): fail('live-scene-review-independence');continue
        ids.append(key);verdicts.append(v['verdict'])
    if len(ids)!=len(rows) or len(ids)!=len(set(ids)): fail('live-scene-review-independence')
    if any(v!='ACCEPT_DIRECTION' for v in verdicts): fail('live-scene-art-hold')

def check(data):
    if not isinstance(data,dict): fail("record-shape");return
    schema=data.get("schema");keys="schema direction theme_source_sha256 theme comparisons"+(" live_scene" if schema==2 else "")
    if not obj(data,keys): return
    if type(data["schema"]) is not int or data["schema"] not in (1,2) or not note(data["direction"]) or not digest(data["theme_source_sha256"]):
        fail("contract-identity")
    th=data["theme"]
    if not obj(th,"colors spacing_css_px radius_css_px materials type_min_css_px"): return
    for k,x in th.items():
        if not isinstance(x,dict) or not x or not all(note(n) for n in x):
            fail("theme-token-map"); return
        if k=="colors" and not all(isinstance(v,str) and HEX.fullmatch(v) for v in x.values()): fail("color-token")
        elif k in {"radius_css_px","spacing_css_px","type_min_css_px"} and not all(number(v,-.00001 if k!="type_min_css_px" else 0) for v in x.values()): fail("numeric-token")
        elif k=="materials" and not all(note(v) for v in x.values()): fail("material-token")
    colors=th["colors"]; mins=th["type_min_css_px"]
    pairs=data["comparisons"]
    if not isinstance(pairs,list) or not pairs: fail("comparison-required"); return
    for c in pairs:
        if not obj(c,"scene locale viewport_css_px orientation renderer_method shared_conditions before after texts controls"): continue
        if not all(note(c[k]) for k in ("scene","locale","renderer_method","shared_conditions")): fail("matching-conditions")
        vp=c["viewport_css_px"]; ori=c["orientation"]
        if not isinstance(vp,list) or len(vp)!=2 or not all(number(n) for n in vp) or ori not in ("portrait","landscape") or (ori=="portrait" and vp[0]>vp[1]) or (ori=="landscape" and vp[0]<vp[1]): fail("viewport-orientation")
        for k in ("before","after"):
            if obj(c[k],"candidate_sha256 capture_sha256") and not all(digest(v) for v in c[k].values()): fail("capture-digest")
        if not isinstance(c["texts"],list) or not c["texts"]: fail("text-roles-required"); continue
        for t in c["texts"]:
            if not obj(t,"role size_css_px weight foreground_token background_token surface fit"): continue
            role=t["role"]; size=t["size_css_px"]; weight=t["weight"]
            if not isinstance(role,str) or role not in mins or not number(size) or not number(weight) or not number(mins[role]) or size<mins[role]: fail("type-size"); continue
            fg,bg=t["foreground_token"],t["background_token"]
            if not isinstance(fg,str) or fg not in colors or not isinstance(bg,str) or bg not in colors or t["fit"] is not True: fail("text-token-or-fit"); continue
            if t["surface"]=="complex": review.add("manual-complex-background")
            elif t["surface"]=="solid":
                if HEX.fullmatch(colors[fg]) and HEX.fullmatch(colors[bg]) and ratio(colors[fg],colors[bg])<(3 if size>=24 or (size>=18.67 and weight>=700) else 4.5): fail("text-contrast")
            else: fail("surface-kind")
        if not isinstance(c["controls"],list) or not c["controls"]: fail("control-required"); continue
        for u in c["controls"]:
            if not obj(u,"role width_css_px height_css_px safe_fit dense_exception states"): continue
            w,h=u["width_css_px"],u["height_css_px"]
            if not note(u["role"]) or not number(w) or not number(h) or u["safe_fit"] is not True: fail("control-geometry"); continue
            if min(w,h)<48:
                e=u["dense_exception"]
                if obj(e,"reason touch_capture_sha256") and note(e["reason"]) and digest(e["touch_capture_sha256"]): review.add("manual-dense-touch")
                else: fail("control-size")
            elif u["dense_exception"] is not None: fail("unexpected-size-exception")
            if not isinstance(u["states"],dict) or set(u["states"])!=STATES: fail("state-coverage"); continue
            for k,state in u["states"].items():
                if digest(state): continue
                if k=="normal" or not obj(state,"not_applicable_reason") or not note(state["not_applicable_reason"]): fail("state-evidence")
    review.add("independent-visual-and-action-review")
    if schema==2: check_live(data["live_scene"],pairs)

def main():
    try:
        raw=Path(sys.argv[1]).read_text(encoding="utf-8")
        def no_duplicates(pairs):
            result={}
            for k,v in pairs:
                if k in result: raise ValueError("duplicate")
                result[k]=v
            return result
        data=json.loads(raw,object_pairs_hook=no_duplicates,parse_constant=lambda _: (_ for _ in ()).throw(ValueError()))
        check(data)
    except (OSError,ValueError,TypeError,KeyError,IndexError,AttributeError,OverflowError):
        fail("invalid-input")
    print(json.dumps({"status":"HOLD" if issues else "MEASUREMENTS_CONSISTENT_ONLY","issue_codes":sorted(set(issues)),"manual_review":sorted(review),"release_approved":False}))
    return int(bool(issues))
if __name__=="__main__": raise SystemExit(main())
