#!/usr/bin/env python3
"""Optional structure check for declared transition evidence; not runtime or approval."""
import json,math,re,sys
def exact(o,keys): return isinstance(o,dict) and set(o)==set(keys.split())
def sha(v): return isinstance(v,str) and re.fullmatch(r'[a-f0-9]{64}',v) is not None
def identity(v):return isinstance(v,str) and 0<len(v.strip())<=120
def positive(v):return type(v) is int and v>0
def number(v):return type(v) in (int,float) and math.isfinite(v) and v>0
def truths(o,keys):return all(o[k] is True for k in keys.split())
def check(r):
 issues=[]
 if not exact(r,'schema candidate_sha256 environment_sha256 control_handoff async_handoff ledger_recovery') or type(r['schema']) is not int or r['schema']!=1 or not all(sha(r[k]) for k in ('candidate_sha256','environment_sha256')):return ['record-shape']
 def skip(o):return exact(o,'kind reason') and o['kind']=='NOT_APPLICABLE' and identity(o['reason'])
 c=r['control_handoff']
 if not skip(c):
  good=exact(c,'kind ordinary_ui source_surface_retired destination_active required_controls controls native_capture_sha256') and c['kind']=='USED' and truths(c,'ordinary_ui source_surface_retired destination_active') and sha(c['native_capture_sha256'])
  if good:
   ids,rows=c['required_controls'],c['controls']
   good=isinstance(ids,list) and 0<len(ids)<=100 and all(identity(x) for x in ids) and len(set(ids))==len(ids) and isinstance(rows,list) and len(rows)==len(ids) and all(exact(x,'id enabled visible width height hit_target actual_action_changed_state evidence_sha256') and identity(x['id']) and truths(x,'enabled visible hit_target actual_action_changed_state') and number(x['width']) and number(x['height']) and sha(x['evidence_sha256']) for x in rows) and {x['id'] for x in rows}==set(ids)
  if not good:issues.append('actual-control-handoff')
 a=r['async_handoff']
 if not skip(a):
  good=exact(a,'kind request_id attempt submission_before_terminal terminal_submission middle source_bound origin_bound session_bound consumed_once delayed_notification_recovered stale_or_foreign_rejected retry_old_evidence_rejected evidence_sha256') and a['kind']=='USED' and identity(a['request_id']) and all(positive(a[k]) for k in ('attempt','submission_before_terminal','terminal_submission')) and a['submission_before_terminal']<a['terminal_submission'] and truths(a,'source_bound origin_bound session_bound consumed_once delayed_notification_recovered stale_or_foreign_rejected retry_old_evidence_rejected') and sha(a['evidence_sha256'])
  if good:
   m=a['middle'];good=exact(m,'request_id attempt submission actual_submitted nonterminal semantic_change immutable evidence_sha256') and m['request_id']==a['request_id'] and type(m['attempt']) is int and m['attempt']==a['attempt'] and type(m['submission']) is int and m['submission']==a['submission_before_terminal'] and truths(m,'actual_submitted nonterminal semantic_change immutable') and sha(m['evidence_sha256'])
  if not good:issues.append('attempt-bound-actual-middle')
 l=r['ledger_recovery']
 if not skip(l):
  good=exact(l,'kind operation_id stored_operation_id save_may_have_committed independent_readback matches_expected_identity balanced_once uncertain_result_not_announced foreign_identity_rejected retry_no_duplicate reload_confirmed evidence_sha256') and l['kind']=='USED' and identity(l['operation_id']) and l['operation_id']==l['stored_operation_id'] and truths(l,'save_may_have_committed independent_readback matches_expected_identity balanced_once uncertain_result_not_announced foreign_identity_rejected retry_no_duplicate reload_confirmed') and sha(l['evidence_sha256'])
  if not good:issues.append('ambiguous-write-recovery')
 return issues
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate')
  d[k]=v
 return d
def main():
 try:
  if len(sys.argv)!=2:raise ValueError('argument')
  with open(sys.argv[1],encoding='utf8') as f:raw=f.read(2_000_001)
  if len(raw)>2_000_000:raise ValueError('size')
  issues=check(json.loads(raw,object_pairs_hook=unique,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite'))))
 except (ValueError,KeyError,OSError,TypeError,OverflowError,RecursionError):issues=['record-shape']
 print(json.dumps({'status':'HOLD' if issues else 'REPORTED_HANDOFF_CONSISTENT_ONLY','issue_codes':issues,'owner_delivery_approved':False,'release_approved':False,'manual_review_required':True}))
 return bool(issues)
if __name__=='__main__':sys.exit(main())
