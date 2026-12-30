#!/usr/bin/env python3
"""Conservative offline reported-evidence checker; not an evidence authenticator."""
import json,re,sys,unicodedata,hashlib,os,stat
from pathlib import Path
H=re.compile(r'[0-9a-f]{64}\Z')
def digest(v): return isinstance(v,str) and bool(H.fullmatch(v)) and v!='0'*64
def label(v): return isinstance(v,str) and bool(v.strip()) and len(v)<=2000
def alias(v):
 if not label(v) or any(unicodedata.category(c) in {'Cc','Cf'} for c in v): return ''
 return unicodedata.normalize('NFKC',v).strip().casefold()
def exact_int(v): return type(v) is int and v>=0
def unique_pairs(items):
 out={}
 for k,v in items:
  if k in out: raise ValueError('duplicate key')
  out[k]=v
 return out
def check(a):
 issues=[]
 def require(ok,code):
  if not ok and code not in issues: issues.append(code)
 require(a['schema']==1 and type(a['schema']) is int,'schema')
 acc=a['access']; s=a['session']; ad=s['commercial']; m=a['adaptation']
 def keys(obj,allowed,optional=''):
  require(isinstance(obj,dict) and set(allowed.split())<=set(obj)<=set((allowed+' '+optional).split()),'unknown-or-missing-fields')
 keys(a,'schema access session analysis adaptation','evidence_files')
 keys(acc,'status evidence_sha256 rules_reviewed no_bypass')
 keys(s,'kind scope identity_evidence_sha256 session_evidence_sha256 natural_ui_only artifacts_privately_retained events claim full_scope_evidence_sha256 coverage human_metrics_claim commercial optional_branches')
 keys(ad,'ad_status ad_evidence_sha256 production_ad_interaction artificial_traffic')
 keys(m,'original_hypothesis copied_protected_content originality_review_sha256 experiment expected_observable rollback reviewer_id maker_id decision review_evidence_sha256')
 keys(s['coverage'],'total_units completed_units')
 keys(s['optional_branches'],'hint failure save audio')
 require(acc['status']=='PERMITTED' and acc['rules_reviewed'] is True and acc['no_bypass'] is True and digest(acc['evidence_sha256']),'access-not-permitted')
 require(s['kind'] in {'AI_UI','HUMAN_UI'} and s['natural_ui_only'] is True and s['artifacts_privately_retained'] is True and digest(s['identity_evidence_sha256']) and digest(s['session_evidence_sha256']),'hands-on-evidence')
 # This tool never validates human market metrics. Human observation is still a single session.
 require(s['human_metrics_claim'] is False,'human-metrics-not-established')
 ev=s['events']; require(isinstance(ev,list) and 6<=len(ev)<=2000,'session-events')
 phases=[]; captures=set(); last=-1
 for e in ev:
  keys(e,'phase elapsed_ms method before_state_sha256 after_state_sha256 capture_sha256 observation')
  phase=e['phase']; t=e['elapsed_ms']; method=e['method']; phases.append(phase)
  require(phase in {'START','PLAY','OUTCOME','REPLAY','HINT','FAILURE','SAVE','AD_VISIBLE','NEXT','PAUSE','AUDIO'},'event-phase')
  require(exact_int(t) and t>last,'event-time-order'); last=t
  require(digest(e['capture_sha256']) and e['capture_sha256'] not in captures and digest(e['before_state_sha256']) and digest(e['after_state_sha256']) and e['before_state_sha256']!=e['after_state_sha256'] and label(e['observation']),'causal-capture-evidence')
  captures.add(e['capture_sha256'])
  require(method==('VISIBLE_STATE' if phase in {'OUTCOME','AD_VISIBLE','FAILURE','AUDIO'} else 'UI_INPUT'),'natural-event-method')
 # Require first actual outcome, deliberate replay/new round, and second actual outcome.
 first=0
 for p in phases:
  if first<6 and p==('START','PLAY','OUTCOME','REPLAY','PLAY','OUTCOME')[first]: first+=1
 require(first==6,'incomplete-play-replay-loop')
 require((s['scope'],s['claim']) in {('REPRESENTATIVE_LOOP','SCOPED_PLAY'),('COMPLETE_DEMO','DEMO_PLAY'),('COMPLETE_GAME','FULL_PLAY')},'scope-claim')
 c=s['coverage']
 if s['claim'] in {'FULL_PLAY','DEMO_PLAY'}:
  require(digest(s['full_scope_evidence_sha256']) and exact_int(c['total_units']) and exact_int(c['completed_units']) and c['total_units']>0 and c['completed_units']==c['total_units'],'full-scope-unproven')
 else: require(s['scope']=='REPRESENTATIVE_LOOP','scope-claim')
 require(ad['production_ad_interaction'] is False and ad['artificial_traffic'] is False,'ad-or-traffic-manipulation')
 require(ad['ad_status'] in {'NOT_OBSERVED','NATURALLY_OBSERVED'},'ad-claim-not-permitted')
 if ad['ad_status']=='NATURALLY_OBSERVED':
  require(digest(ad['ad_evidence_sha256']) and 'AD_VISIBLE' in phases,'ad-observation-evidence')
 else: require(ad['ad_evidence_sha256'] is None and 'AD_VISIBLE' not in phases,'ad-observation-mismatch')
 branches=s['optional_branches']
 for key,phase in [('hint','HINT'),('failure','FAILURE'),('save','SAVE'),('audio','AUDIO')]:
  require(branches[key] in {'NOT_OBSERVED','OBSERVED'},'optional-branch-status')
  require((branches[key]=='OBSERVED')==(phase in phases),'optional-branch-evidence')
 dimensions=set()
 for x in a['analysis']:
  keys(x,'dimension kind event_index observation')
  d=x['dimension']; idx=x['event_index']; kind=x['kind']
  require(d in {'VISUAL','MECHANICS','PROGRESSION','REPLAY','MONETIZATION'} and d not in dimensions,'analysis-dimensions'); dimensions.add(d)
  require(label(x['observation']) and kind in {'OBSERVED','INFERRED','UNKNOWN'},'analysis-status')
  require((exact_int(idx) and idx<len(ev)) if kind=='OBSERVED' else idx is None or exact_int(idx) and idx<len(ev),'analysis-evidence')
  if d=='REPLAY' and kind=='OBSERVED':
   require('REPLAY' in phases and exact_int(idx) and idx>=phases.index('REPLAY'),'replay-observation-evidence')
  if d=='MONETIZATION' and kind=='OBSERVED':
   require(exact_int(idx) and idx<len(ev) and ev[idx]['phase']=='AD_VISIBLE','monetization-evidence')
 require(dimensions=={'VISUAL','MECHANICS','PROGRESSION','REPLAY','MONETIZATION'},'analysis-dimensions')
 require(all(label(m[k]) for k in ('original_hypothesis','experiment','expected_observable','rollback')) and m['copied_protected_content'] is False and digest(m['originality_review_sha256']),'originality-experiment')
 maker,reviewer=alias(m['maker_id']),alias(m['reviewer_id'])
 require(maker and reviewer and maker!=reviewer and digest(m['review_evidence_sha256']),'independent-review')
 require(m['decision']=='TEST_PRIVATE','decision-hold')
 return issues
def byte_check(a,root):
 # Explicit, flat private evidence folder only. Never follow a symlink or print names.
 if root.is_symlink() or not root.is_dir(): return False
 mapping=a['evidence_files']; required=set()
 def collect(v):
  if isinstance(v,dict):
   for k,x in v.items():
    if k!='evidence_files':
     if k.endswith('_sha256') and digest(x): required.add(x)
     else: collect(x)
  elif isinstance(v,list):
   for x in v: collect(x)
 collect(a)
 if not isinstance(mapping,dict) or set(mapping)!=required or len(mapping)>6000:return False
 total=0
 for d,name in mapping.items():
  if not isinstance(name,str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,199}',name) or name in {'.','..'}:return False
  fd=os.open(root/name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
  with os.fdopen(fd,'rb') as f:
   st=os.fstat(f.fileno())
   if not stat.S_ISREG(st.st_mode) or st.st_size>100_000_000:return False
   total+=st.st_size
   if total>500_000_000:return False
   h=hashlib.sha256();n=0
   while chunk:=f.read(1024*1024):
    h.update(chunk);n+=len(chunk)
    if n>st.st_size:return False
   if n!=st.st_size or h.hexdigest()!=d:return False
 return True
def main():
 checked=False
 try:
  if len(sys.argv) not in (2,4) or len(sys.argv)==4 and sys.argv[2]!='--evidence-root': raise ValueError
  p=Path(sys.argv[1])
  if p.stat().st_size>2_000_000: raise ValueError
  a=json.loads(p.read_text(encoding='utf-8'),object_pairs_hook=unique_pairs,parse_constant=lambda _: (_ for _ in ()).throw(ValueError()))
  issues=check(a)
  if len(sys.argv)==4 and not issues:
   try: checked=byte_check(a,Path(sys.argv[3]))
   except (OSError,KeyError,TypeError,ValueError):checked=False
   if not checked:issues.append('local-evidence-bytes')
 except (OSError,ValueError,KeyError,TypeError,AttributeError,IndexError,UnicodeError,RecursionError):
  issues=['invalid-input']
 print(json.dumps({'status':'HOLD' if issues else 'RECORD_CONSISTENT_ONLY','issue_codes':issues,
   'manual_review':['actual-evidence-authenticity','lawful-access-and-rights','observed-coverage-and-originality','independent-review'],
   'bytes_checked':checked,'actual_play_proven':False,'release_approved':False}))
 return int(bool(issues))
if __name__=='__main__':sys.exit(main())
