#!/usr/bin/env python3
from copy import deepcopy
from check_local_voice_evidence import evaluate,RIGHTS,RUNTIME
# Entirely fictional; these hex strings are not real file hashes or rights evidence.
d={'schema':1,'candidate_sha256':'1'*64,'clip_sha256':'2'*64,'model_sha256':'3'*64,'voice_sha256':'4'*64,'rights':dict.fromkeys(RIGHTS,'REVIEWED_CLEARED'),'runtime':dict.fromkeys(RUNTIME,'ACTUALLY_OBSERVED'),'asr':{'model_sha256':'5'*64,'raw_transcript_sha256':'6'*64,'source_clip_sha256':'2'*64,'offline':True,'no_prompt_or_correction':True,'critical_words_match':True,'reference_words':9,'word_errors':0,'reviewed_noncritical_errors':False},'audition':{'kind':'INDEPENDENT_HUMAN_LISTENING','clip_sha256':'2'*64,'status':'ACCEPTED'}}
assert not evaluate(d);n=1
for section,key,value in [('rights','training_source','UNKNOWN'),('rights','voice','UNKNOWN'),('rights','output','HOLD'),('runtime','hidden_stop','NOT_OBSERVED'),('runtime','failure_text','CODE_ONLY'),('runtime','no_microphone','UNKNOWN'),('runtime','no_external_network','UNKNOWN'),('runtime','natural_end','NOT_OBSERVED'),('asr','critical_words_match',False),('asr','word_errors',2),('asr','reference_words',True),('asr','model_sha256','3'*64),('asr','source_clip_sha256','e'*64),('asr','no_prompt_or_correction',False),('audition','kind','AI_ASR'),('audition','status','NOT_AUDITIONED'),('audition','clip_sha256','a'*64)]:
    x=deepcopy(d);x[section][key]=value;assert evaluate(x),(section,key);n+=1
x=deepcopy(d);x['release_approved']=True;assert evaluate(x);n+=1
x=deepcopy(d);del x['rights']['attribution'];assert evaluate(x);n+=1
print(f'{n} fictional local voice declaration assertions passed; no authentic speech or release claims.')
