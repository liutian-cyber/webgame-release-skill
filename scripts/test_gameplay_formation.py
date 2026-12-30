#!/usr/bin/env python3
"""Synthetic outline checks only. No actual project, comparator, approval or player data."""
import copy,json,pathlib,subprocess,sys,tempfile
CHECK=pathlib.Path(__file__).with_name('check_gameplay_formation.py')
F={
 'schema':1,'direction':{'audience':'fictional casual players','player_intent':'arrange objects','platform':'fictional browser','budget_ceiling':'one free prototype','prospect_status':'hypothesis','prospect_evidence':'no market samples','stop_condition':'no meaningful choices'},
 'comparators':[{'title':'fictional sample','identity':'fictional edition','access':'UNAVAILABLE','observation_limit':'no direct input','evidence_refs':['fictional-search-note']}],
 'team':[{'reviewer':'role-a','proposal':'route puzzles','tradeoff':'low visual variety','objection':'repetition'},{'reviewer':'role-b','proposal':'sorting puzzles','tradeoff':'limited controls','objection':'monotony'}],
 'decision':{'selected':'route puzzles','rationale':'different ordering decisions','difference_from_comparator':'independent original rules','alternatives':['route puzzles','sorting puzzles'],'dissent_resolution':'test monotony in first slice'},
 'planned_level_ids':['intro','challenge'],
 'levels':[
 {'id':'intro','location':'fictional garden','objective':'deliver two parcels','new_mechanic':'choose path','player_actions':'drag path and confirm','resource_choices':'one shortcut or two slow steps','difficulty_reason':'one fork','fail_condition':'deliver wrong destination','retry':'restore last parcel','reward':'unlock next','ui_cues':'arrow and target','reuse_rationale':'first stage','success_condition':'both parcels at correct destination'},
 {'id':'challenge','location':'fictional square','objective':'deliver parcel before closing','new_mechanic':'time windows','player_actions':'choose order then drag','resource_choices':'early versus short route','difficulty_reason':'time window changes choice','fail_condition':'miss window','retry':'reroute one order','reward':'extra map','ui_cues':'visible deadline','reuse_rationale':'reuse controls to learn ordering','success_condition':'correct parcel within window'}],
 'first_slice':{'level_id':'intro','steps':[{'seconds':35,'action':'choose order','meaningful':True},{'seconds':90,'action':'route and react','meaningful':True},{'seconds':65,'action':'correct error and settle','meaningful':True}], 'onboarding':'first action indicated','natural_completion':'actual parcel receives feedback','replay_question':'try alternate route'},
 'gates':{'rights':'UNTESTED','art':'UNTESTED','prototype':'UNTESTED','owner_approval':'UNTESTED','platform':'UNTESTED'},
 'ads':{'optional':True,'ordinary_path':'free normal progression','reward':'optional hint','failure':'no award on cancel/duplicate'}
}
def run(label,mut=None,want='OUTLINE_STRUCTURE_ONLY',block=None):
    d=copy.deepcopy(F)
    if mut:mut(d)
    # Test first: old package cannot meet this structural contract.
    if not CHECK.exists():raise AssertionError('RED: gameplay formation checker missing from previous package')
    with tempfile.TemporaryDirectory() as td:
        p=pathlib.Path(td)/'fixture.json';p.write_text(json.dumps(d))
        r=subprocess.run([sys.executable,str(CHECK),str(p)],capture_output=True,text=True)
        assert r.returncode==(0 if want=='OUTLINE_STRUCTURE_ONLY' else 1),(label,r.stdout,r.stderr)
        e=json.loads(r.stdout)
    assert e['status']==want and e['implementation_authorized'] is False and e['release_authorized'] is False,(label,e)
    if block:assert block in e['declared_blockers'],(label,e)
    print('PASS',label)
run('honest unavailable comparator and complete outline',block='comparator-hands-on-unverified')
run('no audience',lambda d:d['direction'].update(audience=''),want='HOLD')
run('cannot claim unavailable without limits',lambda d:d['comparators'][0].update(observation_limit=''),want='HOLD')
run('false actual claim missing result',lambda d:d['comparators'][0].update(access='HANDS_ON'),want='HOLD')
run('reported actual with scoped evidence only',lambda d:d['comparators'][0].update(access='HANDS_ON',normal_input='touch',observed_result='fixture win',observed_replay='fixture second run'),block='art-unverified')
run('one reviewer insufficient',lambda d:d['team'].pop(),want='HOLD')
run('duplicate reviewer',lambda d:d['team'][1].update(reviewer='role-a'),want='HOLD')
run('decision from no alternative',lambda d:d['decision'].update(selected='unlisted'),want='HOLD')
run('missing dissent resolution',lambda d:d['decision'].update(dissent_resolution=''),want='HOLD')
run('omitted final stage',lambda d:d['levels'].pop(),want='HOLD')
run('duplicate stage',lambda d:d['levels'][1].update(id='intro'),want='HOLD')
run('missing retry',lambda d:d['levels'][1].update(retry=''),want='HOLD')
run('reskin repeats mechanic',lambda d:d['levels'][1].update(new_mechanic='choose path'),want='HOLD')
run('reused practice explicitly justified',lambda d:d['levels'][1].update(new_mechanic='choose path',practice_reuse=True,reuse_rationale='repeat path with a distinct resource limit'),block='art-unverified')
run('less than 180 active seconds',lambda d:d['first_slice']['steps'][1].update(seconds=20),want='HOLD')
run('waiting not active',lambda d:d['first_slice']['steps'][1].update(meaningful=False),want='HOLD')
run('long initial slice',lambda d:d['first_slice']['steps'][1].update(seconds=290),want='HOLD')
run('mandatory ad rejected',lambda d:d['ads'].update(optional=False),want='HOLD')
run('all claimed gates still never authorize',lambda d:d['gates'].update({k:'REPORTED_PASS' for k in d['gates']}),block='comparator-hands-on-unverified')
run('boolean duration rejected',lambda d:d['first_slice']['steps'][0].update(seconds=True),want='HOLD')
