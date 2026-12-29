#!/usr/bin/env python3
"""Synthetic-only tests. No real account, message or external effect."""
import copy,datetime as dt,importlib.util,json,tempfile,unittest,subprocess,sys
from pathlib import Path
import platform_quality_gate as g
NOW='2026-01-04T12:00:00Z'; NOTICE='2026-01-03T08:00:00Z'; FIX='2026-01-03T10:00:00Z'; TEST='2026-01-03T11:00:00Z'; PERM='2026-01-04T09:00:00Z'; APPROVE='2026-01-04T10:00:00Z'; READ='2026-01-04T11:00:00Z'; PRIOR='2026-01-01T11:00:00Z'; A='a'*64;B='b'*64;C='c'*64;D='d'*64

def e(kind,bound,at=READ,ref=None):return {'kind':kind,'ref':ref or 'fictional-'+kind.lower().replace('_','-')+'-'+g.canonical_sha(bound)[:12],'verified_at':at,'verified':True,'binding':bound}
def b(platform='gamemonetize',**kw):return {'studio':'fictional-studio','platform':g.platform(platform),**kw}
def base():
 l={'schema':2,'studio':'fictional-studio','platform':'gamemonetize','history_complete':True,'previous_digest':None,'accounts':['fictional-original','fictional-other'],'families':[{'family':'fictional-family','aliases':['fictional-family','known-rename'],'builds':[A,B,C]},{'family':'other','aliases':['other'],'builds':[D]}],'people':[{'person':'fictional-maker','aliases':['fictional-maker','maker-alias']},{'person':'fictional-reviewer','aliases':['fictional-reviewer','reviewer-alias']}],'notices':[],'recoveries':[],'receipts':[],'current_readback':None}
 l['current_readback']=e('OFFICIAL_ACCOUNT_READBACK',g.binding(l,history_digest=g.state_digest(l)));return l
def seal(l,old,at=None):
 l['previous_digest']=g.canonical_sha(old) if old else None
 if l.get('current_readback') is not None:l['current_readback']['binding']=g.binding(l,history_digest=g.state_digest(l));l['current_readback']['ref']='fictional-readback-'+g.state_digest(l)[:14]
 if at:l['current_readback']['verified_at']=at
 return l
def prior_for(l):
 old=base();old['platform']=l.get('platform','gamemonetize') if l.get('platform') in g.PLATFORMS else 'gamemonetize';return seal(old,None,PRIOR)
def req(**kw):
 r={'studio':'fictional-studio','platform':'gamemonetize','account':'fictional-original','family':'fictional-family','build_sha256':B,'operation':'RESUBMIT','owner_approval':None,'official_appeal_route':None};r.update(kw);r['owner_approval']=e('OWNER_ACTION_APPROVAL',g.request_binding(r,'fictional-family' if r['family']=='known-rename' else None),APPROVE);return r
def n(kind,id='notice-1',platform='gamemonetize'):
 x={'id':id,'kind':kind,'received_at':NOTICE,'account':'fictional-original','family':'fictional-family','build_sha256':A};x['evidence']=e('ATTEMPT_EVIDENCE' if kind=='UNKNOWN_EFFECT' else 'OFFICIAL_NOTICE',b(platform,account=x['account'],notice_id=id,family=x['family'],build_sha256=A,notice_kind=kind),NOTICE);return x
def recovery(id='notice-1',scope='BUILD_ONLY'):
 rb=b(account='fictional-original',notice_id=id,family='fictional-family',build_sha256=B)
 return {'notice_id':id,'kind':'QUALITY_REMEDIATION','fixed_family':'fictional-family','fixed_sha256':B,'maker':'fictional-maker','independent_reviewer':'fictional-reviewer','root_cause':e('ROOT_CAUSE_FIXED',rb,FIX),'checks':{k:{'status':'PASS','build_sha256':B,'evidence':e(v,{**rb,'check':k,'reviewer':'fictional-reviewer'},TEST)} for k,v in g.KEYS.items()},'permission':e('OFFICIAL_RESUBMISSION_PERMISSION',{**rb,'scope':scope},PERM),'scope':scope}
def effect(resolution):return {'notice_id':'notice-1','kind':'EFFECT_RECONCILIATION','resolution':resolution,'readback':e('OFFICIAL_EFFECT_READBACK',b(account='fictional-original',notice_id='notice-1',family='fictional-family',build_sha256=A,resolution=resolution),PERM)}
def with_notice(kind,r=None):l=base();l['notices']=[n(kind)];l['recoveries']=[r] if r else [];return l
def task(r):return {'id':'fixture-task','task_kind':'PUBLISHER_WRITE','status':'ready','lane':'publisher-write','dependencies':[],'acceptance':[{'criterion':'actual official receipt','verified':False}],'evidence':[],'release_identity':{k:r[k] for k in ('studio','platform','account','family','build_sha256','operation')}}
def package(l=None,r=None,old=None):
 l=copy.deepcopy(l if l is not None else base());r=copy.deepcopy(r or req());old=copy.deepcopy(old or prior_for(l));seal(l,old);return l,r,old,g.canonical_sha(old)
def next_snapshot(l,at):return seal(copy.deepcopy(l),l,at)
def write_check(l,r,at):return e('OFFICIAL_PREWRITE_READBACK',{**g.request_binding(r),'ledger_sha256':g.canonical_sha(l),'owner_approval_sha256':g.canonical_sha(r['owner_approval'])},at)
def acquire(l=None,r=None):
 l,r,old,sha=package(l,r);rows,tok=g.claim_release(l,r,NOW,[task(r)],'fixture-task','worker',previous=old,previous_sha256=sha);return l,r,rows,tok
class Gate(unittest.TestCase):
 def check(self,l,r=None,state='HOLD',old=None):
  # Malformed input stays malformed; only normal synthetic fixture readback digest is refreshed.
  if not isinstance(l,dict) or 'schema' not in l or 'current_readback' not in l:x=g.evaluate(l,r or req(),NOW)
  else:
   l,r,old,sha=package(l,r,old);x=g.evaluate(l,r,NOW,old,sha)
  self.assertEqual(x['state'],state,x);self.assertIs(x['automatic_submission_authorized'],False);return x
 def test_clean(self):self.check(base(),state='READY_FOR_HUMAN_REVIEW')
 def test_missing_history(self):self.check({})
 def test_missing_prior(self):l,r,old,sha=package();self.assertEqual(g.evaluate(l,r,NOW)['state'],'HOLD')
 def test_wrong_prior_digest(self):l,r,old,sha=package();self.assertEqual(g.evaluate(l,r,NOW,old,A)['state'],'HOLD')
 def test_false_history(self):l=base();l['history_complete']=False;self.check(l)
 def test_fake_boolean_history(self):l=base();l['history_complete']='true';self.check(l)
 def test_fake_boolean_evidence(self):l=base();l['current_readback']['verified']=1;self.check(l)
 def test_account_ban(self):self.check(with_notice('ACCOUNT_BANNED'),state='STOP')
 def test_permanent_rejection(self):self.check(with_notice('PERMANENT_REJECTION'),state='STOP')
 def test_renamed_game(self):self.check(with_notice('ACCOUNT_BANNED'),req(family='renamed-new-family',build_sha256=C),'STOP')
 def test_other_account(self):self.check(with_notice('ACCOUNT_BANNED'),req(account='fictional-other'),'STOP')
 def test_new_account(self):self.check(with_notice('ACCOUNT_BANNED'),req(account='new-unverified'),'STOP')
 def test_hard_override_recovery(self):self.check(with_notice('ACCOUNT_BANNED',recovery()),state='STOP')
 def test_hard_other_approval(self):l=with_notice('PERMANENT_REJECTION');l['recoveries']=[{'notice_id':'notice-1','approved':True}];self.check(l,state='STOP')
 def test_warning(self):self.check(with_notice('QUALITY_WARNING'))
 def test_rejection(self):self.check(with_notice('REJECTED'))
 def test_warning_other_title(self):self.check(with_notice('QUALITY_WARNING'),req(family='other',build_sha256=D))
 def test_repaired_warning(self):self.check(with_notice('QUALITY_WARNING',recovery()),state='READY_FOR_HUMAN_REVIEW')
 def test_same_bytes(self):x=recovery();x['fixed_sha256']=A;self.check(with_notice('QUALITY_WARNING',x))
 def test_fake_human_review(self):x=recovery();x['independent_reviewer']=x['maker'];self.check(with_notice('QUALITY_WARNING',x))
 def test_case_alias_review(self):x=recovery();x['independent_reviewer']='FICTIONAL-MAKER';self.check(with_notice('QUALITY_WARNING',x))
 def test_alt_alias_review(self):x=recovery();x['independent_reviewer']='maker-alias';self.check(with_notice('QUALITY_WARNING',x))
 def test_visual_model(self):x=recovery();x['checks']['visual_same_size']['evidence']['kind']='MOCK';self.check(with_notice('QUALITY_WARNING',x))
 def test_gameplay_not_tested(self):x=recovery();x['checks']['gameplay_real']['status']='NOT_TESTED';self.check(with_notice('REJECTED',x))
 def test_false_rights(self):x=recovery();x['checks']['rights_manual']['evidence']['verified']=False;self.check(with_notice('QUALITY_WARNING',x))
 def test_different_performance_build(self):x=recovery();x['checks']['performance_real']['build_sha256']=C;self.check(with_notice('QUALITY_WARNING',x))
 def test_same_ref_checks(self):x=recovery();ref=x['checks']['visual_same_size']['evidence']['ref'];[v['evidence'].update(ref=ref) for v in x['checks'].values()];self.check(with_notice('QUALITY_WARNING',x))
 def test_missing_root_cause(self):x=recovery();del x['root_cause'];self.check(with_notice('QUALITY_WARNING',x))
 def test_other_platform_result(self):x=recovery();x['permission']['kind']='OTHER_PLATFORM_PASS';self.check(with_notice('QUALITY_WARNING',x))
 def test_approval_predates_fix(self):x=recovery();x['permission']['verified_at']=NOTICE;self.check(with_notice('QUALITY_WARNING',x))
 def test_permission_not_in_readback(self):x=recovery();x['permission']['verified_at']=NOW;self.check(with_notice('QUALITY_WARNING',x))
 def test_wrong_candidate(self):self.check(with_notice('QUALITY_WARNING',recovery()),req(build_sha256=C))
 def test_only_build_scoped(self):self.check(with_notice('QUALITY_WARNING',recovery()),req(family='other',build_sha256=D))
 def test_build_scope_other_account(self):self.check(with_notice('QUALITY_WARNING',recovery()),req(account='fictional-other'))
 def test_broad_permission(self):self.check(with_notice('QUALITY_WARNING',recovery(scope='PLATFORM')),req(family='other',build_sha256=D),'READY_FOR_HUMAN_REVIEW')
 def test_broad_same_family_different_build(self):self.check(with_notice('QUALITY_WARNING',recovery(scope='PLATFORM')),req(build_sha256=C))
 def test_broad_old_sha_rename(self):self.check(with_notice('QUALITY_WARNING',recovery(scope='PLATFORM')),req(family='known-rename',build_sha256=A))
 def test_same_ref_two_notices(self):l=with_notice('QUALITY_WARNING',recovery());l['notices'].append(n('REJECTED','notice-2'));x=recovery('notice-2');x['permission']['ref']=l['recoveries'][0]['permission']['ref'];l['recoveries'].append(x);self.check(l)
 def test_unknown(self):self.check(with_notice('UNKNOWN_EFFECT'))
 def test_unknown_truthy(self):x=effect('VERIFIED_NO_EFFECT');x['readback']['verified']='true';self.check(with_notice('UNKNOWN_EFFECT',x))
 def test_existing_effect(self):self.check(with_notice('UNKNOWN_EFFECT',effect('EXISTING_EFFECT')))
 def test_existing_effect_renamed(self):self.check(with_notice('UNKNOWN_EFFECT',effect('EXISTING_EFFECT')),req(family='other',build_sha256=D))
 def test_confirmed_no_effect(self):self.check(with_notice('UNKNOWN_EFFECT',effect('VERIFIED_NO_EFFECT')),state='READY_FOR_HUMAN_REVIEW')
 def test_wrong_platform(self):self.check(base(),req(platform='y8'))
 def test_unrecognized_alias(self):r=req();r['platform']='game-monetize';self.check(base(),r)
 def test_alias_identity(self):l=base();l['platform']='taptap-maker';r=req(platform='taptap-play');l['notices']=[n('ACCOUNT_BANNED',platform='taptap')];self.check(l,r,'STOP')
 def test_stale(self):l=base();l['current_readback']['verified_at']='2026-01-02T11:00:00Z';self.check(l)
 def test_banned_stale(self):l=with_notice('ACCOUNT_BANNED');l['current_readback']['verified_at']='2026-01-03T09:00:00Z';self.check(l,state='STOP')
 def test_no_owner(self):r=req();r['owner_approval']=None;self.check(base(),r)
 def test_old_owner_string(self):r=req();r['owner_approval']='old-unused-approval';self.check(base(),r)
 def test_appeal_approved(self):r=req(operation='APPEAL');r['official_appeal_route']=e('OFFICIAL_APPEAL_ROUTE',{**g.request_binding(r),'notice_ids':['notice-1']},PERM);self.check(with_notice('ACCOUNT_BANNED'),r,'APPEAL_ONLY_REVIEW')
 def test_appeal_unapproved(self):self.check(with_notice('ACCOUNT_BANNED'),req(operation='APPEAL'))
 def test_appeal_old_route_string(self):r=req(operation='APPEAL');r['official_appeal_route']='old-route-ref';self.check(with_notice('ACCOUNT_BANNED'),r)
 def test_appeal_stale_route(self):r=req(operation='APPEAL');r['official_appeal_route']=e('OFFICIAL_APPEAL_ROUTE',{**g.request_binding(r),'notice_ids':['notice-1']},NOTICE);self.check(with_notice('ACCOUNT_BANNED'),r)
 def test_appeal_other_account_route(self):r=req(operation='APPEAL',account='fictional-other');r['official_appeal_route']=e('OFFICIAL_APPEAL_ROUTE',{**g.request_binding(req(operation='APPEAL')),'notice_ids':['notice-1']},PERM);self.check(with_notice('ACCOUNT_BANNED'),r)
 def test_readback_banned(self):self.check(with_notice('ACCOUNT_BANNED'),req(operation='READBACK'),'LOCAL_ONLY')
 def test_multiple_unresolved(self):l=with_notice('QUALITY_WARNING',recovery());l['notices'].append(n('REJECTED','notice-2'));self.check(l)
 def test_duplicate_notice(self):l=with_notice('QUALITY_WARNING');l['notices'].append(l['notices'][0]);self.check(l)
 def test_wrong_studio(self):self.check(base(),req(studio='renamed-studio'))
 def test_erased_prior_notice(self):old=with_notice('ACCOUNT_BANNED');seal(old,None,'2026-01-03T09:00:00Z');self.check(base(),state='STOP',old=old)
 def test_erased_prior_alias(self):old=base();seal(old,None,PRIOR);l=base();l['families'][0]['aliases'].remove('known-rename');self.check(l,old=old)
 def test_erased_prior_reviewer_alias(self):old=base();seal(old,None,PRIOR);l=base();l['people'][0]['aliases'].remove('maker-alias');self.check(l,old=old)
 def test_wrapper_ready(self):l,r,rows,tok=acquire();self.assertEqual(rows[0]['status'],'running');self.assertTrue(tok)
 def test_wrapper_banned(self):l,r,o,sha=package(with_notice('ACCOUNT_BANNED'));self.assertRaises(g.Invalid,g.claim_release,l,r,NOW,[task(r)],'fixture-task','worker',previous=o,previous_sha256=sha)
 def test_wrapper_fake_bool(self):r=req();self.assertRaises(g.Invalid,g.claim_release,True,r,NOW,[task(r)],'fixture-task','worker')
 def test_wrapper_missing_identity(self):l,r,o,sha=package();t=task(r);del t['release_identity'];self.assertRaises(g.Invalid,g.claim_release,l,r,NOW,[t],'fixture-task','worker',previous=o,previous_sha256=sha)
 def test_wrapper_wrong_build(self):l,r,o,sha=package();t=task(r);t['release_identity']['build_sha256']=C;self.assertRaises(g.Invalid,g.claim_release,l,r,NOW,[t],'fixture-task','worker',previous=o,previous_sha256=sha)
 def test_generic_claim_guard(self):m=g.lease_module();r=req();self.assertRaises(ValueError,m.claim,[task(r)],'fixture-task','worker',g.timestamp(NOW))
 def test_unmarked_upload_guard(self):m=g.lease_module();t=task(req());del t['release_identity'];t['next_action']='Upload game to platform';self.assertRaises(ValueError,m.claim,[t],'fixture-task','worker',g.timestamp(NOW))
 def test_generic_heartbeat_guard(self):l,r,rows,tok=acquire();self.assertRaises(ValueError,g.lease_module().heartbeat,rows,'fixture-task',tok,g.timestamp(NOW))
 def test_generic_finish_guard(self):l,r,rows,tok=acquire();self.assertRaises(ValueError,g.lease_module().finish,rows,'fixture-task',tok,g.timestamp(NOW),[{'criterion':'actual official receipt','verified':True}],[{'kind':'verified_artifact','reference':'anything'}])
 def test_new_ban_after_claim(self):l,r,rows,tok=acquire();next=next_snapshot(l,'2026-01-04T12:01:00Z');next['notices']=[n('ACCOUNT_BANNED')];seal(next,l);self.assertRaises(g.Invalid,g.heartbeat_release,next,r,'2026-01-04T12:02:00Z',rows,'fixture-task',tok,previous=l,previous_sha256=g.canonical_sha(l))
 def test_old_snapshot_after_claim(self):l,r,rows,tok=acquire();self.assertRaises(g.Invalid,g.prewrite_release,l,r,NOW,rows,'fixture-task',tok,previous=l,previous_sha256=g.canonical_sha(l))
 def test_prewriter_and_completion(self):
  l,r,rows,tok=acquire();v=next_snapshot(l,'2026-01-04T12:01:00Z');rows=g.prewrite_release(v,r,'2026-01-04T12:02:00Z',rows,'fixture-task',tok,previous=l,previous_sha256=g.canonical_sha(l),write_check=write_check(v,r,'2026-01-04T12:01:30Z'));self.assertEqual(rows[0]['release_preflight']['stage'],'WRITE_CHECKED')
  later=next_snapshot(v,'2026-01-04T12:04:00Z');rec={'task_id':'fixture-task','account':r['account'],'family':r['family'],'build_sha256':r['build_sha256'],'operation':r['operation'],'state':'IN_REVIEW'};rec['evidence']=e('OFFICIAL_RELEASE_READBACK',{**g.request_binding(r),'task_id':'fixture-task','state':'IN_REVIEW'},'2026-01-04T12:03:00Z');later['receipts']=[rec];seal(later,v);a=[{'criterion':'actual official receipt','verified':True}]
  done=g.finish_release(later,r,'2026-01-04T12:05:00Z',rows,'fixture-task',tok,a,rec,previous=v,previous_sha256=g.canonical_sha(v));self.assertEqual(done[0]['status'],'complete');self.assertEqual(done[0]['release_receipt']['state'],'IN_REVIEW');self.assertEqual(g.evaluate(later,r,'2026-01-04T12:05:00Z',v,g.canonical_sha(v))['state'],'HOLD')
 def test_finish_fake_artifact(self):l,r,rows,tok=acquire();v=next_snapshot(l,'2026-01-04T12:01:00Z');self.assertRaises(g.Invalid,g.finish_release,v,r,'2026-01-04T12:02:00Z',rows,'fixture-task',tok,[],{'kind':'verified_artifact','reference':'anything'},previous=l,previous_sha256=g.canonical_sha(l))
 def test_new_unknown_after_claim(self):l,r,rows,tok=acquire();v=next_snapshot(l,'2026-01-04T12:01:00Z');v['notices']=[n('UNKNOWN_EFFECT')];seal(v,l);self.assertRaises(g.Invalid,g.prewrite_release,v,r,'2026-01-04T12:02:00Z',rows,'fixture-task',tok,previous=l,previous_sha256=g.canonical_sha(l))
 def test_generic_unknown_reconcile_guard(self):
  l,r,rows,tok=acquire();m=g.lease_module();rows=m.unknown_effect(rows,'fixture-task',tok,g.timestamp(NOW),'fixture-timeout');self.assertRaises(ValueError,m.reconcile_ready,rows,'fixture-task',g.timestamp(NOW),'stopped','verified_no_effect')
 def test_release_no_effect_reconciliation(self):
  l,r,rows,tok=acquire();m=g.lease_module();rows=m.unknown_effect(rows,'fixture-task',tok,g.timestamp(NOW),'fixture-timeout');old=next_snapshot(l,'2026-01-04T12:01:00Z');z=n('UNKNOWN_EFFECT');z['build_sha256']=B;z['received_at']='2026-01-04T12:00:05Z';z['evidence']=e('ATTEMPT_EVIDENCE',b(account=z['account'],notice_id=z['id'],family=z['family'],build_sha256=B,notice_kind=z['kind']),z['received_at']);old['notices']=[z];seal(old,l)
  current=next_snapshot(old,'2026-01-04T12:03:00Z');x=effect('VERIFIED_NO_EFFECT');x['readback']=e('OFFICIAL_EFFECT_READBACK',b(account=z['account'],notice_id=z['id'],family=z['family'],build_sha256=B,resolution='VERIFIED_NO_EFFECT'),'2026-01-04T12:02:00Z');current['recoveries']=[x];seal(current,old);r['owner_approval']=e('OWNER_ACTION_APPROVAL',g.request_binding(r),'2026-01-04T12:03:00Z');out=g.reconcile_release_ready(current,r,'2026-01-04T12:04:00Z',rows,'fixture-task','worker-stopped',previous=old,previous_sha256=g.canonical_sha(old));self.assertEqual(out[0]['status'],'ready')
 def test_untyped_all_languages(self):
  m=g.lease_module()
  for action in ['提交游戏到平台','发行此游戏','Make latest title live','Send finished build to distribution portal','Roll out new build to production','Update store build now']:
   t=task(req());t.pop('task_kind');t.pop('release_identity');t['next_action']=action;self.assertRaises(ValueError,m.claim,[t],'fixture-task','worker',g.timestamp(NOW))
 def test_structured_local_external_conflict(self):
  m=g.lease_module()
  for kind in ['LOCAL','READ_ONLY']:
   for key,value in [('operation','UPDATE'),('action','publish'),('external_write','false'),('external_write',True)]:
    t=task(req());t.pop('release_identity');t['task_kind']=kind;t[key]=value;self.assertRaises(ValueError,m.claim,[t],'fixture-task','worker',g.timestamp(NOW))
 def test_typed_local_generic(self):
  m=g.lease_module();t=task(req());t.pop('release_identity');t['task_kind']='LOCAL';rows,tok=m.claim([t],'fixture-task','worker',g.timestamp(NOW));self.assertEqual(rows[0]['status'],'running')
 def test_typed_read_only_generic(self):
  m=g.lease_module();t=task(req());t.pop('release_identity');t['task_kind']='READ_ONLY';rows,tok=m.claim([t],'fixture-task','worker',g.timestamp(NOW));self.assertTrue(tok)
 def test_untyped_release_wrapper(self):
  l,r,o,sha=package();t=task(r);del t['task_kind'];self.assertRaises(g.Invalid,g.claim_release,l,r,NOW,[t],'fixture-task','worker',previous=o,previous_sha256=sha)
 def test_published_same_sha_operation_change(self):
  l=base();r=req(operation='UPDATE');rec={'task_id':'old-task','account':r['account'],'family':r['family'],'build_sha256':B,'operation':'PUBLISH','state':'PUBLISHED'};rec['evidence']=e('OFFICIAL_RELEASE_READBACK',{**g.request_binding(req(operation='PUBLISH')),'task_id':'old-task','state':'PUBLISHED'},PERM);l['receipts']=[rec];self.check(l,r)
 def test_legal_upload_submit_publish_state(self):
  l=base();r=req(operation='SUBMIT');rec={'task_id':'upload-task','account':r['account'],'family':r['family'],'build_sha256':B,'operation':'UPLOAD','state':'UPLOADED'};rec['evidence']=e('OFFICIAL_RELEASE_READBACK',{**g.request_binding(req(operation='UPLOAD')),'task_id':'upload-task','state':'UPLOADED'},PERM);l['receipts']=[rec];self.check(l,r,'READY_FOR_HUMAN_REVIEW');r=req(operation='PUBLISH');rec2={'task_id':'submit-task','account':r['account'],'family':r['family'],'build_sha256':B,'operation':'SUBMIT','state':'IN_REVIEW'};rec2['evidence']=e('OFFICIAL_RELEASE_READBACK',{**g.request_binding(req(operation='SUBMIT')),'task_id':'submit-task','state':'IN_REVIEW'},APPROVE);l['receipts'].append(rec2);self.check(l,r);rec3=copy.deepcopy(rec2);rec3['state']='APPROVED';rec3['evidence']=e('OFFICIAL_RELEASE_READBACK',{**g.request_binding(req(operation='SUBMIT')),'task_id':'submit-task','state':'APPROVED'},READ);l['receipts'].append(rec3);self.check(l,r,'READY_FOR_HUMAN_REVIEW')
 def test_other_account_uploaded_cannot_submit(self):
  l=base();r=req(operation='SUBMIT',account='fictional-other');q=req(operation='UPLOAD');rec={'task_id':'old-upload','account':q['account'],'family':q['family'],'build_sha256':B,'operation':'UPLOAD','state':'UPLOADED'};rec['evidence']=e('OFFICIAL_RELEASE_READBACK',{**g.request_binding(q),'task_id':'old-upload','state':'UPLOADED'},PERM);l['receipts']=[rec];self.check(l,r)
 def test_other_account_approved_cannot_publish(self):
  l=base();r=req(operation='PUBLISH',account='fictional-other');q=req(operation='SUBMIT');rec={'task_id':'old-submit','account':q['account'],'family':q['family'],'build_sha256':B,'operation':'SUBMIT','state':'APPROVED'};rec['evidence']=e('OFFICIAL_RELEASE_READBACK',{**g.request_binding(q),'task_id':'old-submit','state':'APPROVED'},PERM);l['receipts']=[rec];self.check(l,r)
 def test_other_account_published_cannot_update_family(self):
  l=base();r=req(operation='UPDATE',account='fictional-other',build_sha256=C);q=req(operation='PUBLISH');rec={'task_id':'old-publish','account':q['account'],'family':q['family'],'build_sha256':B,'operation':'PUBLISH','state':'PUBLISHED'};rec['evidence']=e('OFFICIAL_RELEASE_READBACK',{**g.request_binding(q),'task_id':'old-publish','state':'PUBLISHED'},PERM);l['receipts']=[rec];self.check(l,r)
 def test_prewriter_old_readback_rejected(self):
  l=base();l['current_readback']['verified_at']='2026-01-03T12:15:00Z';r=req();l,r,rows,tok=acquire(l,r);v=next_snapshot(l,'2026-01-03T12:16:00Z');self.assertRaises(g.Invalid,g.prewrite_release,v,r,'2026-01-04T12:01:00Z',rows,'fixture-task',tok,previous=l,previous_sha256=g.canonical_sha(l),write_check=write_check(v,r,'2026-01-04T12:00:30Z'))
 def test_prewrite_unbound_check(self):
  l,r,rows,tok=acquire();v=next_snapshot(l,'2026-01-04T12:01:00Z');self.assertRaises(g.Invalid,g.prewrite_release,v,r,'2026-01-04T12:02:00Z',rows,'fixture-task',tok,previous=l,previous_sha256=g.canonical_sha(l),write_check=True)
 def test_queue_marks_release_preflight(self):
  root=Path(g.__file__).parent.parent/'skills/game-ai-orchestration';sys.path.insert(0,str(root/'scripts'));f=root/'scripts/check_queue.py';spec=importlib.util.spec_from_file_location('queue_test',f);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);rows=json.loads((root/'fixtures/example-ledger.json').read_text());rows[0]['release_identity']=task(req())['release_identity'];rows[0]['task_kind']='PUBLISHER_WRITE';z=m.check(rows,g.timestamp('2027-01-04T09:00:00+08:00'));self.assertTrue(z['valid']);self.assertTrue(any(x['id']=='DESIGN' and x['action']=='release_preflight_required' for x in z['actions']))
 def test_blank_templates_hold(self):root=Path(g.__file__).parent.parent/'resources';l=json.loads((root/'platform-quality-ledger-blank.json').read_text());r=json.loads((root/'platform-quality-request-blank.json').read_text());self.assertEqual(g.evaluate(l,r,NOW)['state'],'HOLD')
 def cli(self,l,r,old,sha):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d);lp=p/'ledger.json';rp=p/'request.json';op=p/'old.json';lp.write_text(l if isinstance(l,str) else json.dumps(l));rp.write_text(json.dumps(r));op.write_text(json.dumps(old));z=subprocess.run([sys.executable,g.__file__,str(lp),str(rp),'--as-of',NOW,'--previous',str(op),'--previous-sha256',sha],capture_output=True,text=True);return z
 def test_cli_duplicate_json(self):l,r,o,sha=package();z=self.cli('{"schema":2,"schema":2}',r,o,sha);self.assertEqual(z.returncode,1);self.assertEqual(json.loads(z.stdout)['state'],'HOLD')
 def test_cli_terminal(self):l,r,o,sha=package(with_notice('ACCOUNT_BANNED'));z=self.cli(l,r,o,sha);self.assertEqual(z.returncode,1);self.assertEqual(json.loads(z.stdout)['state'],'STOP')
if __name__=='__main__':unittest.main()
