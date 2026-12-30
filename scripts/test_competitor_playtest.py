#!/usr/bin/env python3
"""All values and evidence IDs are invented. No live game or player included."""
import copy,json,pathlib,sys,subprocess,tempfile,hashlib
checker=pathlib.Path(__file__).with_name('check_competitor_playtest.py')
D=lambda i: format(i,'064x')
events=[{"phase":p,"elapsed_ms":t,"method":m,"before_state_sha256":D(i+101),"after_state_sha256":D(i+201),"capture_sha256":D(i+301),"observation":"fictional visible consequence"} for i,(p,t,m) in enumerate([
 ("START",10,"UI_INPUT"),("PLAY",20,"UI_INPUT"),("OUTCOME",40,"VISIBLE_STATE"),("REPLAY",60,"UI_INPUT"),("PLAY",80,"UI_INPUT"),("OUTCOME",100,"VISIBLE_STATE")])]
record={"schema":1,"access":{"status":"PERMITTED","evidence_sha256":D(1),"rules_reviewed":True,"no_bypass":True},
 "session":{"kind":"AI_UI","scope":"REPRESENTATIVE_LOOP","identity_evidence_sha256":D(2),"session_evidence_sha256":D(3),"natural_ui_only":True,"artifacts_privately_retained":True,"events":events,
 "claim":"SCOPED_PLAY","full_scope_evidence_sha256":None,"coverage":{"total_units":None,"completed_units":None},
 "human_metrics_claim":False,"commercial":{"ad_status":"NOT_OBSERVED","ad_evidence_sha256":None,"production_ad_interaction":False,"artificial_traffic":False},
 "optional_branches":{"hint":"NOT_OBSERVED","failure":"NOT_OBSERVED","save":"NOT_OBSERVED","audio":"NOT_OBSERVED"}},
 "analysis":[{"dimension":d,"kind":"OBSERVED","event_index":i,"observation":"fictional observation"} for i,d in enumerate(["VISUAL","MECHANICS","PROGRESSION","REPLAY"])]+[{"dimension":"MONETIZATION","kind":"UNKNOWN","event_index":None,"observation":"not observed"}],
 "adaptation":{"original_hypothesis":"fictional new rule tradeoff","copied_protected_content":False,"originality_review_sha256":D(6),"experiment":"compare a different original interaction","expected_observable":"count unaided first actions","rollback":"retain old original build","reviewer_id":"independent-evaluator","maker_id":"original-maker","decision":"TEST_PRIVATE","review_evidence_sha256":D(7)}}
def variant(fn):
 a=copy.deepcopy(record);fn(a);return a
cases=[
 ('scoped real sequence',record,0),
 ('promotional videos',variant(lambda a:a['session'].update(kind='MEDIA_ONLY')),1),
 ('permission blocked',variant(lambda a:a['access'].update(status='BLOCKED')),1),
 ('bypass denied',variant(lambda a:a['access'].update(no_bypass=False)),1),
 ('launch only no outcome',variant(lambda a:a['session'].update(events=a['session']['events'][:2])),1),
 ('no replay',variant(lambda a:a['session'].update(events=a['session']['events'][:3])),1),
 ('claim full play without complete coverage',variant(lambda a:a['session'].update(claim='FULL_PLAY')),1),
 ('faked human retention',variant(lambda a:a['session'].update(human_metrics_claim=True)),1),
 ('copied protected level',variant(lambda a:a['adaptation'].update(copied_protected_content=True)),1),
 ('paid ad click',variant(lambda a:a['session']['commercial'].update(production_ad_interaction=True)),1),
 ('artificial traffic',variant(lambda a:a['session']['commercial'].update(artificial_traffic=True)),1),
 ('claim observed ad without evidence',variant(lambda a:a['session']['commercial'].update(ad_status='NATURALLY_OBSERVED')),1),
 ('unearned ad test claim',variant(lambda a:a['session']['commercial'].update(ad_status='TESTED')),1),
 ('duplicate capture',variant(lambda a:a['session']['events'][1].update(capture_sha256=a['session']['events'][0]['capture_sha256'])),1),
 ('no real state change',variant(lambda a:a['session']['events'][1].update(after_state_sha256=a['session']['events'][1]['before_state_sha256'])),1),
 ('fake direct UI',variant(lambda a:a['session']['events'][0].update(method='STATE_INJECTION')),1),
 ('fabricated failure branch',variant(lambda a:a['session']['optional_branches'].update(failure='OBSERVED')),1),
 ('reviewer same alias',variant(lambda a:a['adaptation'].update(reviewer_id=' Original-Maker ')),1),
 ('unknown analysis as fact',variant(lambda a:a['analysis'][0].update(event_index=None)),1),
 ('missing revenue analysis',variant(lambda a:a['analysis'].pop()),1),
 ('extra SDK/revenue claims',variant(lambda a:a['session']['commercial'].update(sdk_verified=True,revenue_claim=True)),1),
 ('extra full commercial claim on demo',variant(lambda a:a['session'].update(scope='COMPLETE_DEMO',claim='DEMO_PLAY',full_scope_evidence_sha256=D(9),coverage={'total_units':2,'completed_units':2},claimed_commercial_game_completed=True)),1),
 ('replay observation refers to first start',variant(lambda a:a['analysis'][3].update(event_index=0)),1),
 ('publish decision',variant(lambda a:a['adaptation'].update(decision='RELEASE')),1),
 ('proper full play declared scope',variant(lambda a:a['session'].update(scope='COMPLETE_GAME',claim='FULL_PLAY',full_scope_evidence_sha256=D(9),coverage={'total_units':2,'completed_units':2})),0),
 ('complete authorized demo not commercial full',variant(lambda a:a['session'].update(scope='COMPLETE_DEMO',claim='DEMO_PLAY',full_scope_evidence_sha256=D(9),coverage={'total_units':2,'completed_units':2})),0),
 ('demo falsely promoted full commercial',variant(lambda a:a['session'].update(scope='COMPLETE_DEMO',claim='FULL_PLAY',full_scope_evidence_sha256=D(9),coverage={'total_units':2,'completed_units':2})),1),
 ('unknown audio mislabeled observed',variant(lambda a:a['session']['optional_branches'].update(audio='OBSERVED')),1),
 ('full play incomplete declared units',variant(lambda a:a['session'].update(scope='COMPLETE_GAME',claim='FULL_PLAY',full_scope_evidence_sha256=D(9),coverage={'total_units':3,'completed_units':2})),1),
]
for name,data,expected in cases:
 with tempfile.TemporaryDirectory() as t:
  p=pathlib.Path(t)/'fictional.json';p.write_text(json.dumps(data))
  r=subprocess.run([sys.executable,str(checker),str(p)],capture_output=True,text=True)
  assert r.returncode==expected,(name,r.returncode,r.stdout,r.stderr)
  j=json.loads(r.stdout);assert j['release_approved'] is False and j['actual_play_proven'] is False
  assert j['status']==('HOLD' if expected else 'RECORD_CONSISTENT_ONLY'),(name,j)
  print('PASS',name)
# Explicit local byte audit is distinct from reported consistency. Synthetic bytes are not real play.
with tempfile.TemporaryDirectory() as t:
 root=pathlib.Path(t); files=root/'evidence';files.mkdir()
 candidate=copy.deepcopy(record); index={}
 def attach(v):
  if isinstance(v,dict): return {k:attach(x) for k,x in v.items()}
  if isinstance(v,list): return [attach(x) for x in v]
  if isinstance(v,str) and len(v)==64 and all(c in '0123456789abcdef' for c in v):
   data=('fictional bytes '+v).encode(); d=hashlib.sha256(data).hexdigest()
   name=d+'.txt';(files/name).write_bytes(data);index[d]=name;return d
  return v
 candidate=attach(candidate);candidate['evidence_files']=index
 p=root/'fictional.json'
 def audit(name,obj,expected):
  p.write_text(json.dumps(obj))
  r=subprocess.run([sys.executable,str(checker),str(p),'--evidence-root',str(files)],capture_output=True,text=True)
  assert r.returncode==expected,(name,r.returncode,r.stdout,r.stderr)
  j=json.loads(r.stdout);assert j['release_approved'] is False and j['actual_play_proven'] is False
  assert j['bytes_checked'] is (expected==0),(name,j)
  print('PASS',name)
 audit('all referenced synthetic byte hashes verified',candidate,0)
 missing=copy.deepcopy(candidate); missing['evidence_files'].pop(next(iter(index)))
 audit('missing referenced digest',missing,1)
 altered=next(iter(index.values())); original=(files/altered).read_bytes()
 (files/altered).write_bytes(b'tampered fake evidence')
 audit('tampered bytes',candidate,1)
 (files/altered).write_bytes(original)
 traverse=copy.deepcopy(candidate);traverse['evidence_files'][next(iter(index))]='../fictional.json'
 audit('path traversal denied',traverse,1)
 link=files/altered; link.unlink();link.symlink_to(p)
 audit('symlink denied',candidate,1)
print(len(cases)+5,'fictional cases; no actual play or release proven.')
