"""Synthetic claims only. No real game, user, assets, or market evidence."""
import copy,json,pathlib,subprocess,sys,tempfile,hashlib
CHECK=pathlib.Path(__file__).with_name('check_owner_delivery_gate.py')
D=lambda n:format(n,'064x')
B,E=D(1),D(2)
def proof(n):return {'status':'PASS','candidate_sha256':B,'evidence_sha256':D(n)}
record={'schema':1,'candidate_sha256':B,'environment_sha256':E,'maker_id':'fictional-maker',
'owner_feedback':{'status':'NO_REJECTION','rejection_sha256':None,'remediation':None},
'rights':proof(3),
'comparator':{'status':'PASS','identity_sha256':D(4),'play_evidence_sha256':D(5),'named_required':True,'relation':'EXACT_NAMED','ordinary_ui':True,'screens_match':True,'environment_sha256':E,'complete':['WELCOME','ACTION','MOTION','RESULT']},
'first_session':{**proof(6),'tester_id':'fictional-product','tester_kind':'AI_UI','environment_sha256':E,'unaided':True,'answers_or_script':False,'autoplay_or_state_injection':False,'goal_ms':9000,'core_loop_ms':80000,'observed_window_ms':290000,'active_meaningful_ms':210000,'padding_counted':False,'full_result_observed':True},
'play_value':{**proof(7),'environment_sha256':E,'input_changes_visible_state':True,'recoverable_mistake':True,'second_distinct_mechanism':True,'voluntary_replay':True,'strategy_status':'TWO_OBSERVED','strategy_evidence_sha256':D(8),'strategy_na_reason':None},
'reviews':[
 {'role':'VISUAL','reviewer_id':'fictional-visual','reviewer_kind':'AI_UI','critical':{k:'PASS' for k in ('welcome','art_material','hud','motion','result','comparative_floor')},'verdict':'PASS','candidate_sha256':B,'environment_sha256':E,'independent':True,'saw_answer_script_or_other_review':False,'actual_ui_review':True,'negative_calibration_rejected':True,'calibration_sha256':D(9),'capture_sha256':D(10),'trace_sha256':D(11),'review_sha256':D(12)},
 {'role':'PRODUCT','reviewer_id':'fictional-product','reviewer_kind':'AI_UI','critical':{k:'PASS' for k in ('cold_start','goal','decision_consequence','error_recovery','second_mechanism','replay','meaningful_3_to_5','comparative_floor')},'verdict':'PASS','candidate_sha256':B,'environment_sha256':E,'independent':True,'saw_answer_script_or_other_review':False,'actual_ui_review':True,'negative_calibration_rejected':True,'calibration_sha256':D(13),'capture_sha256':D(14),'trace_sha256':D(15),'review_sha256':D(16)}],
'targets':{'device':{**proof(17),'kind':'PHYSICAL_TARGET'},'audio':{**proof(18),'kind':'ACTUAL_LISTENING'},'language':{**proof(19),'kind':'ACTUAL_SWITCH_AND_RELOAD'},'save':{**proof(20),'kind':'NATURAL_OUTCOME_RELOAD'},'ads':{**proof(21),'kind':'NO_ADS_VERIFIED'}},
'education':{'kind':'NOT_CHILD_EDUCATION','evidence':None},
'claims':{'human_retention':False,'real_learning_gain':False,'revenue_verified':False}}
def change(fn):
 x=copy.deepcopy(record);fn(x);return x
def remediation(x):x['owner_feedback']={'status':'REMEDIATED_EXACT_CANDIDATE','rejection_sha256':D(30),'remediation':{**proof(31),'prior_candidate_sha256':D(32)}}
def education(x):
 x['education']={'kind':'CHILD_LANGUAGE_EDUCATION','evidence':{**proof(50),'not_quiz_shell':True,'variable_spatial_request':True,'old_path_fails_new_request':True,'meaningful_error_recoverable':True,'no_reward_for_error':True,'not_fixed_single_point_or_autowalk':True,'multiple_real_actions':True,'child_privacy_verified':True,'no_ads_or_purchase':True}}
 x['targets']['ads']['kind']='NO_ADS_VERIFIED'
cases=[
 ('complete fictional record',record,0),('owner rejection unresolved',change(lambda x:x['owner_feedback'].update(status='OPEN')),1),
 ('owner rejection remediated on new candidate',change(remediation),0),
 ('owner remediation on same old candidate',change(lambda x:(remediation(x),x['owner_feedback']['remediation'].update(prior_candidate_sha256=B))),1),
 ('rights status failed',change(lambda x:x['rights'].update(status='FAIL')),1),
 ('wrong named comparator substitute',change(lambda x:x['comparator'].update(relation='VERIFIED_PEER_NO_NAMED')),1),
 ('only image no actual motion',change(lambda x:x['comparator'].update(complete=['WELCOME','ACTION','RESULT'])),1),
 ('benchmark view mismatch',change(lambda x:x['comparator'].update(screens_match=False)),1),
 ('instructions shown before play',change(lambda x:x['first_session'].update(unaided=False)),1),
 ('goal too slow',change(lambda x:x['first_session'].update(goal_ms=10001)),1),
 ('core too slow',change(lambda x:x['first_session'].update(core_loop_ms=90001)),1),
 ('short session padded to 3 min',change(lambda x:x['first_session'].update(active_meaningful_ms=179999,padding_counted=True)),1),
 ('active time greater than observed',change(lambda x:x['first_session'].update(active_meaningful_ms=295000)),1),
 ('scripted win',change(lambda x:x['first_session'].update(autoplay_or_state_injection=True)),1),
 ('answers then play',change(lambda x:x['first_session'].update(answers_or_script=True)),1),
 ('missing result',change(lambda x:x['first_session'].update(full_result_observed=False)),1),
 ('tap only no consequence',change(lambda x:x['play_value'].update(input_changes_visible_state=False)),1),
 ('no recoverable error',change(lambda x:x['play_value'].update(recoverable_mistake=False)),1),
 ('only one mechanism',change(lambda x:x['play_value'].update(second_distinct_mechanism=False)),1),
 ('no voluntary replay',change(lambda x:x['play_value'].update(voluntary_replay=False)),1),
 ('strategy omission',change(lambda x:x['play_value'].update(strategy_status='NOT_APPLICABLE',strategy_na_reason=None)),1),
 ('strategy inapplicable independently reasoned',change(lambda x:x['play_value'].update(strategy_status='NOT_APPLICABLE',strategy_na_reason='Fictional genre with no strategic choices; independent manual rationale recorded')),0),
 ('single visual dimension veto',change(lambda x:x['reviews'][0]['critical'].update(art_material='FAIL')),1),
 ('one untested critical dimension',change(lambda x:x['reviews'][1]['critical'].update(replay='NOT_TESTED')),1),
 ('first session maker not independent',change(lambda x:x['first_session'].update(tester_id='fictional-maker')),1),
 ('first session recorded different environment',change(lambda x:x['first_session'].update(environment_sha256=D(99))),1),
 ('one dissent veto',change(lambda x:x['reviews'][1].update(verdict='FAIL')),1),
 ('same reviewer disguised by spaces/case',change(lambda x:x['reviews'][1].update(reviewer_id=' Fictional-Visual ')),1),
 ('maker reviews',change(lambda x:x['reviews'][0].update(reviewer_id='Fictional-Maker')),1),
 ('same reviewer evidence reused',change(lambda x:x['reviews'][1].update(trace_sha256=D(11))),1),
 ('different build',change(lambda x:x['reviews'][1].update(candidate_sha256=D(99))),1),
 ('different device environment',change(lambda x:x['reviews'][1].update(environment_sha256=D(99))),1),
 ('reviewer saw answer/key',change(lambda x:x['reviews'][1].update(saw_answer_script_or_other_review=True)),1),
 ('rating without real UI',change(lambda x:x['reviews'][0].update(actual_ui_review=False)),1),
 ('self score added',change(lambda x:x['reviews'][0].update(score=5)),1),
 ('calibration accepted bad example',change(lambda x:x['reviews'][0].update(negative_calibration_rejected=False)),1),
 ('software fps not physical device',change(lambda x:x['targets']['device'].update(kind='SIMULATED_MOBILE')),1),
 ('audio untested',change(lambda x:x['targets']['audio'].update(status='NOT_TESTED')),1),
 ('language stale build',change(lambda x:x['targets']['language'].update(candidate_sha256=D(99))),1),
 ('save fixture only',change(lambda x:x['targets']['save'].update(kind='SEEDED_FIXTURE_ONLY')),1),
 ('mock ads claimed production',change(lambda x:x['targets']['ads'].update(kind='MOCK_ONLY')),1),
 ('valid no-ad child language',change(education),0),
 ('child quiz shell',change(lambda x:(education(x),x['education']['evidence'].update(not_quiz_shell=False))),1),
 ('child old path wrongly succeeds',change(lambda x:(education(x),x['education']['evidence'].update(old_path_fails_new_request=False))),1),
 ('child mistake rewards',change(lambda x:(education(x),x['education']['evidence'].update(no_reward_for_error=False))),1),
 ('child fixed point or automatic route',change(lambda x:(education(x),x['education']['evidence'].update(not_fixed_single_point_or_autowalk=False))),1),
 ('child no change in actual space',change(lambda x:(education(x),x['education']['evidence'].update(variable_spatial_request=False))),1),
 ('child collects private data',change(lambda x:(education(x),x['education']['evidence'].update(child_privacy_verified=False))),1),
 ('child advertises purchases',change(lambda x:(education(x),x['education']['evidence'].update(no_ads_or_purchase=False))),1),
 ('child claims real learning',change(lambda x:(education(x),x['claims'].update(real_learning_gain=True))),1),
 ('claims human retention',change(lambda x:x['claims'].update(human_retention=True)),1),
 ('missing evidence',change(lambda x:x['rights'].update(evidence_sha256=None)),1),
 ('attempt auto deliver override',change(lambda x:x.update(owner_delivery_approved=True)),1),
]
def run(label,data,expected,extra=()):
 with tempfile.TemporaryDirectory() as t:
  p=pathlib.Path(t)/'fixture.json';p.write_text(json.dumps(data) if not isinstance(data,str) else data)
  q=subprocess.run([sys.executable,str(CHECK),str(p),*extra],capture_output=True,text=True)
  assert q.returncode==expected,(label,q.returncode,q.stdout,q.stderr)
  r=json.loads(q.stdout);assert r['status']==('HOLD' if expected else 'READY_FOR_INDEPENDENT_REVIEW'),r
  assert all(r[k] is False for k in ['owner_delivery_approved','release_approved','actual_game_quality_proven','human_metrics_proven']),r
  print('PASS',label)
for label,x,expected in cases: run(label,x,expected)
run('duplicate keys rejected','{"schema":1,"schema":1}',1)
# Explicit byte readback is optional for this consistency script, mandatory human evidence inspection.
with tempfile.TemporaryDirectory() as tmp:
 root=pathlib.Path(tmp); folder=root/'evidence'; folder.mkdir(); index={}
 def attach(v):
  if isinstance(v,dict):return {k:attach(x) for k,x in v.items()}
  if isinstance(v,list):return [attach(x) for x in v]
  if isinstance(v,str) and len(v)==64 and all(c in '0123456789abcdef' for c in v):
   data=('fictional sample '+v).encode();d=hashlib.sha256(data).hexdigest();f=d+'.txt';(folder/f).write_bytes(data);index[d]=f;return d
  return v
 x=attach(record);x['evidence_files']=index;p=root/'fixture.json'
 def bytes_run(name,value,expected,arg=True):
  p.write_text(json.dumps(value));q=subprocess.run([sys.executable,str(CHECK),str(p),*(['--evidence-root',str(folder)] if arg else [])],capture_output=True,text=True)
  assert q.returncode==expected,(name,q.stdout,q.stderr)
  r=json.loads(q.stdout);assert r['bytes_checked'] is (expected==0) and not r['owner_delivery_approved'] and not r['actual_game_quality_proven'];print('PASS',name)
 bytes_run('fictional bytes exactly verified, no actual quality',x,0)
 bytes_run('declared bytes without root',x,1,False)
 y=copy.deepcopy(x);y['evidence_files'].pop(next(iter(index)));bytes_run('missing evidence byte reference',y,1)
 name=next(iter(index.values()));f=folder/name;raw=f.read_bytes();f.write_bytes(b'tampered fictional file');bytes_run('tampered evidence rejected',x,1);f.write_bytes(raw)
 y=copy.deepcopy(x);y['evidence_files'][next(iter(index))]='../fixture.json';bytes_run('traversal denied',y,1)
 f.unlink();f.symlink_to(p);bytes_run('symlink denied',x,1)
run('empty public template cannot pass',json.loads((CHECK.parent.parent/'resources/owner-delivery-evidence.json').read_text()),1)
print(len(cases)+8,'fictional owner-delivery fixtures; no actual quality or delivery proved.')
