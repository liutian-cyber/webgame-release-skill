#!/usr/bin/env python3
"""Narrow private offline ZIP structure preflight; not the official CLI or host check."""
import argparse,json,math,zipfile
from pathlib import Path
MIB=1024*1024

def size_issues(target,size,expanded,count):
    issues=[]
    if (target=='mobile' and size>=50*MIB) or (target=='pc' and size>200*MIB):issues.append('zip-size')
    if target=='mobile':
        if expanded>256*MIB:issues.append('mobile-expanded')
        if count>10000:issues.append('mobile-entry-count')
    return issues

def unique(pairs):
    result={}
    for k,v in pairs:
        if k in result:raise ValueError('duplicate config key')
        result[k]=v
    return result

def finite_float(s):
    v=float(s)
    if not math.isfinite(v):raise ValueError('nonfinite')
    return v

def reject_constant(_):
    raise ValueError('nonfinite')

def normalized(path):
    if not isinstance(path,str) or not path or '\\' in path or ':' in path or any(ord(c)<32 for c in path):return None
    path=path.rstrip('/')
    if not path or any(p in ('','.','..') for p in path.split('/')):return None
    return path

def config(z,infos,name):
    info=infos.get(name)
    if info is None or info.file_size>2_000_000 or info.flag_bits&1:raise ValueError('local config read guard')
    with z.open(info) as f:raw=f.read(2_000_001)
    if len(raw)>2_000_000:raise ValueError('local config read guard')
    parsed=json.loads(raw,object_pairs_hook=unique,parse_constant=reject_constant,parse_float=finite_float)
    if not isinstance(parsed,dict):raise ValueError('config not object')
    return parsed

def check(target,path):
    issues=[]
    def need(ok,issue):
        if not ok and issue not in issues:issues.append(issue)
    size=path.stat().st_size
    if size_issues(target,size,0,0):return size_issues(target,size,0,0)
    with zipfile.ZipFile(path) as z:
        items=z.infolist()
        issues.extend(size_issues(target,size,sum(i.file_size for i in items),len(items)))
        infos={}
        seen=set()
        for i in items:
            p=normalized(i.filename)
            need(p is not None and p not in seen,'zip-path')
            if p is None:continue
            seen.add(p)
            if not i.is_dir():infos[p]=i
        need('game.js' in infos and infos['game.js'].file_size>0,'root-entry')
        try:
            g=config(z,infos,'game.json')
            config(z,infos,'project.config.json')
        except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError,RuntimeError,zipfile.BadZipFile):return issues+['target-config']
        if target=='pc':
            need(g.get('displayMode')=='pc' and g.get('deviceOrientation')=='landscape','target-config')
        else:
            need(g.get('displayMode')!='pc' and all(k not in g or g[k] in ('portrait','landscape') for k in ('deviceOrientation','feedOrientation')),'target-config')
        keys=[k for k in ('subPackages','subpackages') if k in g]
        need(len(keys)<=1,'subpackage-config')
        groups=g.get(keys[0],[]) if keys else []
        if not isinstance(groups,list):return issues+['subpackage-config']
        if target=='pc' and size>4*MIB:need(bool(groups),'pc-subpackage-required')
        roots=set()
        for group in groups:
            root=normalized(group.get('root')) if isinstance(group,dict) else None
            if root is None or root in roots:
                need(False,'subpackage-config');continue
            roots.add(root)
            entry=infos.get(root+'/game.js')
            need(entry is not None and entry.file_size>0,'subpackage-entry')
    return issues

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--target',choices=('mobile','pc'),required=True)
    p.add_argument('archive',type=Path)
    a=p.parse_args()
    try:issues=check(a.target,a.archive)
    except (OSError,ValueError,TypeError,KeyError,OverflowError,RecursionError,RuntimeError,zipfile.BadZipFile,NotImplementedError):issues=['archive-unreadable']
    print(json.dumps(dict(target=a.target,status='HOLD' if issues else 'STRUCTURE_CONSISTENT_ONLY',issue_codes=issues,owner_scope_verified=False,host_compatibility_verified=False,release_approved=False,manual_review=['current-official-target-availability-and-owner-scope','official-pack-and-complete-integrity-dependencies-network','post-pack-transcoded-pixel-readback-and-live-host','separate-mobile-touch-and-pc-mouse-resize-save']),ensure_ascii=False))
    return int(bool(issues))
if __name__=='__main__':raise SystemExit(main())
