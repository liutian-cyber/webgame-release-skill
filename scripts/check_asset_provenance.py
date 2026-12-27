import sys, json, zipfile, hashlib, stat, unicodedata

MAX_FILES, MAX_TOTAL = 2000, 200 * 1024 * 1024
RESERVED = {"con", "prn", "aux", "nul", "conin$", "conout$"} | {d + c for d in ("com", "lpt") for c in "0123456789¹²³"}

def portable(n):
    out = []
    if len(n) > 240: out.append(f"portable path too long {n!r}")
    if unicodedata.normalize("NFC", n) != n: out.append(f"non-NFC path {n!r}")
    for p in n.rstrip("/").split("/"):
        if len(p.encode("utf-8")) > 255 or any(ord(c) < 32 or c in '<>"|?*' for c in p): out.append(f"nonportable path segment {n!r}")
        if p not in (".", "..") and p.endswith((".", " ")): out.append(f"尾点或空格 {n!r}")
        if p.split(".")[0].rstrip(" ").casefold() in RESERVED: out.append(f"Windows 保留名 {n!r}")
    return out

def clashes(names):
    files = {n.casefold() for n in names if not n.endswith("/")}
    out = []
    spelled = {}
    for n in names:
        original = n.rstrip("/").split("/")
        for k in range(1, len(original)+(1 if n.endswith("/") else 0)):
            d="/".join(original[:k]); key=unicodedata.normalize("NFC", d).casefold()
            if key in spelled and spelled[key]!=d: out.append(f"directory spelling conflict {d!r}")
            spelled[key]=d
        parts = n.casefold().rstrip("/").split("/")
        # 目录成员连自身也不能是文件；文件成员只查各级父目录
        for k in range(1, len(parts) + (1 if n.endswith("/") else 0)):
            if "/".join(parts[:k]) in files: out.append(f"路径冲突（文件兼作目录） {n}")
    return out

def uniq(pairs):
    d = dict(pairs)
    if len(d) != len(pairs): raise ValueError("manifest 有重复键")
    return d

def unsafe(n):
    parts = n.rstrip("/").split("/")
    return "\\" in n or "\0" in n or ":" in n or any(p in ("", ".", "..") for p in parts)

def text(e, k):
    return isinstance(e.get(k), str) and e[k].strip() != ""

def check(zip_path, manifest_path):
    err, block, data = [], [], {}
    try:
        from pathlib import Path
        if Path(manifest_path).stat().st_size > 8*1024*1024: return "FAIL", ["manifest too large"]
        with open(manifest_path, encoding="utf-8") as f:
            entries = json.load(f, object_pairs_hook=uniq)["files"]
        with zipfile.ZipFile(zip_path) as z:
            infos = z.infolist()
            if len(infos) > MAX_FILES or sum(i.file_size for i in infos) > MAX_TOTAL:
                return "FAIL", ["ZIP 超过数量或体积上限"]
            seen = set()
            for i in infos:
                n = i.orig_filename
                if unsafe(n): err.append(f"危险路径 {n!r}")
                err += portable(n)
                if n.casefold() in seen: err.append(f"重复成员 {n}")
                seen.add(n.casefold())
                if stat.S_ISLNK(i.external_attr >> 16) or i.flag_bits & 1: err.append(f"链接或加密成员 {n}")
                elif i.is_dir():
                    if i.file_size: err.append(f"目录带数据 {n}")
                else: data[n] = z.read(i)
            err += clashes([i.orig_filename for i in infos])
        listed = [e["path"] for e in entries]
        if not data or not listed: err.append("空包或空清单")
        if len(listed) != len(set(listed)): err.append("manifest 路径重复")
        err += [f"manifest 遗漏 {p}" for p in sorted(set(data) - set(listed))]
        err += [f"ZIP 缺少 {p}" for p in sorted(set(listed) - set(data))]
        for e in entries:
            p, origin = e["path"], e.get("origin")
            if p in data and hashlib.sha256(data[p]).hexdigest() != e.get("sha256"): err.append(f"{p}: SHA256 不符")
            if origin not in ("original", "third_party"): err.append(f"{p}: origin 无效")
            need = ["source", "holder", "license"]
            if origin == "third_party": need += ["attribution", "license_file", "notice_file"]
            err += [f"{p}: 缺 {k}" for k in need if not text(e, k)]
            for k in ("license_file", "notice_file"):
                if text(e, k) and not data.get(e[k]): err.append(f"{p}: {k} 不存在或为空")
            if origin == "third_party" and text(e, "attribution") and text(e, "notice_file"):
                if e["attribution"] not in data.get(e["notice_file"], b"").decode("utf-8", "replace"):
                    err.append(f"{p}: NOTICE 未包含署名")
            if e.get("cleared") is not True or not (text(e, "reviewer") and text(e, "evidence")):
                block.append(f"{p}: 人工清权未核实")
    except Exception as x:
        return "FAIL", err + [f"无法读取: {type(x).__name__}: {x}"]
    return ("FAIL" if err else "BLOCKED" if block else "PASS"), err + block

if __name__ == "__main__":
    if len(sys.argv)!=3: print("FAIL\nUsage: python3 check_asset_provenance.py archive.zip manifest.json"); sys.exit(1)
    status, why = check(*sys.argv[1:3])
    print(status, *why, sep="\n"); sys.exit({"PASS": 0, "FAIL": 1, "BLOCKED": 2}[status])
