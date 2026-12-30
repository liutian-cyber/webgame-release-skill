#!/usr/bin/env python3
"""Fictional workshop declarations only; not game, learner or market evidence."""
import copy,json,pathlib,subprocess,sys,tempfile
P=pathlib.Path(__file__).with_name('check_ordered_language_gate.py')
D=lambda n:format(n,'064x')
B,E=D(1),D(2)
def event(i,action,undo=None):
    return dict(id=f'e{i}',ms=i*100,action=action,undo=undo,evidence_sha256=D(100+i),ordinary_ui=True,visible_effect=True)
def path(events,trace,win):
    return dict(events=events,trace_sha256=D(trace),final_state_sha256=D(9),settlement_granted=win)
pos=[event(1,'STAMP'),event(2,'SEAL')]
neg=[event(3,'SEAL'),event(4,'STAMP')]
rec=neg+[event(5,'UNDO','e3'),event(6,'SEAL')]
F=dict(schema=1,candidate_sha256=B,environment_sha256=E,
  order=['STAMP','SEAL'],positive=path(pos,10,True),negative=path(neg,11,False),
  recovery=path(rec,12,True),recovery_compensation_observed=True,
  blind=dict(tester_id='fictional-tester',maker_id='fictional-maker',unaided=True,
     layout_sha256=D(13),changed_layout_sha256=D(13),only_instruction_changed=True,
     before=dict(request_sha256=D(14),trace_sha256=D(15),expected_order=['STAMP','SEAL'],observed_order=['STAMP','SEAL'],basis='EXPLAINED_BEFORE_FEEDBACK',basis_evidence_sha256=D(16)),
     after=dict(request_sha256=D(17),trace_sha256=D(18),expected_order=['SEAL','STAMP'],observed_order=['SEAL','STAMP'],basis='EXPLAINED_BEFORE_FEEDBACK',basis_evidence_sha256=D(19)),
     no_answer_cue=True,claims_learning_gain=False))
def change(fn):
    r=copy.deepcopy(F);fn(r);return r
def run(name,r,code,issue=None):
    with tempfile.TemporaryDirectory() as t:
        x=pathlib.Path(t)/'fiction.json';x.write_text(json.dumps(r))
        p=subprocess.run([sys.executable,str(P),str(x)],capture_output=True,text=True)
        assert p.returncode==code,(name,p.returncode,p.stdout,p.stderr)
        result=json.loads(p.stdout)
        assert result['status']==('HOLD' if code else 'MEASUREMENTS_CONSISTENT_ONLY')
        assert result['owner_delivery_approved'] is False and result['release_approved'] is False and result['learning_gain_verified'] is False
        if issue:assert issue in result['issue_codes'],(name,result)
    print('PASS',name)
run('fictional matched final-state wrong order, undo and real redo',F,0)
run('reversed positive order',change(lambda r:r['positive'].update(events=neg)),1,'ordered-positive')
run('same final wrong order rewarded',change(lambda r:r['negative'].update(settlement_granted=True)),1,'ordered-negative')
run('negative not a matched final state',change(lambda r:r['negative'].update(final_state_sha256=D(88))),1,'matched-final-state')
run('negative is already correct order',change(lambda r:r['negative'].update(events=pos)),1,'ordered-negative')
run('recovery discards real failed prefix',change(lambda r:r['recovery'].update(events=pos)),1,'recovery-prefix')
run('recovery uses invalidated old event',change(lambda r:r['recovery']['events'].pop()),1,'ordered-recovery')
run('recovery not visibly compensated',change(lambda r:r.update(recovery_compensation_observed=False)),1,'ordered-recovery')
run('foreign undo event',change(lambda r:r['recovery']['events'][2].update(undo='missing')),1,'event-history')
run('undo without visible result',change(lambda r:r['recovery']['events'][2].update(visible_effect=False)),1,'event-history')
run('timestamp cannot be tied',change(lambda r:r['positive']['events'][1].update(ms=100)),1,'event-history')
run('duplicate event id',change(lambda r:r['positive']['events'][1].update(id='e1')),1,'event-history')
run('state injection not ordinary',change(lambda r:r['recovery']['events'][-1].update(ordinary_ui=False)),1,'event-history')
run('different final state after recovery',change(lambda r:r['recovery'].update(final_state_sha256=D(77))),1,'matched-final-state')
run('reused trace',change(lambda r:r['negative'].update(trace_sha256=D(10))),1,'trace-identity')
run('changed physical layout reveals answer',change(lambda r:r['blind'].update(changed_layout_sha256=D(78))),1,'blind-contrast')
run('same prompt reused',change(lambda r:r['blind']['after'].update(request_sha256=D(14))),1,'blind-contrast')
run('unchanged semantic expected order',change(lambda r:r['blind']['after'].update(expected_order=['STAMP','SEAL'],observed_order=['STAMP','SEAL'])),1,'blind-contrast')
run('guessed correct outcome not understanding',change(lambda r:r['blind']['after'].update(basis='GUESS')),1,'blind-semantics')
run('reason only after feedback',change(lambda r:r['blind']['before'].update(basis='EXPLAINED_AFTER_FEEDBACK')),1,'blind-semantics')
run('maker supplies answer',change(lambda r:r['blind'].update(unaided=False)),1,'blind-contrast')
run('maker disguised by whitespace',change(lambda r:r['blind'].update(tester_id=' Fictional-Maker ')),1,'blind-contrast')
run('visible cue substitutes for language',change(lambda r:r['blind'].update(no_answer_cue=False)),1,'blind-contrast')
run('claimed actual learning gain',change(lambda r:r['blind'].update(claims_learning_gain=True)),1,'blind-semantics')
run('observed changed request action unchanged',change(lambda r:r['blind']['after'].update(observed_order=['STAMP','SEAL'])),1,'blind-semantics')
run('recycled blind trace',change(lambda r:r['blind']['after'].update(trace_sha256=D(15))),1,'trace-identity')
print('26 fictional assertions; consistency only, no actual game or learning proof.')
# Raw CLI input cases intentionally cannot be represented by an ordinary Python dict.
raw=json.dumps(F)
def inject_at_key(key,bad):
    return raw.replace(json.dumps(key)+':',json.dumps(key)+': '+bad+', '+json.dumps(key)+':',1)
# Replace the timestamp value itself, without adding arbitrary fields.
def nonfinite(token):
    return raw.replace('"ms": 100','"ms": '+token,1)
cases=[
 ('duplicate root key',inject_at_key('schema','0'),1),
 ('duplicate nested key',inject_at_key('ms','-1'),1),
 ('literal NaN',nonfinite('NaN'),1),
 ('literal Infinity',nonfinite('Infinity'),1),
 ('literal negative Infinity',nonfinite('-Infinity'),1),
 ('finite syntax overflow exponent',nonfinite('1e9999'),1),
 ('valid exact byte limit',raw+' '*(2_000_000-len(raw.encode('utf-8'))),0),
 ('oversize otherwise valid JSON',raw+' '*(2_000_001-len(raw.encode('utf-8'))),1),
 ('deep recursive JSON','['*10000+'0'+']'*10000,1),
]
fails=[]
for name,value,code in cases:
    with tempfile.TemporaryDirectory() as t:
        x=pathlib.Path(t)/'raw-fiction.json';x.write_bytes(value.encode('utf-8'))
        p=subprocess.run([sys.executable,str(P),str(x)],capture_output=True,text=True)
        try:
            o=json.loads(p.stdout)
            assert p.returncode==code and not p.stderr and o['status']==('HOLD' if code else 'MEASUREMENTS_CONSISTENT_ONLY')
            assert o['owner_delivery_approved'] is False and o['release_approved'] is False and o['learning_gain_verified'] is False
            if code:assert o['issue_codes']==['record-shape']
            print('PASS',name)
        except (ValueError,KeyError,AssertionError):
            fails.append(name);print('FAIL',name,p.returncode,p.stdout[:300],p.stderr[:500])
assert not fails,fails
print('9 fictional CLI input-hardening assertions; consistency only.')
