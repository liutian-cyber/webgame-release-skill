#!/usr/bin/env python3
"""Offline declaration consistency only; no audio, network or release approval."""
import json,re,sys
DIGEST=re.compile(r"[0-9a-f]{64}\Z")
RIGHTS=('text','code','weights','voice','training_source','voice_identity','output','attribution')
RUNTIME=('tap_decode','time_advanced','natural_end','correct_clip','explicit_stop','task_change_stop','return_stop','hidden_stop','failure_text','no_overlap','no_autoplay','no_external_network','no_microphone','mobile_ui')
FIELDS={'schema','candidate_sha256','clip_sha256','model_sha256','voice_sha256','rights','asr','runtime','audition'}
def digest(s):return isinstance(s,str) and bool(DIGEST.fullmatch(s))
def evaluate(d):
    issues=[]
    def check(x,label):
        if not x:issues.append(label)
    if not isinstance(d,dict) or set(d)!=FIELDS:return ['record-fields']
    check(type(d['schema']) is int and d['schema']==1,'schema')
    for key in ('candidate_sha256','clip_sha256','model_sha256','voice_sha256'):check(digest(d[key]),key)
    def checks(section, names, accepted):
        x=d[section]
        if not isinstance(x,dict) or set(x)!=set(names):issues.append(section+'-fields');return
        for k in names:check(x[k]==accepted,section+'-'+k)
    checks('rights',RIGHTS,'REVIEWED_CLEARED')
    checks('runtime',RUNTIME,'ACTUALLY_OBSERVED')
    a=d['asr']
    if not isinstance(a,dict) or set(a)!={'model_sha256','raw_transcript_sha256','source_clip_sha256','offline','no_prompt_or_correction','critical_words_match','reference_words','word_errors','reviewed_noncritical_errors'}:issues.append('asr-fields')
    else:
        check(digest(a['model_sha256']) and a['model_sha256']!=d['model_sha256'],'asr-independent-model')
        check(digest(a['raw_transcript_sha256']),'asr-raw-evidence')
        check(a['source_clip_sha256']==d['clip_sha256'],'asr-source-clip')
        for k in ('offline','no_prompt_or_correction','critical_words_match'):check(a[k] is True,'asr-'+k)
        check(type(a['reference_words']) is int and a['reference_words']>0 and type(a['word_errors']) is int and a['word_errors']>=0,'asr-counts')
        check(a['word_errors']==0 or a['reviewed_noncritical_errors'] is True,'asr-error-review')
    a=d['audition']
    if not isinstance(a,dict) or set(a)!={'kind','clip_sha256','status'}:issues.append('audition-fields')
    else:check(a['kind']=='INDEPENDENT_HUMAN_LISTENING' and a['clip_sha256']==d['clip_sha256'] and a['status']=='ACCEPTED','audition-not-proven')
    return issues
if __name__=='__main__':
    try:
        with open(sys.argv[1],encoding='utf-8') as f:d=json.load(f)
        issues=evaluate(d)
    except (ValueError,IndexError,OSError,TypeError):issues=['invalid-record']
    print(json.dumps({'status':'HOLD' if issues else 'RECORD_CONSISTENT_ONLY','issues':issues,'rights_proven':False,'audible_human_listening_proven':False,'release_approved':False}))
    sys.exit(bool(issues))
