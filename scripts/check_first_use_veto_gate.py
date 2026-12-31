#!/usr/bin/env python3
"""Supplemental declaration consistency, never actual evidence or approval."""
import json,sys
from check_owner_delivery_gate import check as old_check,digest,ident,integer,unique,text
def exact(o,fields):return type(o) is dict and set(o)==set(fields.split())
def load(p):
 with open(p,encoding='utf-8') as f:
  raw=f.read(2000001)
 if len(raw)>2000000:raise ValueError('size')
 return json.loads(raw,object_pairs_hook=unique,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('constant')))
def assess(r,o):
 issues=[]
 def need(ok,code):
  if not ok and code not in issues:issues.append(code)
 if not exact(r,'schema candidate_sha256 environment_sha256 maker_id revision version_label owner_user_id first_use feedback reference_fidelity world_truth'):return ['record-shape']
 b,e,m=r['candidate_sha256'],r['environment_sha256'],ident(r['maker_id'])
 rev,owner=r['revision'],ident(r['owner_user_id'])
 need(type(r['schema']) is int and r['schema']==1 and digest(b) and digest(e) and m and owner and owner!=m and integer(rev) and rev>0 and text(r['version_label']),'candidate-identity')
 need(not old_check(o) and o['candidate_sha256']==b and o['environment_sha256']==e and ident(o['maker_id'])==m,'legacy-owner-record-binding')
 s=r['first_use']; old=o['first_session']
 if not exact(s,'tester_id tester_kind actual_ui ordinary_input fresh_start external_help prior_source_or_script prefilled_or_restored_state injected_or_auto_completed diagnostic_or_prototype trace_sha256 stages'):return issues+['first-use-shape']
 tester=ident(s['tester_id'])
 product=[v for v in o['reviews'] if v['role']=='PRODUCT'][0]
 need(tester and tester not in {owner,m} and tester==ident(old['tester_id'])==ident(product['reviewer_id']) and s['tester_kind']==old['tester_kind']==product['reviewer_kind'] and s['tester_kind'] in ('AI_UI','HUMAN_UI') and digest(s['trace_sha256']) and s['trace_sha256']==product['trace_sha256'],'first-use-actor-binding')
 need(all(s[k] is True for k in ('actual_ui','ordinary_input','fresh_start')) and all(s[k] is False for k in ('external_help','prior_source_or_script','prefilled_or_restored_state','injected_or_auto_completed','diagnostic_or_prototype')),'not-a-real-unaided-first-use')
 stages=s['stages']; names=['GOAL','FIRST_ACTION','VISIBLE_OUTCOME','NEXT_ACTION']
 if not isinstance(stages,list) or len(stages)!=4:return issues+['four-first-use-stages']
 if not all(exact(v,'stage verdict visible_cue at_ms evidence_sha256 ordinary_ui') for v in stages):return issues+['first-use-stage-shape']
 need([v['stage'] for v in stages]==names,'four-first-use-stages')
 evidence={s['trace_sha256']} if digest(s['trace_sha256']) else set()
 times=[]
 for v in stages:
  p=v['evidence_sha256'];need(v['verdict']=='PASS' and text(v['visible_cue']) and v['ordinary_ui'] is True and digest(p) and p not in evidence,'first-use-stage-veto')
  if digest(p): evidence.add(p)
  times.append(v['at_ms'])
 if all(integer(t) for t in times):
  need(times==sorted(times) and 0<times[0]==old['goal_ms'] and times[1]<=10000 and times[2]<=old['core_loop_ms'] and times[3]<=old['core_loop_ms']+10000 and times[3]<=old['observed_window_ms'],'first-use-time-order')
 else:need(False,'first-use-time-order')
 f=r['feedback'];of=o['owner_feedback']
 if not exact(f,'auditor_id audit_sha256 history_complete through_revision latest_event_seq candidate_frozen_after_event_seq events repair'):return issues+['feedback-shape']
 aud=ident(f['auditor_id']);p=f['audit_sha256']
 need(aud and aud not in {owner,m,tester} and digest(p) and p not in evidence and f['history_complete'] is True and type(f['through_revision']) is int and f['through_revision']==rev,'feedback-audit-unresolved')
 if digest(p):evidence.add(p)
 events=f['events']; latest=None; rejections=[]; revision_map={rev:b} if integer(rev) and digest(b) else {}; hash_map={b:rev} if integer(rev) and digest(b) else {}
 if not isinstance(events,list) or len(events)>10000:return issues+['feedback-shape']
 need(type(f['latest_event_seq']) is int and f['latest_event_seq']==len(events) and integer(f['candidate_frozen_after_event_seq']) and f['candidate_frozen_after_event_seq']<=len(events),'feedback-checkpoint')
 for seq,event in enumerate(events,1):
  if not exact(event,'seq actor_id actor_kind actual_owner_feedback disposition revision candidate_sha256 evidence_sha256'):return issues+['feedback-event-shape']
  er,eb,ep=event['revision'],event['candidate_sha256'],event['evidence_sha256']
  need(type(event['seq']) is int and event['seq']==seq and ident(event['actor_id'])==owner and event['actor_kind']=='HUMAN_OWNER' and event['actual_owner_feedback'] is True and event['disposition'] in ('REJECT_FIRST_USE','REJECT_OTHER','ACCEPT_FIRST_USE','OTHER'),'feedback-actor-or-event')
  valid=integer(er) and 0<er<=rev and digest(eb)
  need(valid and revision_map.get(er,eb)==eb and hash_map.get(eb,er)==er,'feedback-candidate-revision')
  if valid:revision_map[er]=eb;hash_map[eb]=er
  need(digest(ep) and ep not in evidence,'feedback-evidence')
  if digest(ep):evidence.add(ep)
  if event['disposition'] in ('REJECT_FIRST_USE','REJECT_OTHER'):
   latest=event;rejections.append(seq)
   need(eb!=b and er!=rev,'current-owner-rejection-veto')
 if latest is None:
  need(f['repair'] is None and of['status']=='NO_REJECTION','feedback-contradicts-legacy')
 else:
  x=f['repair']; rem=of['remediation']
  if not exact(x,'rejection_seqs candidate_revision candidate_sha256 reviewer_id trace_sha256 correction_sha256') or not isinstance(rem,dict):
   need(False,'owner-repair-unresolved')
  else:
   need(of['status']=='REMEDIATED_EXACT_CANDIDATE' and of['rejection_sha256']==latest['evidence_sha256'] and rem['prior_candidate_sha256']==latest['candidate_sha256'] and rem['candidate_sha256']==b and integer(latest['revision']) and latest['revision']<rev and isinstance(x['rejection_seqs'],list) and all(type(i) is int for i in x['rejection_seqs']) and x['rejection_seqs']==rejections and integer(f['candidate_frozen_after_event_seq']) and latest['seq']<=f['candidate_frozen_after_event_seq'] and type(x['candidate_revision']) is int and x['candidate_revision']==rev and x['candidate_sha256']==b and ident(x['reviewer_id'])==tester and x['trace_sha256']==s['trace_sha256'] and digest(x['correction_sha256']) and x['correction_sha256']==rem['evidence_sha256'] and x['correction_sha256'] not in evidence,'owner-repair-unresolved')
 c=r['reference_fidelity']; oc=o['comparator']
 if not exact(c,'player_id player_kind reference_identity_sha256 reference_version_evidence_sha256 reference_play_sha256 actual_full_core_loop ordinary_input external_video_or_concept_only auto_or_injected evidence_scope shots'):return issues+['reference-shape']
 need(ident(c['player_id']) and ident(c['player_id']) not in (m,owner) and c['player_kind'] in ('AI_UI','HUMAN_UI') and c['reference_identity_sha256']==oc['identity_sha256'] and c['reference_play_sha256']==oc['play_evidence_sha256'] and digest(c['reference_version_evidence_sha256']) and c['actual_full_core_loop'] is True and c['ordinary_input'] is True and c['external_video_or_concept_only'] is False and c['auto_or_injected'] is False and c['evidence_scope']=='ACTUAL_FULL_LOOP','reference-not-actual')
 roles=['ENTRY','GAMEPLAY','CAMERA','MATERIAL','HUD','ACTION_FEEDBACK','RESULT']; shots=c['shots']
 if not isinstance(shots,list) or len(shots)!=len(roles):return issues+['reference-comparison-shape']
 rs=set();cs=set();loop_r=set();loop_c=set()
 for x in shots:
  if not exact(x,'role reference_sha256 candidate_capture_sha256 reference_version_evidence_sha256 candidate_sha256 environment_sha256 actual_runtime same_state_context actual_comparison_note verdict'):return issues+['reference-comparison-shape']
  rr,cc=x['reference_sha256'],x['candidate_capture_sha256']
  need(x['reference_version_evidence_sha256']==c['reference_version_evidence_sha256'] and x['candidate_sha256']==b and x['environment_sha256']==e,'reference-shot-version-mismatch')
  need(digest(rr) and digest(cc) and rr!=cc and x['actual_runtime'] is True and x['same_state_context'] is True and text(x['actual_comparison_note']) and x['verdict']=='PASS','reference-critical-veto')
  if digest(rr):rs.add(rr)
  if digest(cc):cs.add(cc)
  if x['role'] in ('ENTRY','GAMEPLAY','ACTION_FEEDBACK','RESULT'):
   if digest(rr):loop_r.add(rr)
   if digest(cc):loop_c.add(cc)
 need([x['role'] for x in shots]==roles and not rs&cs and len(loop_r)==4 and len(loop_c)==4,'reference-real-loop-captures')
 w=r['world_truth']
 if not exact(w,'declared_target target_source_sha256 genre actual_world mechanics actual_geometry actual_3d_camera forced_static_substitution actual_input_result evidence_sha256'):return issues+['world-truth-shape']
 need(digest(w['target_source_sha256']) and digest(w['evidence_sha256']) and w['target_source_sha256']!=w['evidence_sha256'] and w['actual_input_result'] is True and w['genre'] in ('SIMULATION','OTHER_GAME') and w['mechanics'] in ('REAL_SIMULATION_ACTIONS','REAL_GAME_ACTIONS') and w['forced_static_substitution'] is False and type(w['actual_geometry']) is bool and type(w['actual_3d_camera']) is bool,'world-truth-evidence')
 if w['genre']=='SIMULATION':need(w['mechanics']=='REAL_SIMULATION_ACTIONS','simulation-mechanics-veto')
 if w['declared_target']=='TRUE_3D':
  need(w['actual_world']=='TRUE_3D' and w['actual_geometry'] is True and w['actual_3d_camera'] is True,'true-3d-veto')
 elif w['declared_target']=='HYBRID_3D_WORLD':
  need(w['actual_world']=='HYBRID_3D_WORLD' and w['actual_geometry'] is True and w['actual_3d_camera'] is True,'hybrid-3d-veto')
 elif w['declared_target']=='TWO_D':
  need(w['actual_world'] in ('INTERACTIVE_2D','STATIC_IMAGE_25D') and w['actual_geometry'] is False and w['actual_3d_camera'] is False,'two-d-scope-mismatch')
 else:need(False,'world-target-unresolved')
 return issues
def check(r,o):
 try:return assess(r,o)
 except (ValueError,TypeError,KeyError,IndexError,AttributeError,OverflowError,RecursionError):return ['invalid-input']
def main():
 try:
  if len(sys.argv)!=4 or sys.argv[2]!='--owner-record':raise ValueError
  issues=check(load(sys.argv[1]),load(sys.argv[3]))
 except (OSError,ValueError,TypeError,KeyError,UnicodeError,RecursionError):issues=['invalid-input']
 print(json.dumps({'status':'HOLD' if issues else 'RECORD_CONSISTENT_ONLY','issue_codes':sorted(set(issues)),'owner_delivery_approved':False,'release_approved':False,'actual_first_use_proven':False,'human_testing_proven':False,'manual_review':['authenticate-owner-history-and-identity','actual-four-stage-untutored-visible-play','independent-existing-gates-and-evidence-bytes']},ensure_ascii=False))
 return int(bool(issues))
if __name__=='__main__':sys.exit(main())
