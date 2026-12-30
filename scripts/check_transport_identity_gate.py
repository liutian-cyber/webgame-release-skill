#!/usr/bin/env python3
"""Offline archive identity check. Never authorizes an upload or certifies a device."""
import argparse,hashlib,json,re,stat,zipfile
from pathlib import Path
CONFIG='project.config.json'
MAX_CONFIG=1024*1024
MAX_BYTES=1024*1024*1024
MAX_ENTRIES=20000
class Hold(Exception):pass
def need(ok,code):
    if not ok:raise Hold(code)
def unique(pairs):
    d={}
    for k,v in pairs:
        if k in d:raise ValueError('duplicate')
        d[k]=v
    return d
def reject_constant(_):raise ValueError('nonfinite')
def json_obj(b):
    need(len(b)<=MAX_CONFIG,'config-json')
    try:
        d=json.loads(b.decode('utf-8'),object_pairs_hook=unique,parse_constant=reject_constant)
        need(isinstance(d,dict),'config-json')
        json.dumps(d,allow_nan=False)
        return d
    except (ValueError,TypeError,UnicodeError,RecursionError):raise Hold('config-json')
def hashstream(f):
    h=hashlib.sha256()
    for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def sha_file(p):
    with p.open('rb') as f:return hashstream(f)
def binding(p):
    try:
        with p.open('rb') as f:r=json_obj(f.read(MAX_CONFIG+1))
        need(set(r)=={'schema','expected_appid','official_binding_evidence_sha256'},'binding-record')
        need(type(r['schema']) is int and r['schema']==1,'binding-record')
        v=r['expected_appid'];s=r['official_binding_evidence_sha256']
        need(isinstance(v,str) and 0<len(v)<=128 and v==v.strip() and '\x00' not in v,'binding-record')
        need(isinstance(s,str) and bool(re.fullmatch('[a-f0-9]{64}',s)),'binding-record')
        return v
    except (Hold,OSError):raise Hold('binding-record')
def scan(p):
    hashes={}; seen=set();files=set();dirs=set();conf=None
    try:
        need(p.stat().st_size<=MAX_BYTES,'archive-limit')
        with zipfile.ZipFile(p) as z:
            info=z.infolist()
            need(0<len(info)<=MAX_ENTRIES and sum(i.file_size for i in info)<=MAX_BYTES,'archive-limit')
            for i in info:
                name=i.filename; base=name.rstrip('/')
                parts=base.split('/')
                need(i.orig_filename==name and bool(base) and '\\' not in name and ':' not in name and all(x not in ('','.','..') and not any(ord(c)<32 for c in x) for x in parts),'archive-structure')
                folded=base.casefold()
                need(folded not in seen,'archive-structure');seen.add(folded)
                mode=stat.S_IFMT(i.external_attr>>16)
                need((mode in (0,stat.S_IFDIR) if i.is_dir() else mode in (0,stat.S_IFREG)) and not i.flag_bits&1,'archive-structure')
                parents=['/'.join(parts[:j]).casefold() for j in range(1,len(parts))]
                need(not any(x in files for x in parents),'archive-structure')
                dirs.update(parents)
                if i.is_dir():dirs.add(folded)
                else:
                    need(folded not in dirs,'archive-structure');files.add(folded)
                with z.open(i) as f:
                    if name==CONFIG:
                        need(i.file_size<=MAX_CONFIG,'config-json')
                        b=f.read(MAX_CONFIG+1);need(len(b)<=MAX_CONFIG,'config-json')
                        conf=json_obj(b);hashes[name]=hashlib.sha256(b).hexdigest()
                    else:hashes[name]=hashstream(f)
            need(conf is not None,'config-json')
    except Hold:raise
    except (OSError,ValueError,RuntimeError,NotImplementedError,zipfile.BadZipFile,EOFError,OverflowError):raise Hold('archive-integrity')
    return hashes,conf
def canonical(r):return json.dumps(r,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)
def check(pre,transport,record):
    target=binding(record);a,old=scan(pre);b,new=scan(transport)
    need(set(a)==set(b),'entry-set')
    need(isinstance(new.get('appid'),str) and new['appid']==target,'binding-mismatch')
    need('appid' not in old or (isinstance(old['appid'],str) and old['appid'] in ('',target)),'unexpected-old-binding')
    need(canonical({k:v for k,v in old.items() if k!='appid'})==canonical({k:v for k,v in new.items() if k!='appid'}),'config-other-change')
    need(all(a[n]==b[n] for n in a if n!=CONFIG),'content-changed')
    return {'entry_count':len(a),'unchanged_entry_count':sum(a[n]==b[n] for n in a),'binding_config_bytes_changed':a[CONFIG]!=b[CONFIG],'pre_sha256':sha_file(pre),'transport_sha256':sha_file(transport)}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for x in ('pre','transport','private_binding_record'):p.add_argument(x,type=Path)
    a=p.parse_args();issues=[];result={}
    try:result=check(a.pre,a.transport,a.private_binding_record)
    except Hold as e:issues=[str(e)]
    except (OSError,ValueError,RuntimeError,RecursionError,OverflowError):issues=['archive-integrity']
    print(json.dumps(dict(status='HOLD' if issues else 'CONTENT_IDENTITY_CONSISTENT_ONLY',issue_codes=issues,official_upload_verified=False,native_device_verified=False,release_approved=False,**result)))
    return int(bool(issues))
if __name__=='__main__':raise SystemExit(main())
