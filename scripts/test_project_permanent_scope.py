#!/usr/bin/env python3
"""Anonymous synthetic scope cases; no real account, code, notice or external actions."""
import copy,unittest
import platform_quality_gate as g
from test_platform_quality_gate import base,req,e,seal,package,task,NOW,NOTICE,READ,PRIOR,A,B,C,D
E='e'*64; F='f'*64; G='1'*64

def pairs():
 l=base();l['platform']='y8';l['families'].append({'family':'fictional-third','aliases':['fictional-third','third-label'],'builds':[E,F]})
 l['families'][1]['aliases'].append('other-label');l['families'][1]['builds'].append(G)
 l['notices']=[notice(l,'fictional-notice-a','fictional-family',A),notice(l,'fictional-notice-b','other',D)]
 return l

def notice(l,id,fam,build,kind='PERMANENT_REJECTION'):
 n={'id':id,'kind':kind,'received_at':NOTICE,'account':'fictional-original','family':fam,'build_sha256':build}
 n['evidence']=e('OFFICIAL_NOTICE',g.binding(l,account=n['account'],notice_id=id,family=fam,build_sha256=build,notice_kind=kind),NOTICE);return n

def request(fam,sha,op='SUBMIT',account='fictional-original',canonical=None):
 r=req(platform='y8',family=fam,build_sha256=sha,operation=op,account=account);r['owner_approval']=e('OWNER_ACTION_APPROVAL',g.request_binding(r,canonical));return r

def evaluate(l,r,old=None):
 l,r,old,sha=package(l,r,old);out=g.evaluate(l,r,NOW,old,sha)
 assert out['automatic_submission_authorized'] is False
 return out

class Scope(unittest.TestCase):
 def test_both_projects_terminal(self):
  l=pairs()
  for fam,sha in [('fictional-family',A),('other',D)]:
   for op in g.WRITES:
    with self.subTest(fam=fam,op=op):self.assertEqual(evaluate(l,request(fam,sha,op))['state'],'STOP')
 def test_same_family_changed_build_not_escape(self):
  for fam,sha in [('fictional-family',B),('other',G)]:self.assertEqual(evaluate(pairs(),request(fam,sha))['state'],'STOP')
 def test_known_alias_and_account_not_escape(self):
  for fam,sha,canonical in [('known-rename',C,'fictional-family'),('OTHER-LABEL',G,'other')]:
   self.assertEqual(evaluate(pairs(),request(fam,sha,account='fictional-other',canonical=canonical))['state'],'STOP')
 def test_old_sha_claimed_as_other_known_family(self):self.assertEqual(evaluate(pairs(),request('fictional-third',A))['state'],'STOP')
 def test_old_sha_claimed_under_unknown_alias(self):self.assertEqual(evaluate(pairs(),request('entirely-new-alias',D))['state'],'STOP')
 def test_truly_distinct_claim_is_review_hold_not_account_ban(self):
  out=evaluate(pairs(),request('fictional-third',E));self.assertEqual(out['state'],'HOLD');self.assertIn('new-product',out['reason']);self.assertEqual(set(out['notices']),{'fictional-notice-a','fictional-notice-b'})
 def test_changed_material_or_code_without_independent_identity_is_hold(self):
  # A different hash/claimed new family may be a superficial reskin. Offline
  # ledger cannot determine code/asset/functional similarity; deny write.
  self.assertEqual(evaluate(pairs(),request('third-label',F,canonical='fictional-third'))['state'],'HOLD')
 def test_owner_approval_alone_not_clear_distinct_claim(self):
  l,r,old,sha=package(pairs(),request('fictional-third',E))
  with self.assertRaises(g.Invalid):g.claim_release(l,r,NOW,[task(r)],'fixture-task','worker',previous=old,previous_sha256=sha)
 def test_incomplete_history_new_family_hold(self):
  l=pairs();l['history_complete']=False;self.assertEqual(evaluate(l,request('fictional-third',E))['state'],'HOLD')
 def test_prior_known_notice_removal_cannot_unfreeze_rejected(self):
  previous=seal(pairs(),None,'2026-01-03T09:00:00Z');current=copy.deepcopy(previous);current['notices']=[];current['current_readback']['verified_at']=READ
  self.assertEqual(evaluate(current,request('fictional-family',B),previous)['state'],'STOP')
 def test_prior_removal_does_not_authorize_distinct_claim(self):
  previous=seal(pairs(),None,'2026-01-03T09:00:00Z');current=copy.deepcopy(previous);current['notices']=[current['notices'][1]];current['current_readback']['verified_at']=READ
  out=evaluate(current,request('fictional-third',E),previous);self.assertEqual(out['state'],'HOLD');self.assertIn('previous official notice lost or changed',out['reason'])
 def test_notice_evidence_mutation_not_admitted(self):
  previous=seal(pairs(),None,'2026-01-03T09:00:00Z');current=copy.deepcopy(previous);current['notices'][0]['evidence']['ref']='fictional-changed-reference';current['current_readback']['verified_at']=READ
  out=evaluate(current,request('fictional-third',E),previous);self.assertEqual(out['state'],'HOLD');self.assertIn('previous official notice lost or changed',out['reason'])
 def test_actual_account_ban_dominates_all(self):
  l=pairs();l['notices'].append(notice(l,'fictional-account-ban','other',D,'ACCOUNT_BANNED'))
  for account in ('fictional-original','fictional-other','new-unverified'):
   self.assertEqual(evaluate(l,request('fictional-third',E,account=account))['state'],'STOP')
 def test_unrelated_soft_warning_is_not_cleared_by_project_scope(self):
  l=pairs();l['notices'].append(notice(l,'fictional-third-warning','fictional-third',E,'QUALITY_WARNING'))
  self.assertEqual(evaluate(l,request('fictional-third',F))['state'],'HOLD')
 def test_readback_local_only_not_publisher_write(self):
  self.assertEqual(evaluate(pairs(),request('fictional-family',B,'READBACK'))['state'],'LOCAL_ONLY')
 def test_unrelated_platform_uses_separate_ledger(self):
  l=base();r=req(operation='SUBMIT');self.assertEqual(evaluate(l,r)['state'],'READY_FOR_HUMAN_REVIEW')

if __name__=='__main__':unittest.main()
