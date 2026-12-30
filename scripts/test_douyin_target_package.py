#!/usr/bin/env python3
"""Original synthetic ZIP fixtures, never official host, customer data or release evidence."""
from pathlib import Path
import json,subprocess,sys,tempfile,zipfile,runpy
P=Path(__file__).with_name('check_douyin_target_package.py')
M=1024*1024
with tempfile.TemporaryDirectory() as td:
    root=Path(td)
    def fixture(name,config=None,extras=None,exact=None):
        p=root/name
        files={'game.js':b'// fictional entry','game.json':json.dumps(config or {}).encode(),'project.config.json':b'{}'}
        files.update(extras or {})
        if exact is not None:files['pad.bin']=b''
        def write():
            with zipfile.ZipFile(p,'w',compression=zipfile.ZIP_STORED) as z:
                for n,b in files.items():z.writestr(n,b)
        write()
        if exact is not None:
            fixed=p.stat().st_size;assert fixed<=exact
            files['pad.bin']=b'x'*(exact-fixed);write();assert p.stat().st_size==exact
        return p
    def run(name,target,p,expect,issue=None):
        r=subprocess.run([sys.executable,str(P),'--target',target,str(p)],capture_output=True,text=True)
        assert r.returncode==expect,(name,r.returncode,r.stdout,r.stderr)
        o=json.loads(r.stdout);assert o['status']==('HOLD' if expect else 'STRUCTURE_CONSISTENT_ONLY')
        assert o['target']==target and not o['owner_scope_verified'] and not o['release_approved'] and not o['host_compatibility_verified']
        if issue:assert issue in o['issue_codes'],(name,o)
        print('PASS',name)
    pc={'displayMode':'pc','deviceOrientation':'landscape'}
    sub={'name':'scene','root':'scene'}
    run('small mobile ZIP','mobile',fixture('m.zip'),0)
    run('small PC ZIP','pc',fixture('p.zip',pc),0)
    run('PC cannot be counted as mobile','mobile',fixture('pm.zip',pc),1,'target-config')
    run('mobile cannot be counted as PC','pc',fixture('mp.zip'),1,'target-config')
    run('exact 4 MiB PC may be single package','pc',fixture('p4.zip',pc,exact=4*M),0)
    run('4 MiB plus one PC must split','pc',fixture('p4plus.zip',pc,exact=4*M+1),1,'pc-subpackage-required')
    run('4 MiB plus one PC genuine split','pc',fixture('p4split.zip',{**pc,'subPackages':[sub]},{'scene/game.js':b'// entry'},exact=4*M+1),0)
    run('PC declaration only no entry','pc',fixture('p4missing.zip',{**pc,'subPackages':[sub]},exact=4*M+1),1,'subpackage-entry')
    run('PC empty entry','pc',fixture('p4empty.zip',{**pc,'subPackages':[sub]},{'scene/game.js':b''},exact=4*M+1),1,'subpackage-entry')
    run('mixed spelling declaration','pc',fixture('pmix.zip',{**pc,'subPackages':[sub],'subpackages':[sub]},{'scene/game.js':b'// entry'}),1,'subpackage-config')
    run('mobile actual split','mobile',fixture('msplit.zip',{'subPackages':[sub]},{'scene/game.js':b'// entry'}),0)
    run('mobile missing physical split','mobile',fixture('mmissing.zip',{'subPackages':[sub]}),1,'subpackage-entry')
    run('duplicate subpackage roots','mobile',fixture('mdup.zip',{'subPackages':[sub,{'name':'other','root':'scene'}]},{'scene/game.js':b'// entry'}),1,'subpackage-config')
    run('missing root config','mobile',fixture('mbad.zip',extras={'game.json':b'[]'}),1,'target-config')
    run('duplicate JSON keys','mobile',fixture('mjson.zip',extras={'game.json':b'{"deviceOrientation":"portrait","deviceOrientation":"landscape"}'}),1,'target-config')
    # Sparse oversized files demonstrate the real-byte preflight without memory/disk blowup.
    for target,size in [('mobile',50*M),('pc',200*M+1)]:
        p=root/(target+'-large.zip')
        with p.open('wb') as f:f.truncate(size)
        run('actual oversized '+target,target,p,1,'zip-size')
    # Pure arithmetic precisely tests both official limits, independent of ZIP format.
    fn=runpy.run_path(str(P))['size_issues']
    for name,target,size,expanded,count,want in [
      ('mobile one byte under','mobile',50*M-1,256*M,10000,[]),
      ('mobile exact limit','mobile',50*M,256*M,10000,['zip-size']),
      ('mobile expanded one byte over','mobile',1,256*M+1,10000,['mobile-expanded']),
      ('mobile count one over','mobile',1,1,10001,['mobile-entry-count']),
      ('PC exact cap','pc',200*M,0,0,[]),
      ('PC cap plus one','pc',200*M+1,0,0,['zip-size'])]:
        assert fn(target,size,expanded,count)==want,name;print('PASS',name)
print('23 fictional ZIP/byte-boundary assertions; structure only.')
