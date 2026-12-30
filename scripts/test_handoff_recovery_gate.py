#!/usr/bin/env python3
"""Fictional two-stage workshop and token ledger report; no real runtime evidence."""
import copy,importlib,sys
from pathlib import Path
D=lambda n:format(n,'064x')
F={'schema':1,'candidate_sha256':D(1),'environment_sha256':D(2),
'control_handoff':{'kind':'USED','ordinary_ui':True,'source_surface_retired':True,'destination_active':True,'required_controls':['lever','pause'],'controls':[{'id':x,'enabled':True,'visible':True,'width':44,'height':42,'hit_target':True,'actual_action_changed_state':True,'evidence_sha256':D(10+i)} for i,x in enumerate(['lever','pause'])],'native_capture_sha256':D(3)},
'async_handoff':{'kind':'USED','request_id':'imaginary-job','attempt':2,'submission_before_terminal':9,'terminal_submission':12,'middle':{'request_id':'imaginary-job','attempt':2,'submission':9,'actual_submitted':True,'nonterminal':True,'semantic_change':True,'immutable':True,'evidence_sha256':D(7)},'source_bound':True,'origin_bound':True,'session_bound':True,'consumed_once':True,'delayed_notification_recovered':True,'stale_or_foreign_rejected':True,'retry_old_evidence_rejected':True,'evidence_sha256':D(8)},
'ledger_recovery':{'kind':'USED','operation_id':'imaginary-reservation','stored_operation_id':'imaginary-reservation','save_may_have_committed':True,'independent_readback':True,'matches_expected_identity':True,'balanced_once':True,'uncertain_result_not_announced':True,'foreign_identity_rejected':True,'retry_no_duplicate':True,'reload_confirmed':True,'evidence_sha256':D(9)}}
def mod(section,key,val):
 r=copy.deepcopy(F);r[section][key]=val;return r
def control(key,val):
 r=copy.deepcopy(F);r['control_handoff']['controls'][0][key]=val;return r
def mid(key,val):
 r=copy.deepcopy(F);r['async_handoff']['middle'][key]=val;return r
cases=[('fiction positive',F,False),('zero-sized wrapper does not substitute for actual control',control('width',0),True),('occluded hit',control('hit_target',False),True),('disabled actual control',control('enabled',False),True),('action had no consequence',control('actual_action_changed_state',False),True),('missing required control',mod('control_handoff','controls',F['control_handoff']['controls'][:1]),True),('old surface still live',mod('control_handoff','source_surface_retired',False),True),('wrong attempt',mid('attempt',1),True),('middle after terminal',mid('submission',13),True),('middle only timer',mid('actual_submitted',False),True),('middle mutable',mid('immutable',False),True),('middle no change',mid('semantic_change',False),True),('foreign origin accepted',mod('async_handoff','origin_bound',False),True),('stale attempt reused',mod('async_handoff','retry_old_evidence_rejected',False),True),('repeat consume',mod('async_handoff','consumed_once',False),True),('foreign stored identity',mod('ledger_recovery','stored_operation_id','foreign'),True),('ambiguous success announcement',mod('ledger_recovery','uncertain_result_not_announced',False),True),('no independent readback',mod('ledger_recovery','independent_readback',False),True),('duplicate balance change',mod('ledger_recovery','balanced_once',False),True),('reload not verified',mod('ledger_recovery','reload_confirmed',False),True),('unscoped omission',mod('ledger_recovery','kind','NOT_APPLICABLE'),True)]
all_no={'schema':1,'candidate_sha256':D(1),'environment_sha256':D(2),**{k:{'kind':'NOT_APPLICABLE','reason':'No such transition or durable operation in this fictional build.'} for k in ('control_handoff','async_handoff','ledger_recovery')}}
cases.append(('no applicable mechanisms, explicit reasons',all_no,False))
if '--baseline' in sys.argv:
 # Existing exact narrow gate accepts its own valid existing report. It has no handoff fields.
 # Use frozen fixture prefix without executing its own CLI tests.
 ns={'__file__':str(Path(__file__).with_name('test_completion_cache_gate.py'))}
 exec(Path(ns['__file__']).read_text().split("run('matched fictional")[0],ns)
 old=importlib.import_module('check_completion_cache_gate')
 assert old.check(ns['F'])==[]
 print('BASELINE OLD gate accepts valid existing report WITHOUT any of the 3 handoff scopes.')
 failures=[n for n,r,w in cases if bool(old.check(ns['F']))!=w]
 print('RED missing conditional handoff checks:',len(failures),failures)
 sys.exit(1 if failures else 0)
gate=importlib.import_module('check_handoff_recovery_gate')
for n,r,w in cases:
 issues=gate.check(r)
 assert bool(issues)==w,(n,issues)
 print('PASS',n)
print(len(cases),'fictional reported-structure assertions; not game/device/release approval.')
