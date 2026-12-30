#!/usr/bin/env python3
"""Fictional readiness timeline declarations; not actual SDK, game or host."""
import copy,json,pathlib,subprocess,sys,tempfile
P=pathlib.Path(__file__).with_name('check_first_scene_ready_gate.py')
D=lambda n:format(n,'064x')
F=dict(schema=1,candidate_sha256=D(1),environment_sha256=D(2),documented_sdk_version='fictional-version',documented_api_verified=True,
    attempt_id='fictional-first',boot_ms=100,
    first_scene=dict(attempt_id='fictional-first',kind='WELCOME',visible_ms=420,actionable_ms=425,real_visible=True,real_hit_verified=True,evidence_sha256=D(3)),
    reported=[dict(attempt_id='fictional-first',method='DIRECT',timestamp_ms=433,measurement_ms=432,cost_ms=332,evidence_sha256=D(4))],
    official_pack=dict(exit_code=0,errors=0,unresolved_warnings=[],evidence_sha256=D(5)),claims_host_passed=False)
def ch(fn):r=copy.deepcopy(F);fn(r);return r
def run(name,r,expect,issue=None):
    with tempfile.TemporaryDirectory() as t:
        x=pathlib.Path(t)/'fiction.json';x.write_text(json.dumps(r))
        p=subprocess.run([sys.executable,str(P),str(x)],capture_output=True,text=True)
        assert p.returncode==expect,(name,p.returncode,p.stdout,p.stderr)
        o=json.loads(p.stdout);assert o['status']==('HOLD' if expect else 'MEASUREMENTS_CONSISTENT_ONLY')
        assert o['host_compatibility_verified'] is False and o['release_approved'] is False
        if issue:assert issue in o['issue_codes'],(name,o)
        print('PASS',name)
run('fictional direct post-ready real elapsed declaration',F,0)
def deferred(r):r['reported'][0].update(method='DEFERRED_CALLBACK',measurement_ms=None,cost_ms=None)
run('one documented deferred callback',ch(deferred),0)
run('responsive loading scene is not full game',ch(lambda r:r['first_scene'].update(kind='RESPONSIVE_LOADING')),0)
run('real actionable retry screen',ch(lambda r:r['first_scene'].update(kind='RESPONSIVE_RETRY')),0)
run('blank screen never ready',ch(lambda r:r['first_scene'].update(real_visible=False)),1,'actual-first-scene')
run('paint but no real hit',ch(lambda r:r['first_scene'].update(real_hit_verified=False)),1,'actual-first-scene')
run('premature ready before actionability',ch(lambda r:r['reported'][0].update(timestamp_ms=423,measurement_ms=422,cost_ms=322)),1,'ready-order')
run('measurement before actionable surface',ch(lambda r:r['reported'][0].update(measurement_ms=424,cost_ms=324)),1,'ready-order')
run('fabricated direct elapsed',ch(lambda r:r['reported'][0].update(cost_ms=1)),1,'ready-cost')
run('negative cost time',ch(lambda r:r['reported'][0].update(cost_ms=-1)),1,'ready-cost')
run('unsafe integer cost time',ch(lambda r:r['reported'][0].update(cost_ms=2**53)),1,'ready-cost')
run('duplicate ready after resize',ch(lambda r:r['reported'].append(dict(r['reported'][0],timestamp_ms=700))),1,'ready-once')
run('mix direct and deferred',ch(lambda r:r['reported'].append(dict(r['reported'][0],method='DEFERRED_CALLBACK',measurement_ms=None,cost_ms=None))),1,'ready-once')
run('stale attempt scene',ch(lambda r:r['first_scene'].update(attempt_id='old')),1,'actual-first-scene')
run('stale attempt ready',ch(lambda r:r['reported'][0].update(attempt_id='old')),1,'ready-order')
run('guessed unavailable API',ch(lambda r:r.update(documented_api_verified=False)),1,'version-api')
run('bad static pack with valid observed behaviour',ch(lambda r:r['official_pack'].update(exit_code=1,errors=1)),1,'official-pack')
run('open static warning after pack',ch(lambda r:r['official_pack'].update(unresolved_warnings=['fictional-api-escape'])),1,'unresolved-warning')
run('static package is not host verification',ch(lambda r:r.update(claims_host_passed=True)),1,'host-claim')
print('19 fictional first-scene order assertions; consistency only.')
