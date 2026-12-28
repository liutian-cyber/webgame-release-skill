#!/usr/bin/env python3
"""Original offline-only H5 packaging and handoff helper. Python standard library, no network/subprocess."""
from __future__ import annotations
import argparse
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
import posixpath
import re
import stat
import sys
from urllib.parse import urlsplit, unquote
import zipfile

REGISTRY = Path(__file__).resolve().parent.parent / "resources" / "platform-handoff-registry.json"
MAX_FILES, MAX_TOTAL = 2000, 128 * 1024 * 1024
ALLOWED = {'.html','.htm','.css','.js','.mjs','.json','.webmanifest','.wasm','.png','.jpg','.jpeg','.webp','.avif','.gif','.svg','.ico','.mp3','.ogg','.wav','.m4a','.aac','.mp4','.webm','.woff','.woff2','.ttf','.otf','.glb','.gltf','.bin','.ktx2','.basis','.txt','.md','.csv','.atlas','.fnt'}
TEXT_SCAN = {'.html','.htm','.css','.js','.mjs','.json','.webmanifest','.svg','.gltf'}
TEXT_EXTRA = {'.txt','.md','.csv','.atlas','.fnt'}
SECRET_NAME = re.compile(r"(?i)(?:^|[._-])(?:secret(?:s)?|credentials?|passwords?|private[-_]?key|api[-_]?key|auth[-_]?token)(?:[._-]|$)")
SECRET_CONTENT = re.compile(r"(?i)(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|(?:api[_-]?key|client[_-]?secret|access[_-]?token|password)\s*[\x22\x27]?\s*[:=]\s*[\x22\x27][A-Za-z0-9_./+=-]{12,})")
EXTERNAL = re.compile(r"""(?i)(?:https?://[^\s"'<>]+|(?:(?<=["'(])//)[A-Za-z0-9][^\s"'<>]+)""")
CSS_URL = re.compile(r"""(?i)url\(\s*["']?([^)"'\s]+)""")
JS_IMPORT = re.compile(r"""(?:\b(?:import|export)\s+(?:[^"'\n;]+?\s+from\s*)?["']([^"']+)["']|\bimport\s*\(\s*["']([^"']+)["'])""")

class Blocked(Exception): pass

def refuse(message: str):
    raise Blocked(message)

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def read_json(path: Path):
    def strict_pairs(pairs):
        out = {}
        for key, value in pairs:
            if key in out: refuse("Duplicate key in JSON document")
            out[key] = value
        return out
    if not path.is_file() or path.is_symlink():
        refuse("Expected a regular non-symlink JSON file")
    if path.stat().st_size > 2 * 1024 * 1024:
        refuse("JSON metadata is too large")
    try: return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=strict_pairs)
    except (UnicodeError, json.JSONDecodeError): refuse("Malformed UTF-8 JSON document")

def normalize(name):
    if not isinstance(name, str) or not name or len(name)>220 or '\\' in name or '\x00' in name or ':' in name or any(ord(c)<32 for c in name):
        refuse("Unsafe or invalid relative runtime path")
    p = PurePosixPath(name)
    if p.is_absolute() or name!=p.as_posix() or any(part in ('.','..') or part.startswith('.') for part in p.parts):
        refuse("Hidden, noncanonical or traversing runtime path")
    for part in p.parts:
        if part.casefold() in {'node_modules','src','source','sources','tests','fixtures','logs','backups','__pycache__','tools','coverage','docs','config'} or SECRET_NAME.search(part):
            refuse("Runtime inventory contains excluded development or sensitive path")
    if any(part.rstrip(" .")!=part or part.split('.')[0].casefold() in {'con','prn','aux','nul',*(f'com{i}' for i in range(1,10)),*(f'lpt{i}' for i in range(1,10))} for part in p.parts):
        refuse("Nonportable runtime path")
    if p.suffix.lower() not in ALLOWED or p.name.lower().endswith(('.map','.pem','.key','.p12','.pfx','.sqlite','.db','.bak')):
        refuse("File extension is not an approved built-runtime asset type")
    return p.as_posix()

def registry():
    raw=read_json(REGISTRY)
    if raw.get('version')!=1 or len(raw.get('entries',[]))!=13:
        refuse("Unexpected registry version or incomplete registry")
    entries={e['id']:e for e in raw['entries']}
    if len(entries)!=13: refuse("Duplicate platform key")
    return raw, entries

def platform_for(identifier):
    raw, entries=registry()
    if identifier not in entries: refuse("Select exactly one registered platform ID; no all/preset")
    return raw, entries[identifier]

def manifest_entries(path: Path):
    obj=read_json(path)
    if not isinstance(obj,dict) or set(obj)!={'version','files'} or type(obj['version']) is not int or obj['version']!=1 or not isinstance(obj['files'],list):
        refuse("Manifest must contain exactly version=1 and files")
    rows=obj['files']
    if not rows or len(rows)>MAX_FILES: refuse("Inventory file count outside bounds")
    out={}; casefold=set()
    for row in rows:
        if not isinstance(row,dict) or set(row)!={'path','sha256'}: refuse("Malformed inventory record")
        name=normalize(row['path']); digest=row['sha256']
        if not isinstance(digest,str) or not re.fullmatch('[a-f0-9]{64}',digest): refuse("Missing SHA-256")
        if name.casefold() in casefold: refuse("Duplicate or case-colliding runtime path")
        out[name]=digest;casefold.add(name.casefold())
    if 'index.html' not in out: refuse("H5 inventory requires index.html at root")
    return out

def inventory(source, expected):
    if not source.is_dir() or source.is_symlink(): refuse("Use a dedicated regular exported runtime directory")
    source=source.resolve()
    actual={}
    total=0
    stack=[source]
    while stack:
        folder=stack.pop()
        for p in sorted(folder.iterdir()):
            item=p.relative_to(source).as_posix()
            info=p.lstat()
            if stat.S_ISLNK(info.st_mode): refuse("Symbolic link inside runtime")
            if stat.S_ISDIR(info.st_mode):
                # Name validation without requiring a runtime file extension.
                normalize(item+'/placeholder.js')
                stack.append(p);continue
            if not stat.S_ISREG(info.st_mode): refuse("Non-regular runtime entry")
            name=normalize(item)
            if name not in expected: refuse("Unreviewed file in runtime directory; clean or explicitly review it")
            if info.st_size>MAX_TOTAL or total+info.st_size>MAX_TOTAL: refuse("Local safety size ceiling exceeded")
            # Read once; verify hash of exactly the bytes that will be archived.
            payload=p.read_bytes()
            if p.is_symlink() or len(payload)!=info.st_size or sha(payload)!=expected[name]:
                refuse("Runtime changed or hash mismatch")
            total+=len(payload);actual[name]=payload
            if len(actual)>MAX_FILES: refuse("Runtime file count outside safety limit")
    if set(actual)!=set(expected): refuse("Inventory lists a missing runtime file")
    return actual

class HTMLRefs(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.refs=[];self.suspicious=[]
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if tag in {'base','iframe','object','embed'}: self.suspicious.append(tag)
        if tag=='meta' and str(attrs.get('http-equiv','')).lower()=='refresh': self.suspicious.append('refresh')
        for attr in ('src','poster'):
            if attrs.get(attr): self.refs.append(attrs[attr])
        if tag=='link' and attrs.get('href'): self.refs.append(attrs['href'])
        if tag=='script' and attrs.get('href'): self.refs.append(attrs['href'])
        if attrs.get('srcset'):
            for part in attrs['srcset'].split(','):
                if part.strip(): self.refs.append(part.strip().split()[0])

def check_reference(base, raw, files):
    raw=raw.strip()
    if not raw or raw.startswith(('#','data:','blob:')): return
    if raw.startswith('//') or urlsplit(raw).scheme:
        refuse("External/unsupported runtime reference; use separate platform-specific authorized adapter")
    try: p=unquote(urlsplit(raw).path)
    except ValueError: refuse("Malformed runtime reference")
    if not p: return
    if p.startswith('/') or '\\' in p: refuse("Absolute/nonportable runtime asset reference")
    target=posixpath.normpath(posixpath.join(posixpath.dirname(base),p))
    if target.startswith('../') or target=='..' or target not in files: refuse("Missing or escaping statically referenced local asset")

def preflight(files):
    for name, payload in files.items():
        ext=Path(name).suffix.lower()
        if ext not in TEXT_SCAN|TEXT_EXTRA: continue
        try: content=payload.decode('utf-8')
        except UnicodeError: refuse("Non-UTF-8 textual runtime asset")
        if SECRET_CONTENT.search(content): refuse("Potential credential/private-key pattern; inspect privately")
        if ext not in TEXT_SCAN: continue
        # SVG xmlns is a namespace identifier, not a fetch; also allow standard schema URI in JSON.
        scan=content
        if name.endswith('.svg'):
            scan=re.sub(r'xmlns(?::xlink)?\s*=\s*["\x27]https?://[^"\x27]+["\x27]','',scan)
        if EXTERNAL.search(scan): refuse("External URL pattern in runtime; generic offline pack refuses it")
        ext=Path(name).suffix.lower()
        if ext in {'.html','.htm'}:
            parser=HTMLRefs();parser.feed(content)
            if parser.suspicious: refuse("Embedded external-navigation capable element requires separate review")
            for ref in parser.refs: check_reference(name,ref,files)
        if ext in {'.html','.htm','.css'}:
            for ref in CSS_URL.findall(content): check_reference(name,ref,files)
        if ext in {'.js','.mjs'}:
            for x,y in JS_IMPORT.findall(content): check_reference(name,x or y,files)
    return {'static_index_root':True,'reviewed_hashes_match':True,
            'statically_detected_external_urls':False,'dynamic_runtime_network_not_tested':True,
            'rights_and_gameplay_not_tested':True}

def make_zip(files):
    from io import BytesIO
    output=BytesIO()
    with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=False) as z:
        for name in sorted(files):
            info=zipfile.ZipInfo(name, date_time=(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
            info.create_system=3; info.external_attr=0o100644<<16
            z.writestr(info,files[name],compress_type=zipfile.ZIP_DEFLATED,compresslevel=6)
    archive=output.getvalue()
    with zipfile.ZipFile(BytesIO(archive),'r') as z:
        if z.testzip() is not None or set(z.namelist())!=set(files): refuse("ZIP integrity check failed")
        for name,payload in files.items():
            if z.read(name)!=payload: refuse("ZIP payload differs from approved bytes")
    return archive

def plan_entry(raw,entry):
    return {'schema_version':1,'platform_id':entry['id'],'platform_name':entry['name'],'portal_reference':entry['portal'],
            'source_research':raw['source_research'],'route':entry['route'],'h5_local_mode':entry['h5_local_mode'],
            'reported_limit_mb_unverified':entry['reported_limit_mb'],'official_checks_required':entry['gate'],
            'status':'NEEDS_OFFICIAL_VERIFICATION','official_access':'NOT_VERIFIED',
            'upload':'NOT_ATTEMPTED','submission':'NOT_ATTEMPTED','publication':'NOT_VERIFIED',
            'automation':'OFFLINE_ONLY','approval_boundary':'Check exact account, project, data visibility, charges, terms and owner authorization. No executable upload/login/install instructions are included.'}

def pack(args):
    raw,entry=platform_for(args.platform)
    if entry['h5_local_mode']!='candidate':
        refuse("This platform is not an offline H5 ZIP candidate; generate a plan and verify special project/handoff first")
    src=Path(args.source); mp=Path(args.inventory); out=Path(args.out)
    if not src.is_dir() or src.is_symlink(): refuse("Expected explicit exported runtime directory")
    src=src.resolve()
    if mp.resolve().is_relative_to(src) or out.resolve().is_relative_to(src) or src.is_relative_to(out.resolve()):
        refuse("Inventory and new output directory must be separate from runtime")
    if out.exists() or out.is_symlink(): refuse("Output directory already exists; refuse overwrite")
    if not out.parent.is_dir() or out.parent.is_symlink(): refuse("Output parent must already exist")
    manifest=manifest_entries(mp);files=inventory(src,manifest);qc=preflight(files);archive=make_zip(files)
    # Upstream research limit is not an official rule. Conservatively hold oversize candidate.
    if len(archive)>entry['reported_limit_mb']*1_000_000:
        refuse("ZIP exceeds unverified research size ceiling; verify current platform rule")
    report=plan_entry(raw,entry)
    report.update({'status':'LOCAL_PACKAGE_READY','artifact':'runtime.zip','bytes':len(archive),'sha256':sha(archive),'file_count':len(files),'static_checks':qc,
                   'manifest_paths_and_hashes':[{'path':name,'sha256':manifest[name]} for name in sorted(manifest)],
                   'limitation':'Local artifact only. No login, platform upload, review, publication, ad callback, legal clearance or player activity performed.'})
    out.mkdir()
    try:
        (out/'runtime.zip').write_bytes(archive)
        (out/'handoff-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    except OSError: refuse("Local output write failed; inspect the new output directory before retry")
    return report

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__,allow_abbrev=False);sub=parser.add_subparsers(dest='command',required=True)
    sub.add_parser('list',allow_abbrev=False)
    p=sub.add_parser('plan',allow_abbrev=False);p.add_argument('--platform',required=True)
    p=sub.add_parser('pack',allow_abbrev=False);p.add_argument('--platform',required=True);p.add_argument('--source',required=True);p.add_argument('--inventory',required=True);p.add_argument('--out',required=True)
    args=parser.parse_args(argv)
    try:
        if args.command=='list':
            raw,entries=registry(); result={'scope':raw['scope'],'status':'REFERENCE_ONLY','platforms':[plan_entry(raw,e) for e in entries.values()]}
        elif args.command=='plan':
            raw,entry=platform_for(args.platform);result=plan_entry(raw,entry)
        else: result=pack(args)
        print(json.dumps(result,ensure_ascii=False,indent=2));return 0
    except (Blocked,OSError,ValueError,zipfile.BadZipFile) as exc:
        # Do not echo source paths, content, credential matches, or raw platform responses.
        message=str(exc) if isinstance(exc,Blocked) else 'Local input or output could not be safely processed'
        print(json.dumps({'status':'BLOCKED','reason':message,'upload':'NOT_ATTEMPTED','publication':'NOT_VERIFIED'},ensure_ascii=False),file=sys.stderr);return 2

if __name__=='__main__': raise SystemExit(main())
