#!/usr/bin/env python3
"""Narrow self-reported semantic completion and fixed-cache evidence consistency.
No media, renderer, files, identities or quality/release authorization are verified by this tool.
"""
import json,math,re,sys,unicodedata
K={'CAMERA_PROJECTION','VIEWPORT_DPR','STATIC_GEOMETRY_TRANSFORMS','STATIC_MATERIAL_TEXTURE','LIGHT_ENVIRONMENT','BACKGROUND_STATIC_SHADOW','CONTEXT_RESTORE'}
def exact(o,fields):return isinstance(o,dict) and set(o)==set(fields.split())
def sha(x):return isinstance(x,str) and re.fullmatch(r'[0-9a-f]{64}',x) is not None
def ident(x):return isinstance(x,str) and 0<len(x.strip())<=120 and not any(unicodedata.category(c).startswith('C') for c in x)
def norm(x):return unicodedata.normalize('NFKC',x).strip().casefold()
def nonneg(x):return type(x) is int and x>=0
def positive(x):return nonneg(x) and x>0
def finite(x):return type(x) in (int,float) and math.isfinite(x)
def dims(x):return isinstance(x,list) and len(x)==2 and all(positive(v) for v in x)
def check(r):
    issues=[]
    def need(ok,code):
        if not ok and code not in issues:issues.append(code)
    if not exact(r,'schema candidate_sha256 environment_sha256 maker_id semantic_completion cache review') or type(r.get('schema')) is not int or r['schema']!=1:return ['record-shape']
    build,env=r['candidate_sha256'],r['environment_sha256']
    need(sha(build) and sha(env) and ident(r['maker_id']),'record-shape')
    s=r['semantic_completion']
    if not exact(s,'proxy_kind settlement_basis required_ids positive negative'):return issues+['record-shape']
    need(s['proxy_kind'] in ('PROGRESS_OR_TIMER','NONE') and s['settlement_basis']=='ALL_REQUIRED_TARGET_EVENTS','settlement-semantic')
    ids=s['required_ids'];validids=isinstance(ids,list) and 0<len(ids)<=500 and all(ident(i) for i in ids)
    need(validids and len(set(ids))==len(ids) if validids else False,'target-set')
    p,n=s['positive'],s['negative']
    def run_base(o):
        need(o['candidate_sha256']==build and o['environment_sha256']==env and o['ordinary_ui'] is True and o['injected_or_auto_completed'] is False and sha(o['action_trace_sha256']),'actual-interaction')
        c=o['capture']
        need(exact(c,'candidate_sha256 environment_sha256 first_sha256 middle_sha256 final_sha256 native_runtime') and c['candidate_sha256']==build and c['environment_sha256']==env and c['native_runtime'] is True and all(sha(c[k]) for k in ('first_sha256','middle_sha256','final_sha256')) and len({c['first_sha256'],c['middle_sha256'],c['final_sha256']})==3,'actual-native-motion')
    if not exact(p,'candidate_sha256 environment_sha256 ordinary_ui injected_or_auto_completed action_trace_sha256 capture targets terminal_result_observed settlement_ms') or not exact(n,'candidate_sha256 environment_sha256 ordinary_ui injected_or_auto_completed action_trace_sha256 capture wrong_or_unfinished_target_observed proxy_reached semantic_completed settlement_granted recoverable'):return issues+['record-shape']
    run_base(p);run_base(n)
    need(p['terminal_result_observed'] is True and nonneg(p['settlement_ms']),'settlement-semantic')
    targets=p['targets'];shape=isinstance(targets,list) and 0<len(targets)<=500 and all(exact(t,'id predicate accepted visible_transition blocked hidden_to_finish actual_event_sha256 event_ms') and ident(t['id']) for t in targets)
    need(shape and validids and len(targets)==len(ids) and set(t['id'] for t in targets)==set(ids),'target-set')
    if shape:
        for t in targets:
            need(t['predicate'] in ('ENTER_VISIBLE_TARGET','ACTUAL_VISIBLE_STATE_TARGET','VISIBLE_TERMINAL_EFFECT') and t['accepted'] is True and t['visible_transition'] is True and t['blocked'] is False and t['hidden_to_finish'] is False and sha(t['actual_event_sha256']) and nonneg(t['event_ms']),'target-semantic')
            need(nonneg(p['settlement_ms']) and nonneg(t['event_ms']) and t['event_ms']<=p['settlement_ms'],'settlement-semantic')
    need(n['wrong_or_unfinished_target_observed'] is True and n['semantic_completed'] is False and n['settlement_granted'] is False and n['recoverable'] is True and n['action_trace_sha256']!=p['action_trace_sha256'] and ((s['proxy_kind']=='PROGRESS_OR_TIMER' and n['proxy_reached'] is True) or (s['proxy_kind']=='NONE' and n['proxy_reached'] is None)),'negative-control')
    c=r['cache']
    if exact(c,'kind') and c['kind']=='NOT_USED':pass
    elif exact(c,'kind camera_scope claims_free_view claims_physical_fps engine_revision source_shader_sha256 depth_convention anchor_occurrences fixture invalidation static live') and c['kind']=='FIXED_GPU_COLOR_DEPTH':
        need(c['camera_scope']=='FIXED_ONLY' and c['claims_free_view'] is False and c['claims_physical_fps'] is False,'cache-camera-scope')
        need(ident(c['engine_revision']) and sha(c['source_shader_sha256']) and c['depth_convention']=='STANDARD_MATCHED' and type(c['anchor_occurrences']) is int and c['anchor_occurrences']==1,'cache-shader-anchor')
        f=c['fixture']
        if not exact(f,'actual_gpu_fixture dimensions full_trace_sha256 cached_trace_sha256 full_capture_sha256 cached_capture_sha256 compile_and_link matched_state actual_depth_front_back actual_transparency dynamic_shadow_change motion_pixel_change color_mean_error color_mean_limit color_p95_error color_p95_limit'):need(False,'cache-fixture')
        else:
            need(dims(f['dimensions']) and all(sha(f[k]) for k in ('full_trace_sha256','cached_trace_sha256','full_capture_sha256','cached_capture_sha256')) and f['full_trace_sha256']!=f['cached_trace_sha256'] and all(f[k] is True for k in ('actual_gpu_fixture','compile_and_link','matched_state','actual_depth_front_back','actual_transparency','dynamic_shadow_change','motion_pixel_change')),'cache-fixture')
            need(all(finite(f[k]) and 0<=f[k]<=255 for k in ('color_mean_error','color_mean_limit','color_p95_error','color_p95_limit')) and 0<=f['color_mean_error']<=f['color_mean_limit'] and 0<=f['color_p95_error']<=f['color_p95_limit'],'cache-fixture-color')
        inv=c['invalidation']
        need(isinstance(inv,dict) and set(inv)==K and all(exact(v,'condition action observed evidence_sha256') and v['condition']==k and v['action']=='REBUILD_OR_FALLBACK' and v['observed'] is True and sha(v['evidence_sha256']) for k,v in inv.items()),'cache-invalidation')
        st=c['static']
        need(exact(st,'native_gpu_color actual_depth gpu_to_gpu no_cpu_readback_live_loop dynamic_objects_excluded static_builds color_draws depth_draws source_geometry_sha256') and all(st[k] is True for k in ('native_gpu_color','actual_depth','gpu_to_gpu','no_cpu_readback_live_loop','dynamic_objects_excluded')) and all(positive(st[k]) for k in ('static_builds','color_draws','depth_draws')) and sha(st['source_geometry_sha256']),'cache-static')
        l=c['live']
        need(exact(l,'candidate_sha256 environment_sha256 matched_camera_state actual_full_scene_ab original_capture_sha256 cached_capture_sha256 original_trace_sha256 cached_trace_sha256 counter_scope_same static_build_counted_separately original_live_draws cached_live_draws depth_order_correct shadow_receiver_correct transparent_edges_correct same_color_mapping actual_scene_readback_not_proxy') and l['candidate_sha256']==build and l['environment_sha256']==env and all(l[k] is True for k in ('matched_camera_state','actual_full_scene_ab','counter_scope_same','static_build_counted_separately','depth_order_correct','shadow_receiver_correct','transparent_edges_correct','same_color_mapping','actual_scene_readback_not_proxy')) and all(sha(l[k]) for k in ('original_capture_sha256','cached_capture_sha256','original_trace_sha256','cached_trace_sha256')) and l['original_trace_sha256']!=l['cached_trace_sha256'] and positive(l['original_live_draws']) and positive(l['cached_live_draws']) and l['cached_live_draws']<l['original_live_draws'],'cache-live-scene')
    else:need(False,'cache-camera-scope')
    v=r['review']
    need(exact(v,'reviewer_id verdict evidence_sha256 independent') and ident(v['reviewer_id']) and ident(r['maker_id']) and norm(v['reviewer_id'])!=norm(r['maker_id']) and v['verdict']=='DIRECTION_ACCEPTED' and v['independent'] is True and sha(v['evidence_sha256']),'review-hold')
    return issues
def load_json(path):
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d:raise ValueError('duplicate')
            d[k]=v
        return d
    with open(path,encoding='utf-8') as f:
        # Bound local report bytes (not media). Never read a source path from JSON.
        src=f.read(2_000_001)
        if len(src)>2_000_000:raise ValueError('report too large')
        return json.loads(src,object_pairs_hook=unique,parse_constant=lambda v:(_ for _ in ()).throw(ValueError('non-finite')))
def main():
    paired=False
    if len(sys.argv) not in (2,4) or (len(sys.argv)==4 and sys.argv[2]!='--owner-record'):issues=['record-shape']
    else:
        try:
            record=load_json(sys.argv[1]);issues=check(record)
            if len(sys.argv)==4:
                o=load_json(sys.argv[3])
                if not isinstance(o,dict) or o.get('candidate_sha256')!=record.get('candidate_sha256') or o.get('environment_sha256')!=record.get('environment_sha256'):
                    issues.append('owner-record-binding')
                else:
                    # This binds reports only. Run the complete existing owner gate independently
                    # including its optional actual local byte readback. Never replace it.
                    paired=True
        except (OSError,ValueError,TypeError,KeyError,OverflowError,RecursionError,AttributeError):issues=['record-shape']
    print(json.dumps({'status':'HOLD' if issues else 'MEASUREMENTS_CONSISTENT_ONLY','issue_codes':issues,'owner_record_identity_bound':paired,'owner_delivery_approved':False,'release_approved':False,'manual_review':['actual-target-by-target-and-negative-outcome','native-matched-scene-and-depth','separate-existing-owner-gate-and-evidence-readback','independent-product-visual-rights-device-platform']},ensure_ascii=False))
    return 1 if issues else 0
if __name__=='__main__':sys.exit(main())
