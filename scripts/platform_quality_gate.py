#!/usr/bin/env python3
"""Offline publisher preflight; require externally verified, durable private prior history.
Never contacts a platform, authenticates source documents, or authorizes an external write.
"""
from __future__ import annotations
import argparse, datetime as dt, hashlib, json, re, sys, importlib.util
from pathlib import Path
PLATFORMS=frozenset('playgama 233 taptap taptap-maker taptap-play douyin-small-station douyin-xiaozhan douyin-interest-card itch.io y8 gamemonetize gamepix crazygames gamedistribution poki bilibili-toy xiaohongshu-widget tencent-youdianling netease-xingxia google-playground unity-spark youtube-playables roblox-build meta-horizon'.split())
CANONICAL={'taptap-maker':'taptap','taptap-play':'taptap','douyin-small-station':'douyin-xiaozhan'}
HARD={'ACCOUNT_BANNED','PERMANENT_REJECTION'};SOFT={'QUALITY_WARNING','REJECTED'};KINDS=HARD|SOFT|{'UNKNOWN_EFFECT'}
WRITES={'CREATE','SUBMIT','RESUBMIT','UPLOAD','UPDATE','PUBLISH'};OPS=WRITES|{'READBACK','REMEDIATE','APPEAL'}
RECEIPT_STATES={'CREATE':{'DRAFT','CREATED'},'UPLOAD':{'UPLOADED','DRAFT'},'SUBMIT':{'SUBMITTED','IN_REVIEW','APPROVED','PUBLISHED'},'RESUBMIT':{'SUBMITTED','IN_REVIEW','APPROVED','PUBLISHED'},'UPDATE':{'UPDATED','IN_REVIEW','APPROVED','PUBLISHED'},'PUBLISH':{'PUBLISHED'}}
KEYS={'visual_same_size':'INDEPENDENT_ACTUAL_RENDER','gameplay_real':'ACTUAL_COMPLETE_INPUT','rights_manual':'MANUAL_RIGHTS_REVIEW','performance_real':'ACTUAL_RENDER_PERFORMANCE'}
ALIAS=re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}\Z');SHA=re.compile(r'[a-f0-9]{64}\Z')
class Invalid(ValueError):pass
def need(ok,msg):
    if not ok:raise Invalid(msg)
def fields(v,expected,label):need(type(v) is dict and set(v)==set(expected.split()),f'{label}: exact fields required')
def alias(v):return isinstance(v,str) and bool(ALIAS.fullmatch(v)) and v.upper() not in {'UNKNOWN','NONE','NULL','PLACEHOLDER'}
def digest(v):return isinstance(v,str) and bool(SHA.fullmatch(v))
def canonical_sha(v):return hashlib.sha256(json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def timestamp(v):
    need(isinstance(v,str),'timestamp required')
    try:t=dt.datetime.fromisoformat(v.replace('Z','+00:00'))
    except ValueError:raise Invalid('invalid ISO-8601 timestamp')
    need(t.tzinfo is not None,'timezone required');return t
def platform(v):
    need(isinstance(v,str) and v in PLATFORMS,'unrecognized canonical platform; HOLD for official identity review');return CANONICAL.get(v,v)
def bounded(v,limit=500):need(type(v) is list and len(v)<=limit,'invalid or oversized list')
def unique_aliases(v):
    bounded(v);need(bool(v) and all(alias(x) for x in v) and len({x.casefold() for x in v})==len(v),'stable unique aliases required')
def binding(l,**kw):return {'studio':l['studio'],'platform':platform(l['platform']),**kw}
def read_evidence(v,kind,bound,as_of,not_before=None,refs=None):
    fields(v,'kind ref verified_at verified binding','evidence')
    need(v['kind']==kind and alias(v['ref']) and v['verified'] is True and v['binding']==bound,'evidence must bind exact type, private source/section, identity, scope and build')
    t=timestamp(v['verified_at']);need(t<=as_of and (not_before is None or t>=not_before),'evidence is future-dated or predates relevant event')
    if refs is not None:
        k=v['ref'].casefold();need(k not in refs,'same source/section reference reused as separate evidence');refs.add(k)
    return t
def state_digest(l):return canonical_sha({k:v for k,v in l.items() if k!='current_readback'})
def request_binding(r,canonical_family=None):return {'studio':r['studio'],'platform':platform(r['platform']),'account':r['account'],'family':canonical_family or r['family'],'build_sha256':r['build_sha256'],'operation':r['operation']}
def validate_history(l,as_of):
    fields(l,'schema studio platform current_readback history_complete previous_digest accounts families people notices recoveries receipts','private platform ledger')
    need(type(l['schema']) is int and l['schema']==2 and alias(l['studio']),'schema 2 and stable studio alias required')
    p=platform(l['platform']);need(l['history_complete'] is True and (l['previous_digest'] is None or digest(l['previous_digest'])),'complete retained history and durable prior digest required')
    unique_aliases(l['accounts']);bounded(l['families']);bounded(l['people']);bounded(l['notices']);bounded(l['recoveries']);bounded(l['receipts']);family_by_alias={};builds={};family_records={};people={};refs=set()
    for f in l['families']:
        fields(f,'family aliases builds','family lineage');need(alias(f['family']),'family required');unique_aliases(f['aliases']);bounded(f['builds']);need(f['builds'] and all(digest(x) for x in f['builds']) and len(set(f['builds']))==len(f['builds']),'known frozen SHA list required')
        need(f['family'] in f['aliases'],'canonical family must be included among aliases')
        for a in f['aliases']:
            need(a.casefold() not in family_by_alias,'family alias collision');family_by_alias[a.casefold()]=f['family']
        for b in f['builds']:
            need(b not in builds,'same build cannot change family by rename');builds[b]=f['family']
        family_records[f['family']]=f
    for person in l['people']:
        fields(person,'person aliases','reviewer identity');need(alias(person['person']),'reviewer identity required');unique_aliases(person['aliases']);need(person['person'] in person['aliases'],'canonical reviewer alias required')
        for a in person['aliases']:
            need(a.casefold() not in people,'reviewer alias collision');people[a.casefold()]=person['person'].casefold()
    read=read_evidence(l['current_readback'],'OFFICIAL_ACCOUNT_READBACK',binding(l,history_digest=state_digest(l)),as_of,refs=refs)
    notices={};recoveries={}
    for n in l['notices']:
        fields(n,'id kind received_at account family build_sha256 evidence','notice')
        need(alias(n['id']) and n['id'] not in notices and n['kind'] in KINDS,'notice identity/status missing or duplicate')
        need(n['account'] in l['accounts'] and builds.get(n['build_sha256'])==n['family'],'notice must bind retained account and known build lineage')
        t=timestamp(n['received_at']);need(t<=read,'notice must be included in current readback')
        nb=binding(l,account=n['account'],notice_id=n['id'],family=n['family'],build_sha256=n['build_sha256'],notice_kind=n['kind'])
        read_evidence(n['evidence'],'OFFICIAL_NOTICE' if n['kind']!='UNKNOWN_EFFECT' else 'ATTEMPT_EVIDENCE',nb,as_of,t,refs)
        notices[n['id']]=n
    for receipt in l['receipts']:
        fields(receipt,'task_id account family build_sha256 operation state evidence','recorded official receipt')
        need(alias(receipt['task_id']) and receipt['account'] in l['accounts'] and builds.get(receipt['build_sha256'])==receipt['family'] and receipt['operation'] in WRITES and receipt['state'] in RECEIPT_STATES[receipt['operation']],'receipt identity or actual state mismatch')
        rb=binding(l,account=receipt['account'],family=receipt['family'],build_sha256=receipt['build_sha256'],operation=receipt['operation'],task_id=receipt['task_id'],state=receipt['state'])
        t=read_evidence(receipt['evidence'],'OFFICIAL_RELEASE_READBACK',rb,as_of,refs=refs);need(t<=read,'receipt newer than latest account readback')
    # Terminal notice always dominates any later purported recovery or alias.
    if any(n['kind'] in HARD for n in notices.values()):return p,read,notices,recoveries,family_by_alias,builds,family_records,refs
    for r in l['recoveries']:
        need(type(r) is dict and alias(r.get('notice_id')) and r['notice_id'] in notices and r['notice_id'] not in recoveries,'recovery must refer to exactly one retained notice')
        n=notices[r['notice_id']];when=timestamp(n['received_at'])
        if n['kind'] in SOFT:
            fields(r,'notice_id kind fixed_family fixed_sha256 maker independent_reviewer root_cause checks permission scope','quality remediation')
            need(r['kind']=='QUALITY_REMEDIATION' and r['fixed_family']==n['family'] and builds.get(r['fixed_sha256'])==n['family'] and r['fixed_sha256']!=n['build_sha256'],'correct the same known family and genuinely changed frozen build')
            need(alias(r['maker']) and alias(r['independent_reviewer']) and people.get(r['maker'].casefold()) and people.get(r['independent_reviewer'].casefold()) and people[r['maker'].casefold()]!=people[r['independent_reviewer'].casefold()],'different known maker/reviewer identities and registered aliases required')
            rb=binding(l,account=n['account'],notice_id=n['id'],family=n['family'],build_sha256=r['fixed_sha256'])
            fix=read_evidence(r['root_cause'],'ROOT_CAUSE_FIXED',rb,as_of,when,refs);latest=fix
            fields(r['checks'],' '.join(KEYS),'all quality checks')
            for key,kind in KEYS.items():
                c=r['checks'][key];fields(c,'status build_sha256 evidence','quality check');need(c['status']=='PASS' and c['build_sha256']==r['fixed_sha256'],'actual evidence must pass on same corrected build')
                latest=max(latest,read_evidence(c['evidence'],kind,{**rb,'check':key,'reviewer':people[r['independent_reviewer'].casefold()]},as_of,fix,refs))
            need(r['scope'] in {'BUILD_ONLY','PLATFORM'},'official permission scope required')
            permitted=read_evidence(r['permission'],'OFFICIAL_RESUBMISSION_PERMISSION',{**rb,'scope':r['scope']},as_of,latest,refs);need(permitted<=read,'permission must be in most recent official readback')
        else:
            fields(r,'notice_id kind resolution readback','unknown-effect reconciliation');need(r['kind']=='EFFECT_RECONCILIATION' and r['resolution'] in {'VERIFIED_NO_EFFECT','EXISTING_EFFECT'},'definitive official effect readback required')
            rb=binding(l,account=n['account'],notice_id=n['id'],family=n['family'],build_sha256=n['build_sha256'],resolution=r['resolution'])
            t=read_evidence(r['readback'],'OFFICIAL_EFFECT_READBACK',rb,as_of,when,refs);need(t<=read,'effect readback must be in latest account readback')
        recoveries[r['notice_id']]=r
    return p,read,notices,recoveries,family_by_alias,builds,family_records,refs

def compare_prior(l,old,old_sha,as_of,cur):
    need(type(old) is dict and digest(old_sha) and canonical_sha(old)==old_sha and l['previous_digest']==old_sha,'durable prior ledger and independently read-back exact SHA mandatory; do not create a blank history')
    prior=validate_history(old,as_of);need(l['studio']==old['studio'] and cur[0]==prior[0] and cur[1]>prior[1],'prior platform/studio or official readback chronology mismatch')
    need(set(old['accounts'])<=set(l['accounts']),'previous account aliases removed')
    for k,v in prior[2].items():need(k in cur[2] and cur[2][k]==v,'previous official notice lost or changed')
    # Keep recovery records as history even when a later hard notice dominates them.
    old_recs={canonical_sha(x) for x in old['recoveries']};need(old_recs<={canonical_sha(x) for x in l['recoveries']},'prior recovery history removed or changed')
    need({canonical_sha(x) for x in old['receipts']}<={canonical_sha(x) for x in l['receipts']},'prior official receipts removed/changed')
    old_people={x['person']:x for x in old['people']};new_people={x['person']:x for x in l['people']}
    for person,record in old_people.items():need(person in new_people and set(record['aliases'])<=set(new_people[person]['aliases']),'reviewer identity aliases removed/changed')
    for fam,f in prior[6].items():
        g=cur[6].get(fam);need(g and set(f['aliases'])<=set(g['aliases']) and set(f['builds'])<=set(g['builds']),'known family lineage/alias/build removed or changed')
    return prior

def terminal_writes_for(request,context):
    """An account ban is studio/platform-wide; a permanent project rejection
    follows the known family, all aliases and all frozen hashes across accounts.
    Match either identity side so a renamed title cannot conceal a known hash.
    Different bytes alone never establish independent product identity.
    """
    notices,aliases,builds=context[2],context[4],context[5]
    family=aliases.get(request['family'].casefold())
    sha_family=builds.get(request['build_sha256'])
    return [n['id'] for n in notices.values() if n['kind']=='ACCOUNT_BANNED' or
            (n['kind']=='PERMANENT_REJECTION' and
             (n['family'] in {family,sha_family} or n['build_sha256']==request['build_sha256']))]

def result(state,reason,notices=None):return {'state':state,'reason':reason,'notices':notices or [],'automatic_submission_authorized':False}
def evaluate(ledger,request,as_of,previous=None,previous_sha256=None,*,_completion_receipt=None):
    """Complete private current/prior snapshots required; no approval override."""
    try:
        fields(request,'studio platform account family build_sha256 operation owner_approval official_appeal_route','request')
        need(all(alias(request[k]) for k in ('studio','account','family')) and digest(request['build_sha256']) and request['operation'] in OPS,'invalid request identity/build/action')
        as_of=timestamp(as_of) if isinstance(as_of,str) else as_of;need(isinstance(as_of,dt.datetime) and as_of.tzinfo is not None,'as_of must include timezone')
        cur=validate_history(ledger,as_of);p,read,notices,recoveries,aliases,builds,_,refs=cur
        need(request['studio']==ledger['studio'] and platform(request['platform'])==p,'wrong stable studio/platform history')
        op=request['operation'];hard=[n['id'] for n in notices.values() if n['kind'] in HARD]
        applicable_hard=terminal_writes_for(request,cur)
        if applicable_hard and op in WRITES:return result('STOP','Terminal account/platform or known rejected family restriction: no publishing writes, renamed versions or account workaround',applicable_hard)
        # A known terminal event in the independently anchored prior snapshot survives attempted deletion.
        if op in WRITES and isinstance(previous,dict) and digest(previous_sha256) and canonical_sha(previous)==previous_sha256 and ledger['previous_digest']==previous_sha256:
            old=validate_history(previous,as_of)
            if previous['studio']==ledger['studio'] and old[0]==p:
                prior_hard=terminal_writes_for(request,old)
                if prior_hard:return result('STOP','Terminal restriction retained in durable prior history; deleting it cannot clear STOP',prior_hard)
        prior=compare_prior(ledger,previous,previous_sha256,as_of,cur)
        if op in {'READBACK','REMEDIATE'}:return result('LOCAL_ONLY','Only authorized readback/local remediation; no publishing writes',hard)
        need(request['account'] in ledger['accounts'],'unverified account; cannot bypass platform restriction')
        fam=aliases.get(request['family'].casefold());need(fam and builds.get(request['build_sha256'])==fam,'request alias/SHA must be in stable known family lineage')
        need(as_of-read<=dt.timedelta(hours=24),'official account readback older than 24 hours')
        # Do not misstate a project rejection as a studio/platform account ban.
        # A different claimed family/hash might still be a reskin or shared-code
        # near-duplicate. This offline gate cannot authenticate source similarity,
        # rights, independent reviewer or platform eligibility. Keep every such
        # write on manual review hold; do not invent a local clearance bypass.
        if op in WRITES and hard:
            return result('HOLD','Separate claimed new-product family requires independently verified substantive identity/code/assets/gameplay distinction, actual UI/UX/gameplay/performance/rights review, and current platform eligibility/permission. No automatic submission or renamed/reskinned workaround.',hard)
        rb=request_binding(request,fam);latest=max([timestamp(n['received_at']) for n in notices.values()]+[x for x in [read-dt.timedelta(hours=24)]])
        if op=='APPEAL':
            route=read_evidence(request['official_appeal_route'],'OFFICIAL_APPEAL_ROUTE',{**rb,'notice_ids':sorted(notices)},as_of,latest,refs)
            a=read_evidence(request['owner_approval'],'OWNER_ACTION_APPROVAL',rb,as_of,max(latest,route),refs)
            need(as_of-route<=dt.timedelta(hours=24) and as_of-a<=dt.timedelta(hours=24),'appeal route/owner approval stale')
            return result('APPEAL_ONLY_REVIEW','Verify genuine owner approval/current official route; appeal does not release restrictions',hard)
        history=[x for x in ledger['receipts'] if x!=_completion_receipt and x['family']==fam]
        if any(x['account']!=request['account'] for x in history):return result('HOLD','Existing family receipt belongs to another account; no inherited approval, update or migration without separate official human review')
        same=[x for x in history if x['build_sha256']==request['build_sha256']]
        if any(x['state'] in {'PUBLISHED','UPDATED'} for x in same):return result('HOLD','Exact build already published/updated; changed operation cannot re-upload it')
        if any(x['operation']==op for x in same):return result('HOLD','Existing matching official receipt: do not repeat this exact action')
        if same:
            latest_receipt=max(same,key=lambda x:timestamp(x['evidence']['verified_at']))
            state=latest_receipt['state'];allowed={'CREATED':{'UPLOAD','SUBMIT'},'DRAFT':{'UPLOAD','SUBMIT','PUBLISH'},'UPLOADED':{'SUBMIT','PUBLISH'},'APPROVED':{'PUBLISH'},'SUBMITTED':set(),'IN_REVIEW':set()}.get(state,set())
            if op not in allowed:return result('HOLD','Current official receipt state does not allow requested transition: '+state)
        elif op=='PUBLISH':return result('HOLD','No known same-build upload or approved submission to publish')
        elif op=='UPDATE' and not any(x['state'] in {'PUBLISHED','UPDATED'} for x in history):return result('HOLD','No prior official published version for update')
        for i,n in notices.items():
            if n['kind'] in SOFT and request['build_sha256']==n['build_sha256']:return result('HOLD','Original rejected SHA cannot be resubmitted under any title or family', [i])
        blocked=[];existing=[];wrong=[]
        for i,n in notices.items():
            r=recoveries.get(i)
            if not r:blocked.append(i);continue
            if n['kind']=='UNKNOWN_EFFECT':
                if r['resolution']=='EXISTING_EFFECT':existing.append(i)
                latest=max(latest,timestamp(r['readback']['verified_at']));continue
            latest=max(latest,timestamp(r['permission']['verified_at']))
            if request['account']!=n['account'] or (r['scope']=='BUILD_ONLY' and (r['fixed_family']!=fam or r['fixed_sha256']!=request['build_sha256'])) or (r['fixed_family']==fam and r['fixed_sha256']!=request['build_sha256']):wrong.append(i)
        if existing:return result('HOLD','Existing official effect: reconcile existing record, no duplicate/new alias',existing)
        if blocked:return result('HOLD','Unresolved warning/rejection/unknown effect: platform writes frozen',blocked)
        if wrong:return result('HOLD','Permission/evidence not valid for this account, family or exact build',wrong)
        a=read_evidence(request['owner_approval'],'OWNER_ACTION_APPROVAL',rb,as_of,latest,refs);need(as_of-a<=dt.timedelta(hours=24),'owner approval stale')
        need(request['official_appeal_route'] is None,'appeal route does not authorize release')
        return result('READY_FOR_HUMAN_REVIEW','Recorded gate clean; verify official source/receipt/identity, owner authorization and all remaining P0s before external write.')
    except (Invalid,TypeError,KeyError,ValueError,OverflowError) as e:return result('HOLD','Invalid/incomplete evidence: '+str(e))

def lease_module():
    file=Path(__file__).resolve().parent.parent/'skills/game-ai-orchestration/scripts/lease_gate.py';spec=importlib.util.spec_from_file_location('release_lease',file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def verify_release_inputs(l,r,asof,previous,previous_sha,completion=None):
    gate=evaluate(l,r,asof,previous,previous_sha,_completion_receipt=completion);need(gate['state']=='READY_FOR_HUMAN_REVIEW',gate['state']+': '+gate['reason']);need(r['operation'] in WRITES,'release write operation required')
    return timestamp(asof) if isinstance(asof,str) else asof

def release_stamp(l,r,when,stage):return {'ledger_sha256':canonical_sha(l),'request_sha256':canonical_sha(r),'account_readback_at':l['current_readback']['verified_at'],'checked_at':when.isoformat(),'stage':stage}
def release_task(m,rows,key,r):
    t=m.task(rows,key);need(t.get('task_kind')=='PUBLISHER_WRITE','explicit PUBLISHER_WRITE task_kind required');need(t.get('release_identity')=={k:r[k] for k in ('studio','platform','account','family','build_sha256','operation')},'task release identity missing/wrong');return t

def claim_release(ledger,request,as_of,task_ledger,task_id,worker,minutes=15,*,previous=None,previous_sha256=None):
    when=verify_release_inputs(ledger,request,as_of,previous,previous_sha256);m=lease_module();release_task(m,task_ledger,task_id,request);rows,tok=m._claim(task_ledger,task_id,worker,when,minutes);m.task(rows,task_id)['release_preflight']=release_stamp(ledger,request,when,'CLAIMED');return rows,tok

def fresh_step(ledger,request,as_of,rows,key,token,previous,previous_sha,completion=None):
    when=verify_release_inputs(ledger,request,as_of,previous,previous_sha,completion);m=lease_module();t=release_task(m,rows,key,request);m.owned(t,token,when);stamp=t.get('release_preflight')
    need(type(stamp) is dict and previous_sha==stamp.get('ledger_sha256') and canonical_sha(request)==stamp.get('request_sha256'),'latest prior lease snapshot/request digest mandatory; no stale or altered request')
    need(timestamp(ledger['current_readback']['verified_at'])>timestamp(stamp['account_readback_at']),'fresh official account readback required at every release step')
    need(when-timestamp(ledger['current_readback']['verified_at'])<=dt.timedelta(minutes=5),'immediate official account readback must be no more than five minutes old')
    return m,t,when

def heartbeat_release(ledger,request,as_of,rows,key,token,minutes=15,*,previous=None,previous_sha256=None):
    m,t,when=fresh_step(ledger,request,as_of,rows,key,token,previous,previous_sha256);need(t['release_preflight']['stage']!='WRITE_CHECKED','external effect awaits official readback; do not extend to repeat');new=m._heartbeat(rows,key,token,when,minutes);m.task(new,key)['release_preflight']=release_stamp(ledger,request,when,'HEARTBEAT');return new

def prewrite_release(ledger,request,as_of,rows,key,token,*,previous=None,previous_sha256=None,write_check=None):
    m,t,when=fresh_step(ledger,request,as_of,rows,key,token,previous,previous_sha256);need(t['release_preflight']['stage']!='WRITE_CHECKED','external write already checked; reconcile actual effect before another');import copy
    fam=next(f['family'] for f in ledger['families'] if request['build_sha256'] in f['builds']);bound={**request_binding(request,fam),'ledger_sha256':canonical_sha(ledger),'owner_approval_sha256':canonical_sha(request['owner_approval'])}
    checked=read_evidence(write_check,'OFFICIAL_PREWRITE_READBACK',bound,when,timestamp(ledger['current_readback']['verified_at']));need(when-checked<=dt.timedelta(minutes=5),'immediate official action/approval readback expired')
    new=copy.deepcopy(rows);stamp=release_stamp(ledger,request,when,'WRITE_CHECKED');stamp.update(write_check_sha256=canonical_sha(write_check),valid_until=(timestamp(ledger['current_readback']['verified_at'])+dt.timedelta(minutes=5)).isoformat());m.task(new,key)['release_preflight']=stamp;return new

def finish_release(ledger,request,as_of,rows,key,token,acceptance,receipt,*,previous=None,previous_sha256=None):
    fields(receipt,'task_id account family build_sha256 operation state evidence','official completion receipt')
    need(ledger.get('receipts',[]).count(receipt)==1,'official exact receipt must be included once in current retained ledger')
    m,t,when=fresh_step(ledger,request,as_of,rows,key,token,previous,previous_sha256,receipt);need(t['release_preflight']['stage']=='WRITE_CHECKED','explicit immediate prewrite check required')
    need(receipt['task_id']==key and receipt['account']==request['account'] and receipt['build_sha256']==request['build_sha256'] and receipt['operation']==request['operation'],'receipt task/account/build/action mismatch')
    need(receipt['state'] in RECEIPT_STATES[request['operation']],'official response does not prove requested operation')
    fam=next(f['family'] for f in ledger['families'] if request['build_sha256'] in f['builds']);bound={**request_binding(request,fam),'task_id':key,'state':receipt['state']}
    need(receipt['family']==fam,'receipt family mismatch');read_evidence(receipt['evidence'],'OFFICIAL_RELEASE_READBACK',bound,when,timestamp(t['release_preflight']['checked_at']));need(timestamp(receipt['evidence']['verified_at'])<=timestamp(ledger['current_readback']['verified_at']),'receipt not included in latest official readback')
    new=m._finish(rows,key,token,when,acceptance,[{'kind':'authoritative_readback','reference':receipt['evidence']['ref']}]);m.task(new,key)['release_preflight']=release_stamp(ledger,request,when,'COMPLETED');m.task(new,key)['release_receipt']=receipt;return new

def reconcile_release_ready(ledger,request,as_of,rows,key,stopped_evidence,*,previous=None,previous_sha256=None):
    """Release an uncertain lane only after official no-effect proof and a fresh authorized request."""
    when=verify_release_inputs(ledger,request,as_of,previous,previous_sha256);m=lease_module();t=release_task(m,rows,key,request)
    need(t.get('status')=='blocked' and t.get('uncertain_effect') is True and t.get('release_preflight') and alias(stopped_evidence),'uncertain release lane and worker-stopped proof required')
    need(previous.get('previous_digest')==t['release_preflight']['ledger_sha256'],'unknown-effect anchored snapshot must directly follow the former release lease; manual review if chain differs')
    fam=next(f['family'] for f in ledger['families'] if request['build_sha256'] in f['builds'])
    matching={n['id'] for n in ledger['notices'] if n['kind']=='UNKNOWN_EFFECT' and n['account']==request['account'] and n['family']==fam and n['build_sha256']==request['build_sha256']}
    need(any(x['notice_id'] in matching and x.get('resolution')=='VERIFIED_NO_EFFECT' for x in ledger['recoveries']),'official exact no-effect reconciliation record required')
    new=m._reconcile_ready(rows,key,when,stopped_evidence,'verified_no_effect');m.task(new,key).pop('release_preflight',None);return new

def read_json(path):
    def pairs(v):
        out={}
        for k,x in v:need(k not in out,'duplicate JSON key');out[k]=x
        return out
    path=Path(path);need(path.is_file() and not path.is_symlink() and path.stat().st_size<=2*1024*1024,'private regular JSON <=2MiB required');return json.loads(path.read_text(encoding='utf-8'),object_pairs_hook=pairs)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('ledger');p.add_argument('request');p.add_argument('--as-of',required=True);p.add_argument('--previous',required=True);p.add_argument('--previous-sha256',required=True);a=p.parse_args()
    try:r=evaluate(read_json(a.ledger),read_json(a.request),a.as_of,read_json(a.previous),a.previous_sha256)
    except (OSError,UnicodeError,ValueError,Invalid) as e:r=result('HOLD','Unusable input: '+str(e))
    print(json.dumps(r,ensure_ascii=False,indent=2));return 0 if r['state']=='READY_FOR_HUMAN_REVIEW' else 1
if __name__=='__main__':sys.exit(main())
