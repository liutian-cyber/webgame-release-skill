"""Fictional in-memory fixtures only."""
from pathlib import Path
import copy
from check_first_use_veto_gate import check
legacy_test=Path(__file__).with_name('test_owner_delivery_gate.py')
ns={'__file__':str(legacy_test)}
exec(legacy_test.read_text().split('cases=')[0],ns)
o=ns['record']; D=ns['D']; B,E=ns['B'],ns['E']
fields=['GOAL','FIRST_ACTION','VISIBLE_OUTCOME','NEXT_ACTION']
roles=['ENTRY','GAMEPLAY','CAMERA','MATERIAL','HUD','ACTION_FEEDBACK','RESULT']
base={'schema':1,'candidate_sha256':B,'environment_sha256':E,'maker_id':'fictional-maker','revision':2,'version_label':'same-label','owner_user_id':'fictional-owner',
 'first_use':{'tester_id':'fictional-product','tester_kind':'AI_UI','actual_ui':True,'ordinary_input':True,'fresh_start':True,'external_help':False,'prior_source_or_script':False,'prefilled_or_restored_state':False,'injected_or_auto_completed':False,'diagnostic_or_prototype':False,'trace_sha256':D(15),'stages':[{'stage':n,'verdict':'PASS','visible_cue':'fictional observed cue','at_ms':t,'evidence_sha256':D(100+i),'ordinary_ui':True} for i,(n,t) in enumerate(zip(fields,(9000,9500,80000,82000)))]},
 'feedback':{'auditor_id':'fictional-auditor','audit_sha256':D(104),'history_complete':True,'through_revision':2,'latest_event_seq':0,'candidate_frozen_after_event_seq':0,'events':[],'repair':None},
 'reference_fidelity':{'player_id':'fictional-peer-reviewer','player_kind':'AI_UI','reference_identity_sha256':D(4),'reference_version_evidence_sha256':D(110),'reference_play_sha256':D(5),'actual_full_core_loop':True,'ordinary_input':True,'external_video_or_concept_only':False,'auto_or_injected':False,'evidence_scope':'ACTUAL_FULL_LOOP','shots':[{'role':n,'reference_sha256':D(111+i),'candidate_capture_sha256':D(121+i),'reference_version_evidence_sha256':D(110),'candidate_sha256':B,'environment_sha256':E,'actual_runtime':True,'same_state_context':True,'actual_comparison_note':'fictional named comparison','verdict':'PASS'} for i,n in enumerate(roles)]},
 'world_truth':{'declared_target':'TRUE_3D','target_source_sha256':D(135),'genre':'SIMULATION','actual_world':'TRUE_3D','mechanics':'REAL_SIMULATION_ACTIONS','actual_geometry':True,'actual_3d_camera':True,'forced_static_substitution':False,'actual_input_result':True,'evidence_sha256':D(136)}}
def event(seq=1,rev=1,sha=D(32),proof=D(30),disposition='REJECT_FIRST_USE'):
 return {'seq':seq,'actor_id':'fictional-owner','actor_kind':'HUMAN_OWNER','actual_owner_feedback':True,'disposition':disposition,'revision':rev,'candidate_sha256':sha,'evidence_sha256':proof}
def repair(r,old):
 r['feedback'].update(events=[event()],latest_event_seq=1,candidate_frozen_after_event_seq=1,repair={'rejection_seqs':[1],'candidate_revision':2,'candidate_sha256':B,'reviewer_id':'fictional-product','trace_sha256':D(15),'correction_sha256':D(31)})
 ns['remediation'](old)
def add_event(r,e):f=r['feedback'];f['events'].append(e);f['latest_event_seq']=len(f['events'])
def twod(r):r['world_truth'].update(declared_target='TWO_D',genre='OTHER_GAME',actual_world='STATIC_IMAGE_25D',mechanics='REAL_GAME_ACTIONS',actual_geometry=False,actual_3d_camera=False)
def case(name,mut,expected):
 x,y=copy.deepcopy(base),copy.deepcopy(o);mut(x,y);a=check(x,y);assert bool(a)==expected,(name,a);print('PASS',name,a)
if __name__=='__main__':
 case('consistent fictional 3D',lambda x,y:None,False)
 case('consistent real 2D mechanic not 3D',lambda x,y:twod(x),False)
 case('old rejection repair on newer revision',repair,False)
 case('missing first-use section',lambda x,y:x.pop('first_use'),True)
 case('malformed owner field',lambda x,y:x.update(owner_user_id=[]),True)
 case('missing one stage',lambda x,y:x['first_use']['stages'].pop(),True)
 case('next action unknown',lambda x,y:x['first_use']['stages'][3].update(verdict='NOT_TESTED'),True)
 case('first action exceeds cold-start',lambda x,y:x['first_use']['stages'][1].update(at_ms=10001),True)
 for k,v in [('fresh_start',False),('prior_source_or_script',True),('prefilled_or_restored_state',True),('external_help',True),('injected_or_auto_completed',True),('diagnostic_or_prototype',True)]:
  case(k,lambda x,y:x['first_use'].update({k:v}),True)
 case('same stage evidence',lambda x,y:x['first_use']['stages'][3].update(evidence_sha256=D(100)),True)
 case('maker disguised',lambda x,y:x['first_use'].update(tester_id=' FICTIOnAL-maker '),True)
 case('AI passed off as human',lambda x,y:x['first_use'].update(tester_kind='HUMAN_UI'),True)
 case('audit incomplete',lambda x,y:x['feedback'].update(history_complete=False),True)
 case('auditor same tester',lambda x,y:x['feedback'].update(auditor_id='fictional-product'),True)
 case('legacy denies latest event',lambda x,y:add_event(x,event()),True)
 case('claimed repair omits old owner event',lambda x,y:ns['remediation'](y),True)
 case('real user rejects current revision',lambda x,y:(repair(x,y),add_event(x,event(2,2,B,D(40)))),True)
 case('same hash old revision rename',lambda x,y:(repair(x,y),x['feedback']['events'][0].update(candidate_sha256=B)),True)
 case('current veto later verbal acceptance same SHA',lambda x,y:(repair(x,y),add_event(x,event(2,2,B,D(40))),add_event(x,event(3,2,B,D(41),'ACCEPT_FIRST_USE'))),True)
 case('latest rejection of old revision after freeze',lambda x,y:(repair(x,y),add_event(x,event(2,1,D(32),D(40)))),True)
 case('repair stale revision',lambda x,y:(repair(x,y),x['feedback']['repair'].update(candidate_revision=1)),True)
 case('repair failed actual actor kind',lambda x,y:(repair(x,y),x['feedback']['events'][0].update(actor_kind='AI_UI')),True)
 case('repair event from separate user id',lambda x,y:(repair(x,y),x['feedback']['events'][0].update(actor_id='other-owner')),True)
 case('missing latest event seq',lambda x,y:(repair(x,y),x['feedback'].update(latest_event_seq=0)),True)
 case('bool instead of numeric revision',lambda x,y:x.update(revision=True),True)
 for k,v in [('external_video_or_concept_only',True),('actual_full_core_loop',False),('reference_identity_sha256',D(190)),('reference_version_evidence_sha256',None)]:
  case(k,lambda x,y:x['reference_fidelity'].update({k:v}),True)
 case('one material comparison veto',lambda x,y:x['reference_fidelity']['shots'][3].update(verdict='FAIL'),True)
 case('reference image reused as actual candidate',lambda x,y:x['reference_fidelity']['shots'][3].update(candidate_capture_sha256=D(114)),True)
 case('reference capture concept art only',lambda x,y:x['reference_fidelity']['shots'][2].update(actual_runtime=False),True)
 case('image-only 2.5D under true 3D requirement',lambda x,y:x['world_truth'].update(actual_world='STATIC_IMAGE_25D',actual_geometry=False,actual_3d_camera=False),True)
 case('static visual proxy no real mechanics',lambda x,y:x['world_truth'].update(mechanics='STATIC_OR_SPECTATOR'),True)
 case('generic game click not simulator mechanics',lambda x,y:x['world_truth'].update(mechanics='REAL_GAME_ACTIONS'),True)
 case('truthful hybrid world',lambda x,y:x['world_truth'].update(declared_target='HYBRID_3D_WORLD',actual_world='HYBRID_3D_WORLD'),False)
 for k in ['candidate_sha256','reference_version_evidence_sha256','environment_sha256']:
  case('stale shot '+k,lambda x,y:x['reference_fidelity']['shots'][0].update({k:D(193)}),True)
 print('44 fictional in-memory cases; no actual owner history/identity, visual quality, human retention or release proved.')
