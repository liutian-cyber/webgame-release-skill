#!/usr/bin/env python3
"""Static HTML5 release gate. Does not verify gameplay, licenses, SDK or real retention."""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, re, zipfile
p=argparse.ArgumentParser()
p.add_argument("archive",type=Path)
p.add_argument("--max-mib",type=float,default=None,help="Optional platform archive limit")
args=p.parse_args()
issues=[]
if not args.archive.is_file():
    p.error("archive not found")
if args.max_mib is not None and args.archive.stat().st_size > args.max_mib*1024**2:
    issues.append("archive exceeds configured platform size")
with zipfile.ZipFile(args.archive) as z:
    names=z.namelist()
    if len(set(names))!=len(names):issues.append("duplicate archive entry names")
    if "index.html" not in names:issues.append("root index.html missing")
    for n in names:
        q=PurePosixPath(n)
        if q.is_absolute() or ".." in q.parts or "\\" in n or re.match(r"^[A-Za-z]:",n):
            issues.append("unsafe archive member: "+n);continue
        if any(x in (".git",".env",".env.local",".ssh",".aws","__pycache__") or x.endswith((".pem",".key",".p12")) for x in q.parts):
            issues.append("potential private or generated source: "+n)
        if any(x in ("node_modules","test","tests") or x.startswith(("test-","test_")) for x in q.parts):
            issues.append("test or dependency directory in runtime archive: "+n)
    bad=z.testzip()
    if bad:issues.append("CRC failure: "+bad)
    if "index.html" in names and z.getinfo("index.html").file_size==0:issues.append("empty root index.html")
report={"gate":"static ZIP only","pass":not issues,"archive":args.archive.name,"sha256":hashlib.file_digest(args.archive.open("rb"),"sha256").hexdigest(),"bytes":args.archive.stat().st_size,"members":len(names),"issues":issues,"not_verified":["gameplay","visual quality","asset licenses","SDK and ads","player retention"]}
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(bool(issues))
