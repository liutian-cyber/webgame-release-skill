#!/usr/bin/env python3
"""Fictional timing, input, and visual records only, not an actual GPU or browser."""
import copy,json,pathlib,subprocess,sys,tempfile
CHECK=pathlib.Path(__file__).with_name('check_capture_isolation.py')
I={'build_sha256':'1'*64,'route':'fictional-route','environment':'fictional-host','browser':'fictional-browser-version','input':'visible-normal-controls','viewport':'800x450@1','starting_state':'fictional-save-state','render_settings':'fictional-settings'}
F={'schema':1,'identity':I,'helper':{'scope':'EXACT_CANDIDATE','authorized':True,'same_build_access':True,'browser_ready':True,'input_ready':True,'artifact_readback':True,'device_class':'DESKTOP_SOFTWARE'},
   'target_device':'PHYSICAL_ANDROID',
   'cold':{'identity':I,'cache':'COLD','status':'OBSERVED','network_evidence':'fictional-cold-log'},
   'runtime':{'identity':I,'cache':'WARM','capture':'OFF','window_ms':12000,'status':'OBSERVED','callback_ms':[0,10,70,180,300,12000],'state_transition':'OBSERVED','input_evidence':'fictional-input','error_evidence':'fictional-errors','gpu_timing':{'support':'UNSUPPORTED','samples_ms':None}},
   'visual':{'identity':I,'cache':'WARM','status':'OBSERVED','window_ms':12000,'native_resolution':'800x450','frames':[{'t_ms':0,'sha256':'a'*64},{'t_ms':6000,'sha256':'b'*64},{'t_ms':12000,'sha256':'c'*64}], 'state_transition':'OBSERVED','decoded_review':'fictional-review'}}
def run(label,mut=None,want='DIAGNOSTIC_RECORD_ONLY',block=None,metrics=None):
    d=copy.deepcopy(F)
    if mut:mut(d)
    if not CHECK.exists():raise AssertionError('RED: previous package lacks capture-isolation checker')
    with tempfile.TemporaryDirectory() as td:
        p=pathlib.Path(td)/'fixture.json';p.write_text(json.dumps(d))
        r=subprocess.run([sys.executable,str(CHECK),str(p)],capture_output=True,text=True)
        assert r.returncode==(1 if want=='HOLD' else 0),(label,r.stdout,r.stderr)
        e=json.loads(r.stdout)
    assert e['status']==want and all(e[k] is False for k in ('release_authorized','gpu_cause_established','physical_device_verified','actual_presented_fps_verified','visual_quality_verified')),(label,e)
    if block:assert block in e['declared_blockers'],(label,e)
    if metrics:
        for k,v in metrics.items():assert e['callback_metrics'][k]==v,(label,e)
    print('PASS',label)
run('reported warm off-capture intervals, separate visual evidence, physical target pending',block='target-device-not-matched',metrics={'interval_count':5,'p50_ms':110,'p95_ms':11700,'max_ms':11700,'over_50ms':4,'over_100ms':3})
run('helper public 2D is not exact 3D candidate',lambda d:d['helper'].update(scope='PUBLIC_2D_AUXILIARY'),block='helper-scope')
run('helper permission missing',lambda d:d['helper'].update(authorized=False),block='helper-capability')
run('helper cannot retrieve result artifact',lambda d:d['helper'].update(artifact_readback=False),block='helper-capability')
run('cold network absent truthfully',lambda d:d['cold'].update(status='TIMEOUT',network_evidence=None),block='cold-network-unverified')
run('not actually cold',lambda d:d['cold'].update(cache='WARM'),want='HOLD')
run('capture ON invalid runtime measurement',lambda d:d['runtime'].update(capture='ON'),want='HOLD')
run('runtime short timeout and sparse callback honest',lambda d:d['runtime'].update(window_ms=7000,status='TIMEOUT',callback_ms=[0],state_transition='UNOBSERVED'),block='runtime-incomplete',metrics={'interval_count':0,'p50_ms':None,'p95_ms':None,'max_ms':None,'over_50ms':None,'over_100ms':None})
run('zero callback samples unknown',lambda d:d['runtime'].update(callback_ms=[],status='TIMEOUT',state_transition='UNOBSERVED'),block='runtime-incomplete',metrics={'interval_count':0,'p50_ms':None})
run('two callbacks one interval',lambda d:d['runtime'].update(callback_ms=[100,150]),metrics={'interval_count':1,'p50_ms':50,'p95_ms':50,'over_50ms':0,'over_100ms':0})
run('short observed window invalid',lambda d:d['runtime'].update(window_ms=11999,callback_ms=[0,100]),want='HOLD')
run('nonmonotonic callbacks invalid',lambda d:d['runtime'].update(callback_ms=[100,99]),want='HOLD')
run('timestamp outside window',lambda d:d['runtime'].update(callback_ms=[0,13000]),want='HOLD')
run('unknown GPU data cannot be invented',lambda d:d['runtime']['gpu_timing'].update(samples_ms=[10]),want='HOLD')
run('visual timeout marked hold',lambda d:d['visual'].update(status='TIMEOUT',frames=[],window_ms=500,state_transition='UNOBSERVED'),block='visual-unverified')
run('duplicate visual images not distinct',lambda d:[f.update(sha256='a'*64) for f in d['visual']['frames']],block='visual-insufficient-distinct')
run('same route but altered render settings invalid',lambda d:d['visual'].update(identity=dict(I,render_settings='different')),want='HOLD')
run('changed build invalid',lambda d:d['runtime'].update(identity=dict(I,build_sha256='2'*64)),want='HOLD')
run('physical label still does not verify physical FPS',lambda d:d['helper'].update(device_class='PHYSICAL_ANDROID'))
run('actual state absent despite callback metrics',lambda d:d['runtime'].update(state_transition='UNOBSERVED'),block='runtime-state-unverified')
