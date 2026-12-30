#!/usr/bin/env python3
"""Invented toy workshop records; no actual visual/capture/renderer/device result."""
import json,copy,sys,subprocess,tempfile,pathlib
P=pathlib.Path(__file__).resolve().parent/'check_render_pass_policy.py'
D=[c*64 for c in '0123456789abcdef']
F={'schema':1,'renderer_revision':'fictional-renderer-r1','counter_scope':'MAIN_INCLUDES_OFFSCREEN_EXCLUDES_SHADOW',
'before':{'candidate_sha256':D[0],'trace_sha256':D[1],'scope':'SOFTWARE_BROWSER','counter_scope':'MAIN_INCLUDES_OFFSCREEN_EXCLUDES_SHADOW','renderer_revision':'fictional-renderer-r1','size':[480,270],'dpr':1,'scene_key':'same-fictional-workshop','draws':80,'triangles':80000},
'after':{'candidate_sha256':D[2],'trace_sha256':D[3],'scope':'SOFTWARE_BROWSER','counter_scope':'MAIN_INCLUDES_OFFSCREEN_EXCLUDES_SHADOW','renderer_revision':'fictional-renderer-r1','size':[480,270],'dpr':1,'scene_key':'same-fictional-workshop','draws':40,'triangles':40000},
'counter_source_sha256':D[4],'matched_state_evidence_sha256':D[5],
'physical_fps_claim':False,'shadow':{'kind':'STATIC_PLUS_LIVE_CONTACT','static_projection_sha256':D[6],'dynamic_source_sha256':D[7],'unchanged_geometry_sha256':D[8],'static_contains_dynamic_objects':False},
'materials':[{'kind':'OPAQUE_ALPHA','asset_sha256':D[9],'proof_sha256':D[10],'decoded_pixels':1024,'nonopaque_pixels':0,'other_alpha_sources_opaque':True,'geometry_preserved':True,'transparency_required':False},
{'kind':'TRANSMISSION_TO_REFLECTION','asset_sha256':D[11],'proof_sha256':D[12],'before_transmission':0.04,'after_transmission':0,'other_properties_preserved':True,'required_see_through':False}],
'captures':[{'progress':0,'capture_sha256':D[9],'state_sha256':D[10],'candidate_sha256':D[2],'native_runtime':True},{'progress':0.5,'capture_sha256':D[11],'state_sha256':D[12],'candidate_sha256':D[2],'native_runtime':True},{'progress':1,'capture_sha256':D[13],'state_sha256':D[14],'candidate_sha256':D[2],'native_runtime':True}],
'claimed_visual_status':'DIRECTION_ACCEPTED','review':{'independent':True,'verdict':'DIRECTION_ACCEPTED','evidence_sha256':D[15]}}
def edit(fn):x=copy.deepcopy(F);fn(x);return x
def run(name,x,code,issue=None):
 with tempfile.TemporaryDirectory() as t:
  p=pathlib.Path(t)/'fiction.json';p.write_text(json.dumps(x))
  r=subprocess.run([sys.executable,str(P),str(p)],capture_output=True,text=True)
  assert r.returncode==code,(name,r.returncode,r.stdout,r.stderr)
  o=json.loads(r.stdout);assert o['release_approved'] is False and o['status']==('HOLD' if code else 'MEASUREMENTS_CONSISTENT_ONLY'),(name,o)
  if issue:assert issue in o['issue_codes'],(name,o)
 print('PASS',name)
run('fictional matched narrow report',F,0)
run('unmatched main or shadow counter convention',edit(lambda x:x.update(counter_scope='UNSPECIFIED')),1,'counter-scope')
run('software counters do not prove physical FPS',edit(lambda x:x.update(physical_fps_claim=True)),1,'physical-fps-claim')
run('mixed counter scopes',edit(lambda x:x['after'].update(counter_scope='ALL_PASSES')),1,'counter-scope')
run('mixed renderer revisions',edit(lambda x:x['after'].update(renderer_revision='fictional-r2')),1,'counter-scope')
run('mixed device scopes',edit(lambda x:x['after'].update(scope='PHYSICAL_DEVICE')),1,'matched-comparison')
run('different native dimensions',edit(lambda x:x['after'].update(size=[240,135])),1,'matched-comparison')
run('different scenario',edit(lambda x:x['after'].update(scene_key='different')),1,'matched-comparison')
run('trace reused',edit(lambda x:x['after'].update(trace_sha256=x['before']['trace_sha256'])),1,'trace-identity')
run('nonopaque texels forbid opaque conversion',edit(lambda x:x['materials'][0].update(nonopaque_pixels=1)),1,'alpha-authority')
run('other alpha source not opaque',edit(lambda x:x['materials'][0].update(other_alpha_sources_opaque=False)),1,'alpha-authority')
run('alpha geometry changed',edit(lambda x:x['materials'][0].update(geometry_preserved=False)),1,'alpha-authority')
run('actual required transparency cannot just be removed',edit(lambda x:x['materials'][0].update(transparency_required=True)),1,'alpha-authority')
run('transparent visual function required',edit(lambda x:x['materials'][1].update(required_see_through=True)),1,'transmission-function')
run('windshield properties not preserved',edit(lambda x:x['materials'][1].update(other_properties_preserved=False)),1,'transmission-function')
run('static shadow cannot bake dynamic characters',edit(lambda x:x['shadow'].update(static_contains_dynamic_objects=True)),1,'shadow-static-dynamic')
run('missing dynamic source',edit(lambda x:x['shadow'].update(dynamic_source_sha256=None)),1,'shadow-evidence')
run('state completed without middle and final frames',edit(lambda x:x.update(captures=x['captures'][:1])),1,'actual-motion-frames')
run('same bitmap repeated',edit(lambda x:x['captures'][1].update(capture_sha256=x['captures'][0]['capture_sha256'])),1,'actual-motion-frames')
run('offline render cannot be actual runtime frame',edit(lambda x:x['captures'][1].update(native_runtime=False)),1,'actual-motion-frames')
run('different frame build',edit(lambda x:x['captures'][1].update(candidate_sha256=D[0])),1,'actual-motion-frames')
run('actual visual hold even if metrics fall',edit(lambda x:x['review'].update(verdict='HOLD')),1,'visual-hold')
run('maker self-approval',edit(lambda x:x['review'].update(independent=False)),1,'visual-hold')
run('no positive measured counter reduction',edit(lambda x:x['after'].update(draws=90,triangles=90000)),1,'counter-reduction')
run('unknown field fails closed',edit(lambda x:x.update(release_approved=True)),1,'record-shape')
run('bool pretending to be counter',edit(lambda x:x['after'].update(draws=True)),1,'counter-values')
print('26 fictional assertions; no actual renderer, device FPS, product or release approval.')
