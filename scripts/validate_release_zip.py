#!/usr/bin/env python3
"""Static HTML5 release gate; gameplay, licensing, dynamic loading and SDK are unverified."""
from pathlib import Path, PurePosixPath
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
import argparse, hashlib, json, posixpath, re, zipfile
class References(HTMLParser):
    tags={"script":["src"],"link":["href"],"img":["src"],"audio":["src"],"video":["src","poster"],"source":["src"],"a":["href"],"iframe":["src"]}
    def __init__(self): super().__init__(convert_charrefs=True); self.items=[]
    def handle_starttag(self,tag,attrs):
        if tag not in self.tags:return
        a=dict(attrs)
        if tag=="link" and not set(a.get("rel","").split()) & {"stylesheet","icon","preload","prefetch","modulepreload","manifest","apple-touch-icon"}:return
        for key in self.tags[tag]:
            if a.get(key):self.items.append(a[key])
p=argparse.ArgumentParser()
p.add_argument("archive",type=Path)
p.add_argument("--max-mib",type=float,default=None,help="Optional platform archive limit")
args=p.parse_args()
issues=[];names=[]
if not args.archive.is_file():p.error("archive not found")
if args.max_mib is not None and args.archive.stat().st_size>args.max_mib*1024**2:issues.append("archive exceeds configured platform size")
try:
    with zipfile.ZipFile(args.archive) as z:
        names=z.namelist();entries=set(names)
        if len(entries)!=len(names):issues.append("duplicate archive entry names")
        if "index.html" not in entries:issues.append("root index.html missing")
        for n in names:
            q=PurePosixPath(n)
            if q.is_absolute() or ".." in q.parts or "\\" in n or re.match(r"^[A-Za-z]:",n):
                issues.append("unsafe archive member: "+n);continue
            if any(x in (".git",".env",".env.local",".ssh",".aws","__pycache__") or x.endswith((".pem",".key",".p12")) for x in q.parts):issues.append("potential private or generated source: "+n)
            if any(x in ("node_modules","test","tests") or x.startswith(("test-","test_")) for x in q.parts):issues.append("test or dependency directory in runtime archive: "+n)
        bad=z.testzip()
        if bad:issues.append("CRC failure: "+bad)
        if "index.html" in entries and z.getinfo("index.html").file_size==0:issues.append("empty root index.html")
        if not bad:
            for n in names:
                if not n.lower().endswith((".html",".htm")):continue
                ref=References()
                try: ref.feed(z.read(n).decode("utf-8",errors="replace"))
                except Exception as e:issues.append(f"HTML parse failure: {n}: {e}");continue
                for raw in ref.items:
                    try: u=urlsplit(raw.strip())
                    except ValueError: issues.append(f"malformed reference: {n}: {raw}");continue
                    if u.scheme or u.netloc or not u.path:continue
                    loc=unquote(u.path)
                    target=posixpath.normpath(loc.lstrip("/") if loc.startswith("/") else posixpath.join(posixpath.dirname(n),loc))
                    if target in ("","."):target="index.html"
                    if target==".." or target.startswith("../") or "\\" in target:
                        issues.append(f"reference leaves archive root: {n}: {raw}");continue
                    if target not in entries and target.rstrip("/")+"/index.html" not in entries:issues.append(f"missing local reference: {n}: {raw}")
except (zipfile.BadZipFile, OSError, RuntimeError) as e:issues.append(f"archive unreadable: {type(e).__name__}: {e}")
with args.archive.open("rb") as f:digest=hashlib.file_digest(f,"sha256").hexdigest()
report={"gate":"static ZIP and direct HTML references only","pass":not issues,"archive":args.archive.name,"sha256":digest,"bytes":args.archive.stat().st_size,"members":len(names),"issues":sorted(set(issues)),"not_verified":["gameplay","visual quality","asset licenses","dynamic resources","SDK and ads","player retention"]}
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(bool(issues))
