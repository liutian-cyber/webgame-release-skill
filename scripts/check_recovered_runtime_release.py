#!/usr/bin/env python3
"""Offline exact recovered runtime projection and distributor-download byte comparison.

Requires a trusted, independently reviewed deployment/revision and inventory record.
Never authenticates the official provenance or grants release authorization.
"""
import argparse,hashlib,json,re,stat,zipfile
from pathlib import Path
from check_transport_identity_gate import Hold,need,json_obj,hashstream,sha_file,MAX_BYTES,MAX_ENTRIES,MAX_CONFIG
from platform_handoff import normalize as runtime_path, Blocked

# Narrow explicit exclusions only; reviewed hosting config cannot enter the game ZIP.
METADATA={'hosting.json','.openai/hosting.json','.gitignore','.gitattributes'}
def digest(v):return isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v) is not None
def revision(v):return isinstance(v,str) and re.fullmatch('(?:[0-9a-f]{40}|[0-9a-f]{64})',v) is not None
def text(v):return isinstance(v,str) and 0<len(v.strip())<=2048
def obj(v,c):
    need(isinstance(v,dict),c);return v
def record(p):
    need(p.is_file() and not p.is_symlink() and p.stat().st_size<=MAX_CONFIG,'record-input')
    with p.open('rb') as f:return json_obj(f.read(MAX_CONFIG+1))
def inventory(rows,excluded=False):
    code='excluded-metadata' if excluded else 'runtime-inventory'
    need(isinstance(rows,list) and len(rows)<=MAX_ENTRIES and (excluded or bool(rows)),code)
    result={};folded=set()
    fields={'path','sha256','bytes'}|({'review_evidence'} if excluded else set())
    for r in rows:
        need(isinstance(r,dict) and set(r)==fields,code)
        name=r['path'];need(isinstance(name,str),code)
        if excluded:need(name in METADATA and text(r['review_evidence']),code)
        else:
            try:need(runtime_path(name)==name,code)
            except Blocked:raise Hold(code)
            need(name not in METADATA,code)
        need(digest(r['sha256']) and type(r['bytes']) is int and 0<=r['bytes']<=MAX_BYTES,code)
        need(name.casefold() not in folded,code);folded.add(name.casefold())
        result[name]=(r['sha256'],r['bytes'])
    return result
def archive_files(p,excluded_allowed=False):
    result={};seen=set();files=set();dirs=set()
    try:
        need(p.is_file() and not p.is_symlink() and p.stat().st_size<=MAX_BYTES,'archive-limit')
        with zipfile.ZipFile(p) as z:
            info=z.infolist()
            need(0<len(info)<=MAX_ENTRIES and sum(i.file_size for i in info)<=MAX_BYTES,'archive-limit')
            for i in info:
                name=i.filename;base=name.rstrip('/');parts=base.split('/')
                need(i.orig_filename==name and bool(base) and '\\' not in name and ':' not in name and all(x not in ('','.','..') and x.casefold()!='.git' and not any(ord(c)<32 for c in x) for x in parts),'archive-structure')
                folded=base.casefold();need(folded not in seen,'archive-structure');seen.add(folded)
                parents=['/'.join(parts[:j]).casefold() for j in range(1,len(parts))]
                need(not any(x in files for x in parents),'archive-structure')
                dirs.update(parents)
                mode=stat.S_IFMT(i.external_attr>>16)
                need((mode in (0,stat.S_IFDIR) if i.is_dir() else mode in (0,stat.S_IFREG)) and not i.flag_bits&1,'archive-structure')
                if i.is_dir():
                    dirs.add(folded);need(i.file_size==0,'archive-structure')
                    with z.open(i) as f:need(f.read()==b'','archive-structure')
                    continue
                need(folded not in dirs,'archive-structure');files.add(folded)
                if excluded_allowed and name in METADATA:pass
                else:
                    need(name not in METADATA,'metadata-in-runtime')
                    try:need(runtime_path(name)==name,'runtime-path')
                    except Blocked:raise Hold('runtime-path')
                with z.open(i) as f:
                    # Streaming all payload bytes verifies ZIP-member CRC.
                    result[name]=(hashstream(f),i.file_size)
            # Redundant directory entries are not runtime files, but stray directories are forbidden.
            need(all(any(n.casefold().startswith(d+'/') for n in result) for d in dirs),'archive-structure')
    except Hold:raise
    except (OSError,ValueError,RuntimeError,NotImplementedError,zipfile.BadZipFile,EOFError,OverflowError):raise Hold('archive-integrity')
    return result
def check(source,candidate,download,record_path):
    r=record(record_path);need(type(r.get('schema')) is int and r['schema']==1,'schema')
    d=obj(r.get('deployment'),'deployment')
    need(revision(d.get('deployed_revision')) and d.get('deployed_revision')==d.get('recovered_revision'),'deployment-revision')
    need(text(d.get('deployment_evidence')) and text(d.get('source_fetch_evidence')),'deployment-evidence')
    a=inventory(r.get('runtime_inventory'));m=inventory(r.get('excluded_metadata'),excluded=True)
    need('index.html' in a and a['index.html'][1]>0 and not set(a)&set(m),'runtime-inventory')
    s=archive_files(source,excluded_allowed=True)
    need(s=={**a,**m},'source-projection')
    b=archive_files(candidate)
    need(b==a,'runtime-equivalence')
    # A recompressed ZIP with the same entries is not evidence of exact downloaded slot bytes.
    need(download.is_file() and not download.is_symlink() and download.stat().st_size<=MAX_BYTES,'download-file')
    need(not candidate.samefile(download) and not source.samefile(download),'independent-download-file')
    packed=sha_file(candidate);readback=sha_file(download)
    need(candidate.stat().st_size==download.stat().st_size and packed==readback,'download-byte-identity')
    l=obj(r.get('listing'),'listing')
    need(l.get('operation')=='UPDATE_EXISTING' and l.get('update_status')=='CONFIRMED','listing-update')
    need(text(l.get('prior_item')) and l.get('prior_item')==l.get('updated_item')==l.get('readback_item'),'listing-item')
    need(text(l.get('expected_slot')) and l.get('expected_slot')==l.get('readback_slot'),'listing-slot')
    need(text(l.get('official_readback_evidence')),'listing-evidence')
    host=obj(r.get('host'),'host')
    need(host.get('iframe_build') in ('MATCHED','UNKNOWN','MISMATCH'),'host-build-status')
    blocks=set()
    if host.get('iframe_build')!='MATCHED' or host.get('build_sha256')!=packed:blocks.add('host-build-identity')
    for k,code in [('natural_play','host-natural-play'),('save_relaunch','host-save-relaunch'),('overlay_safe_area','host-overlay-safe-area')]:
        need(host.get(k) in ('PASS','FAIL','NOT_TESTED','BLOCKED'),'host-gate-status')
        if host.get(k)!='PASS':blocks.add(code)
    if host.get('iframe_build')=='MATCHED' or any(host.get(k) in ('PASS','FAIL') for k in ('natural_play','save_relaunch','overlay_safe_area')):
        need(text(host.get('evidence_ref')),'host-evidence')
    return {'source_export_sha256':sha_file(source),'runtime_file_count':len(a),'excluded_metadata_count':len(m),'candidate_sha256':packed,'download_sha256':readback,'candidate_bytes':candidate.stat().st_size,'declared_blockers':sorted(blocks)}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source_export','candidate','download','private_record'):p.add_argument(k,type=Path)
    a=p.parse_args();issues=[];result={}
    try:result=check(a.source_export,a.candidate,a.download,a.private_record)
    except Hold as e:issues=[str(e)]
    except (OSError,ValueError,TypeError,RuntimeError,RecursionError,OverflowError):issues=['invalid-input']
    out={'status':'HOLD' if issues else 'RUNTIME_DISTRIBUTION_BYTES_CONSISTENT_ONLY','issue_codes':issues,'declared_blockers':[],'official_source_authenticated':False,'official_download_origin_verified':False,'platform_host_verified':False,'release_authorized':False,**result}
    print(json.dumps(out,ensure_ascii=False));return 1 if issues else 0
if __name__=='__main__':raise SystemExit(main())
