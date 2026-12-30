#!/usr/bin/env python3
"""Reported-evidence consistency only. Never authorizes owner delivery or release."""
import hashlib,json,os,re,stat,sys,unicodedata
from pathlib import Path
HASH=re.compile(r'[0-9a-f]{64}\Z')
def digest(x):return isinstance(x,str) and bool(HASH.fullmatch(x)) and x!='0'*64
def text(x):return isinstance(x,str) and 0<len(x.strip())<=2000 and not any(unicodedata.category(c) in {'Cc','Cf'} for c in x)
def ident(x):return unicodedata.normalize('NFKC',x).strip().casefold() if text(x) else ''
def integer(x):return type(x) is int and x>=0
def unique(items):
 out={}
 for k,v in items:
  if k in out:raise ValueError('duplicate key')
  out[k]=v
 return out
def check(a):
 issues=[]
 def need(ok,code):
  if not ok and code not in issues:issues.append(code)
 def keys(x,required,optional=''):
  req=set(required.split());need(isinstance(x,dict) and req<=set(x)<=req|set(optional.split()),'unknown-or-missing-fields')
 def yes(x,fields,code):
  need(all(x.get(k) is True for k in fields.split()),code)
 keys(a,'schema candidate_sha256 environment_sha256 maker_id owner_feedback rights comparator first_session play_value reviews targets education claims','evidence_files')
 b,e,m=a['candidate_sha256'],a['environment_sha256'],ident(a['maker_id'])
 need(type(a['schema']) is int and a['schema']==1 and digest(b) and digest(e) and bool(m),'candidate-identity')
 def proof(x,extra='',code='gate-unresolved'):
  keys(x,'status candidate_sha256 evidence_sha256 '+extra)
  need(x['status']=='PASS' and x['candidate_sha256']==b and digest(x['evidence_sha256']),code)
 f=a['owner_feedback'];keys(f,'status rejection_sha256 remediation')
 if f['status']=='NO_REJECTION':
  need(f['rejection_sha256'] is None and f['remediation'] is None,'owner-rejection-open')
 elif f['status']=='REMEDIATED_EXACT_CANDIDATE':
  x=f['remediation'];proof(x,'prior_candidate_sha256','owner-rejection-open')
  need(digest(f['rejection_sha256']) and digest(x['prior_candidate_sha256']) and x['prior_candidate_sha256']!=b,'owner-rejection-open')
 else:need(False,'owner-rejection-open')
 proof(a['rights'],code='rights-unresolved')
 c=a['comparator'];keys(c,'status identity_sha256 play_evidence_sha256 named_required relation ordinary_ui screens_match environment_sha256 complete')
 need(c['status']=='PASS' and digest(c['identity_sha256']) and digest(c['play_evidence_sha256']) and c['ordinary_ui'] is True and c['screens_match'] is True and c['environment_sha256']==e,'comparator-unresolved')
 need(type(c['named_required']) is bool and c['relation']==('EXACT_NAMED' if c['named_required'] else 'VERIFIED_PEER_NO_NAMED'),'named-comparator-mismatch')
 need(isinstance(c['complete'],list) and c['complete']==['WELCOME','ACTION','MOTION','RESULT'],'comparator-real-loop-missing')
 s=a['first_session'];proof(s,'tester_id tester_kind environment_sha256 unaided answers_or_script autoplay_or_state_injection goal_ms core_loop_ms observed_window_ms active_meaningful_ms padding_counted full_result_observed','first-session-unresolved')
 need(s['environment_sha256']==e and ident(s['tester_id']) and ident(s['tester_id'])!=m and s['tester_kind'] in {'AI_UI','HUMAN_UI'},'independent-first-session-mismatch')
 need(s['unaided'] is True and s['answers_or_script'] is False and s['autoplay_or_state_injection'] is False,'blind-play-invalid')
 need(integer(s['goal_ms']) and 0<s['goal_ms']<=10000 and integer(s['core_loop_ms']) and s['goal_ms']<=s['core_loop_ms']<=90000,'cold-start-or-loop-time')
 need(integer(s['active_meaningful_ms']) and integer(s['observed_window_ms']) and 180000<=s['active_meaningful_ms']<=s['observed_window_ms']<=300000 and s['padding_counted'] is False and s['full_result_observed'] is True,'meaningful-3-to-5-minute-loop')
 p=a['play_value'];proof(p,'environment_sha256 input_changes_visible_state recoverable_mistake second_distinct_mechanism voluntary_replay strategy_status strategy_evidence_sha256 strategy_na_reason','play-value-unresolved')
 need(p['environment_sha256']==e,'play-value-environment-mismatch')
 yes(p,'input_changes_visible_state recoverable_mistake second_distinct_mechanism voluntary_replay','actual-causal-play-and-replay')
 need(digest(p['strategy_evidence_sha256']) and ((p['strategy_status']=='TWO_OBSERVED' and p['strategy_na_reason'] is None) or (p['strategy_status']=='NOT_APPLICABLE' and text(p['strategy_na_reason']))),'strategy-evidence')
 v=a['reviews'];need(isinstance(v,list) and len(v)==2,'two-independent-reviews')
 roles=set();ids={m};captures=set();traces=set();reports=set();calibration=set()
 for x in v:
  keys(x,'role reviewer_id reviewer_kind critical verdict candidate_sha256 environment_sha256 independent saw_answer_script_or_other_review actual_ui_review negative_calibration_rejected calibration_sha256 capture_sha256 trace_sha256 review_sha256')
  role=x['role'];i=ident(x['reviewer_id'])
  need(role in {'VISUAL','PRODUCT'} and role not in roles and i and i not in ids,'independent-role-or-identity');roles.add(role);ids.add(i)
  # A dissent, absent verdict or wrong build is a veto, never outweighed by another reviewer.
  critical={'VISUAL':'welcome art_material hud motion result comparative_floor','PRODUCT':'cold_start goal decision_consequence error_recovery second_mechanism replay meaningful_3_to_5 comparative_floor'}
  need(x['reviewer_kind'] in {'AI_UI','HUMAN_UI'},'reviewer-kind')
  if role in critical:
   keys(x['critical'],critical[role]);need(all(v=='PASS' for v in x['critical'].values()),'critical-dimension-veto')
  if role=='PRODUCT':need(i==ident(s['tester_id']) and x['reviewer_kind']==s['tester_kind'],'product-reviewer-not-blind-tester')
  need(x['verdict']=='PASS' and x['candidate_sha256']==b and x['environment_sha256']==e,'review-veto-or-mismatch')
  need(x['independent'] is True and x['saw_answer_script_or_other_review'] is False and x['actual_ui_review'] is True,'review-not-blind-or-real')
  need(x['negative_calibration_rejected'] is True,'negative-calibration-failed')
  for k,seen in [('calibration_sha256',calibration),('capture_sha256',captures),('trace_sha256',traces),('review_sha256',reports)]:
   d=x[k];need(digest(d) and d not in seen,'review-evidence-missing-or-reused');seen.add(d)
 need(roles=={'VISUAL','PRODUCT'},'two-independent-reviews')
 t=a['targets'];keys(t,'device audio language save ads')
 kinds={'device':{'PHYSICAL_TARGET','REAL_TARGET_DESKTOP'},'audio':{'ACTUAL_LISTENING','INTENTIONALLY_SILENT_VERIFIED'},'language':{'ACTUAL_SWITCH_AND_RELOAD'},'save':{'NATURAL_OUTCOME_RELOAD'},'ads':{'NO_ADS_VERIFIED','OFFICIAL_NONBILLING_AD_AND_REAL_RECOVERY'}}
 for name,allowed in kinds.items():
  x=t[name];proof(x,'kind','target-'+name+'-unresolved');need(x['kind'] in allowed,'target-'+name+'-evidence-kind')
 ed=a['education'];keys(ed,'kind evidence')
 if ed['kind']=='NOT_CHILD_EDUCATION':need(ed['evidence'] is None,'education-claim-mismatch')
 elif ed['kind'] in {'CHILD_LANGUAGE_EDUCATION','CHILD_OTHER_EDUCATION'}:
  x=ed['evidence'];proof(x,'not_quiz_shell variable_spatial_request old_path_fails_new_request meaningful_error_recoverable no_reward_for_error not_fixed_single_point_or_autowalk multiple_real_actions child_privacy_verified no_ads_or_purchase','education-unresolved')
  yes(x,'not_quiz_shell old_path_fails_new_request meaningful_error_recoverable no_reward_for_error not_fixed_single_point_or_autowalk multiple_real_actions child_privacy_verified no_ads_or_purchase','child-education-veto')
  # Other child education still needs a real analogous consequence; the name means
  # a variable real in-game action result, not necessarily literal map movement.
  yes(x,'variable_spatial_request','child-request-no-consequence')
  need(t['ads']['kind']=='NO_ADS_VERIFIED','child-ads-or-purchase')
 else:need(False,'education-scope-unresolved')
 claims=a['claims'];keys(claims,'human_retention real_learning_gain revenue_verified')
 need(all(v is False for v in claims.values()),'unsupported-metrics-claim')
 return issues
def byte_check(a,root):
 # Flat private evidence folder; no filename or raw evidence printed, no symlinks.
 if root.is_symlink() or not root.is_dir():return False
 mapping=a['evidence_files'];required=set()
 def collect(x):
  if isinstance(x,dict):
   for k,v in x.items():
    if k!='evidence_files':
     if k.endswith('_sha256') and digest(v):required.add(v)
     else:collect(v)
  elif isinstance(x,list):
   for v in x:collect(v)
 collect(a)
 if not isinstance(mapping,dict) or required!=set(mapping) or len(mapping)>1000:return False
 size=0
 for d,name in mapping.items():
  if not isinstance(name,str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,199}',name) or name in {'.','..'}:return False
  fd=os.open(root/name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
  with os.fdopen(fd,'rb') as f:
   st=os.fstat(f.fileno());size+=st.st_size
   if not stat.S_ISREG(st.st_mode) or st.st_size>100_000_000 or size>500_000_000:return False
   h=hashlib.sha256();n=0
   while chunk:=f.read(1024*1024):
    n+=len(chunk);h.update(chunk)
    if n>st.st_size:return False
   if n!=st.st_size or h.hexdigest()!=d:return False
 return True
def main():
 bytes_checked=False
 try:
  if len(sys.argv) not in (2,4) or len(sys.argv)==4 and sys.argv[2]!='--evidence-root':raise ValueError
  p=Path(sys.argv[1])
  if p.stat().st_size>2_000_000:raise ValueError
  a=json.loads(p.read_text(encoding='utf-8'),object_pairs_hook=unique,parse_constant=lambda _:(_ for _ in ()).throw(ValueError()))
  issues=check(a)
  if len(sys.argv)==4 and not issues:
   try:bytes_checked=byte_check(a,Path(sys.argv[3]))
   except (OSError,KeyError,TypeError,ValueError):bytes_checked=False
   if not bytes_checked:issues.append('local-evidence-bytes')
  elif isinstance(a,dict) and 'evidence_files' in a:
   issues.append('evidence-root-required')
 except (OSError,ValueError,TypeError,KeyError,AttributeError,IndexError,UnicodeError,RecursionError):
  issues=['invalid-input']
 print(json.dumps({'status':'HOLD' if issues else 'READY_FOR_INDEPENDENT_REVIEW','issue_codes':sorted(set(issues)),'bytes_checked':bytes_checked,
 'manual_review':['actual-artifact-authenticity-and-source','owner-feedback-completeness','independent-real-play-and-calibrated-visual-verdict','target-device-rights-and-platform-eligibility','every-critical-dimension-unanimous-no-veto'],
 'owner_delivery_approved':False,'release_approved':False,'actual_game_quality_proven':False,'human_metrics_proven':False}))
 return int(bool(issues))
if __name__=='__main__':sys.exit(main())
