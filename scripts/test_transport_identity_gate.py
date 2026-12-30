#!/usr/bin/env python3
"""Synthetic ZIP byte-comparison fixtures; not a real official host or upload."""
import json,pathlib,subprocess,sys,tempfile,zipfile,warnings
P=pathlib.Path(__file__).with_name('check_transport_identity_gate.py')
F={'projectname':'fictional','compileType':'game','appid':''}
B=dict(F,appid='fictional-only-binding')
POL=dict(schema=1,expected_appid='fictional-only-binding',official_binding_evidence_sha256='a'*64)
def cfg(r):return json.dumps(r).encode()
def build(f,items,compression=zipfile.ZIP_DEFLATED):
    with zipfile.ZipFile(f,'w',compression) as z:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore',UserWarning)
            for n,b in items:z.writestr(n,b)
def files(config):return [('project.config.json',cfg(config)),('game.js',b'fictional logic'),('assets/p.png',b'fictional image')]
def run(name,a,b,expect,issue=None,policy=POL,compression=zipfile.ZIP_STORED,corrupt=False):
    with tempfile.TemporaryDirectory() as d:
        d=pathlib.Path(d); x=d/'pre.zip';y=d/'transport.zip';p=d/'binding.json'
        build(x,a);build(y,b,compression)
        if corrupt:
            data=y.read_bytes().replace(b'fictional logic',b'fictional tampr',1)
            y.write_bytes(data)
        p.write_text(json.dumps(policy))
        if not P.exists():raise AssertionError('RED: transport comparator implementation is absent')
        r=subprocess.run([sys.executable,str(P),str(x),str(y),str(p)],capture_output=True,text=True)
        assert r.returncode==expect,(name,r.returncode,r.stdout,r.stderr)
        o=json.loads(r.stdout)
        assert o['status']==('HOLD' if expect else 'CONTENT_IDENTITY_CONSISTENT_ONLY'),(name,o)
        for k in ['official_upload_verified','native_device_verified','release_approved']:assert o[k] is False
        assert 'fictional-only-binding' not in r.stdout
        if issue:assert issue in o['issue_codes'],(name,o)
        print('PASS',name)
run('allow explicit single appid binding with recompression',files(F),files(B),0)
run('already bound unchanged logical archive',files(B),files(B),0)
run('allow missing old appid only',files({k:v for k,v in F.items() if k!='appid'}),files(B),0)
run('wrong appid rejected',files(F),files(dict(B,appid='wrong')),1,'binding-mismatch')
run('missing new appid rejected',files(F),files(F),1,'binding-mismatch')
run('name change rejected',files(F),files(dict(B,projectname='different')),1,'config-other-change')
run('nested type mutation rejected',files(dict(F,flag=1)),files(dict(B,flag=True)),1,'config-other-change')
run('script mutation rejected',files(F),files(B)[:1]+[('game.js',b'bad')]+files(B)[2:],1,'content-changed')
run('asset mutation rejected',files(F),files(B)[:2]+[('assets/p.png',b'bad')],1,'content-changed')
run('added entry rejected',files(F),files(B)+[('other.js',b'bad')],1,'entry-set')
run('removed entry rejected',files(F),files(B)[:2],1,'entry-set')
run('duplicate entry rejected',files(F),files(B)+[('game.js',b'bad')],1,'archive-structure')
run('case collision rejected',files(F),files(B)+[('GAME.js',b'bad')],1,'archive-structure')
run('traversal rejected',files(F),files(B)+[('../bad',b'x')],1,'archive-structure')
run('duplicate JSON key rejected',files(F),[('project.config.json',b'{"appid":"","appid":"fictional-only-binding"}')]+files(B)[1:],1,'config-json')
run('nonfinite JSON rejected',files(F),[('project.config.json',b'{"appid":"fictional-only-binding","a":NaN}')]+files(B)[1:],1,'config-json')
run('CRC corruption rejected',files(F),files(B),1,'archive-integrity',corrupt=True)
run('missing private evidence declaration rejected',files(F),files(B),1,'binding-record',policy=dict(POL,official_binding_evidence_sha256=''))
run('extra binding field claim rejected',files(F),files(B),1,'binding-record',policy=dict(POL,claims_official_upload=True))
run('arbitrary old bound id cannot be changed silently',files(dict(F,appid='other')),files(B),1,'unexpected-old-binding')
print('20 synthetic ZIP assertions; actual bytes, no official upload/device/release claim.')
