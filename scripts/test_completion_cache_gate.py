#!/usr/bin/env python3
"""Only fictional evidence declarations for an imaginary workshop, no actual renderer/media."""
import copy,json,pathlib,subprocess,sys,tempfile
P=pathlib.Path(__file__).with_name('check_completion_cache_gate.py')
D=lambda n:format(n,'064x')
B=D(1); E=D(2)
def target(i):return {'id':f'parcel-{i}','predicate':'ENTER_VISIBLE_TARGET','accepted':True,'visible_transition':True,'blocked':False,'hidden_to_finish':False,'actual_event_sha256':D(20+i),'event_ms':10+i}
def capture(n):return {'candidate_sha256':B,'environment_sha256':E,'first_sha256':D(n),'middle_sha256':D(n+1),'final_sha256':D(n+2),'native_runtime':True}
def invalidate(n):return {'condition':n,'action':'REBUILD_OR_FALLBACK','observed':True,'evidence_sha256':D(60+len(n))}
K=['CAMERA_PROJECTION','VIEWPORT_DPR','STATIC_GEOMETRY_TRANSFORMS','STATIC_MATERIAL_TEXTURE','LIGHT_ENVIRONMENT','BACKGROUND_STATIC_SHADOW','CONTEXT_RESTORE']
F={'schema':1,'candidate_sha256':B,'environment_sha256':E,'maker_id':'imaginary-maker',
'semantic_completion':{'proxy_kind':'PROGRESS_OR_TIMER','settlement_basis':'ALL_REQUIRED_TARGET_EVENTS','required_ids':['parcel-0','parcel-1'],'positive':{'candidate_sha256':B,'environment_sha256':E,'ordinary_ui':True,'injected_or_auto_completed':False,'action_trace_sha256':D(3),'capture':capture(4),'targets':[target(0),target(1)],'terminal_result_observed':True,'settlement_ms':20},
'negative':{'candidate_sha256':B,'environment_sha256':E,'ordinary_ui':True,'injected_or_auto_completed':False,'action_trace_sha256':D(7),'capture':capture(8),'wrong_or_unfinished_target_observed':True,'proxy_reached':True,'semantic_completed':False,'settlement_granted':False,'recoverable':True}},
'cache':{'kind':'FIXED_GPU_COLOR_DEPTH','camera_scope':'FIXED_ONLY','claims_free_view':False,'claims_physical_fps':False,
'engine_revision':'imaginary-r1','source_shader_sha256':D(11),'depth_convention':'STANDARD_MATCHED','anchor_occurrences':1,'fixture':{'actual_gpu_fixture':True,'dimensions':[48,32],'full_trace_sha256':D(12),'cached_trace_sha256':D(13),'full_capture_sha256':D(14),'cached_capture_sha256':D(15),'compile_and_link':True,'matched_state':True,'actual_depth_front_back':True,'actual_transparency':True,'dynamic_shadow_change':True,'motion_pixel_change':True,'color_mean_error':.1,'color_mean_limit':1.0,'color_p95_error':1.0,'color_p95_limit':3.0},
'invalidation':{n:invalidate(n) for n in K},'static':{'native_gpu_color':True,'actual_depth':True,'gpu_to_gpu':True,'no_cpu_readback_live_loop':True,'dynamic_objects_excluded':True,'static_builds':1,'color_draws':11,'depth_draws':10,'source_geometry_sha256':D(30)},
'live':{'candidate_sha256':B,'environment_sha256':E,'matched_camera_state':True,'actual_full_scene_ab':True,'original_capture_sha256':D(31),'cached_capture_sha256':D(32),'original_trace_sha256':D(33),'cached_trace_sha256':D(34),'counter_scope_same':True,'static_build_counted_separately':True,'original_live_draws':20,'cached_live_draws':10,'depth_order_correct':True,'shadow_receiver_correct':True,'transparent_edges_correct':True,'same_color_mapping':True,'actual_scene_readback_not_proxy':True}},
'review':{'reviewer_id':'imaginary-reviewer','verdict':'DIRECTION_ACCEPTED','evidence_sha256':D(90),'independent':True}}
def changed(fn):r=copy.deepcopy(F);fn(r);return r
def run(name,x,expected,issue=None):
 with tempfile.TemporaryDirectory() as temp:
  p=pathlib.Path(temp)/'fiction.json';p.write_text(json.dumps(x))
  r=subprocess.run([sys.executable,str(P),str(p)],capture_output=True,text=True)
  assert r.returncode==expected,(name,r.returncode,r.stdout,r.stderr)
  o=json.loads(r.stdout);assert o['status']==('HOLD' if expected else 'MEASUREMENTS_CONSISTENT_ONLY') and o['release_approved'] is False and o['owner_delivery_approved'] is False,(name,o)
  if issue:assert issue in o['issue_codes'],(name,o)
 print('PASS',name)
S=lambda r:r['semantic_completion']
C=lambda r:r['cache']
run('matched fictional semantic and fixed cache report',F,0)
run('noncached ordinary game still needs semantic gate',changed(lambda r:r.update(cache={'kind':'NOT_USED'})),0)
run('no semantic target record',changed(lambda r:r.pop('semantic_completion')),1,'record-shape')
run('progress proxy cannot settle',changed(lambda r:S(r).update(settlement_basis='PROGRESS_ONLY')),1,'settlement-semantic')
run('missing required target',changed(lambda r:S(r)['positive']['targets'].pop()),1,'target-set')
run('duplicate target',changed(lambda r:S(r)['positive']['targets'][1].update(id='parcel-0')),1,'target-set')
run('blocked target cannot pass',changed(lambda r:S(r)['positive']['targets'][0].update(blocked=True)),1,'target-semantic')
run('object hidden to finish',changed(lambda r:S(r)['positive']['targets'][0].update(hidden_to_finish=True)),1,'target-semantic')
run('not visibly reached',changed(lambda r:S(r)['positive']['targets'][0].update(visible_transition=False)),1,'target-semantic')
run('finish before actual target event',changed(lambda r:S(r)['positive'].update(settlement_ms=5)),1,'settlement-semantic')
run('wrong unfinished with full proxy awarded',changed(lambda r:S(r)['negative'].update(settlement_granted=True)),1,'negative-control')
run('proxy not tested on false outcome',changed(lambda r:S(r)['negative'].update(proxy_reached=False)),1,'negative-control')
run('bad wrong target not observed',changed(lambda r:S(r)['negative'].update(wrong_or_unfinished_target_observed=False)),1,'negative-control')
run('automated success not ordinary play',changed(lambda r:S(r)['positive'].update(injected_or_auto_completed=True)),1,'actual-interaction')
run('different negative build',changed(lambda r:S(r)['negative'].update(candidate_sha256=D(99))),1,'actual-interaction')
run('reused positive negative trace',changed(lambda r:S(r)['negative'].update(action_trace_sha256=D(3))),1,'negative-control')
run('missing actual intermediate image',changed(lambda r:S(r)['positive']['capture'].update(middle_sha256=None)),1,'actual-native-motion')
run('repeated bitmap cannot represent motion',changed(lambda r:S(r)['positive']['capture'].update(middle_sha256=D(4))),1,'actual-native-motion')
run('offline substitute for live',changed(lambda r:S(r)['positive']['capture'].update(native_runtime=False)),1,'actual-native-motion')
run('claim freedom from fixed cache',changed(lambda r:C(r).update(claims_free_view=True)),1,'cache-camera-scope')
run('software count as device fps',changed(lambda r:C(r).update(claims_physical_fps=True)),1,'cache-camera-scope')
run('missing exact shader anchor',changed(lambda r:C(r).update(anchor_occurrences=0)),1,'cache-shader-anchor')
run('arithmetic only fixture not actual',changed(lambda r:C(r)['fixture'].update(actual_gpu_fixture=False)),1,'cache-fixture')
run('shader compile failure',changed(lambda r:C(r)['fixture'].update(compile_and_link=False)),1,'cache-fixture')
run('color mismatch exceeds threshold',changed(lambda r:C(r)['fixture'].update(color_p95_error=4)),1,'cache-fixture-color')
run('occlusion missing',changed(lambda r:C(r)['fixture'].update(actual_depth_front_back=False)),1,'cache-fixture')
run('texture update not tested',changed(lambda r:C(r)['invalidation'].pop('STATIC_MATERIAL_TEXTURE')),1,'cache-invalidation')
run('context restoration ignored',changed(lambda r:C(r)['invalidation']['CONTEXT_RESTORE'].update(observed=False)),1,'cache-invalidation')
run('moving object baked into static plate',changed(lambda r:C(r)['static'].update(dynamic_objects_excluded=False)),1,'cache-static')
run('live-loop CPU readback required',changed(lambda r:C(r)['static'].update(no_cpu_readback_live_loop=False)),1,'cache-static')
run('tiny fixture not full scene AB',changed(lambda r:C(r)['live'].update(actual_full_scene_ab=False)),1,'cache-live-scene')
run('different live comparison state',changed(lambda r:C(r)['live'].update(matched_camera_state=False)),1,'cache-live-scene')
run('cache counting static build as free',changed(lambda r:C(r)['live'].update(static_build_counted_separately=False)),1,'cache-live-scene')
run('transparent occlusion wrong',changed(lambda r:C(r)['live'].update(transparent_edges_correct=False)),1,'cache-live-scene')
run('actual live render not improved',changed(lambda r:C(r)['live'].update(cached_live_draws=21)),1,'cache-live-scene')
run('visual dissent overrides numbers',changed(lambda r:r['review'].update(verdict='HOLD')),1,'review-hold')
run('maker self-approval',changed(lambda r:r['review'].update(reviewer_id=' Imaginary-Maker ')),1,'review-hold')
run('hidden output approval field',changed(lambda r:r.update(owner_delivery_approved=True)),1,'record-shape')
run('non-timed game checks wrong action without nonexistent progress',changed(lambda r:(S(r).update(proxy_kind='NONE'),S(r)['negative'].update(proxy_reached=None))),0)
def paired(name,owner,code):
 with tempfile.TemporaryDirectory() as t:
  a,b=pathlib.Path(t)/'new.json',pathlib.Path(t)/'old.json'
  a.write_text(json.dumps(F));b.write_text(json.dumps(owner))
  r=subprocess.run([sys.executable,str(P),str(a),'--owner-record',str(b)],capture_output=True,text=True)
  assert r.returncode==code,(name,r.stdout,r.stderr)
  o=json.loads(r.stdout);assert o['owner_record_identity_bound']==(code==0) and o['owner_delivery_approved'] is False
  if code:assert 'owner-record-binding' in o['issue_codes']
 print('PASS',name)
paired('explicit same owner record candidate and environment binds only',{'candidate_sha256':B,'environment_sha256':E},0)
paired('previous candidate cannot clear new semantic gate',{'candidate_sha256':D(99),'environment_sha256':E},1)
paired('mismatched owner environment cannot clear gate',{'candidate_sha256':B,'environment_sha256':D(99)},1)
print('42 fictional assertions; no actual semantic result, renderer, device, product or release approval.')
