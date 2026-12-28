#!/usr/bin/env python3
"""Original offline report of submitted UI measurements; never prints input values."""
import hashlib,json,math,re,sys
from pathlib import Path

issues=[]
review=set()
HEX=re.compile(r"#[0-9a-fA-F]{6}")
SHA=re.compile(r"[0-9a-f]{64}")
STATES={"normal","pressed","selected","disabled","loading"}

def fail(code): issues.append(code)
def obj(v,keys):
    if not isinstance(v,dict) or set(v)!=set(keys.split()):
        fail("record-shape"); return False
    return True
def note(v): return isinstance(v,str) and bool(v.strip())
def digest(v): return isinstance(v,str) and SHA.fullmatch(v) is not None
def number(v,minimum=0):
    return type(v) in (int,float) and math.isfinite(v) and v>minimum
def rgb_luma(h):
    rgb=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    rgb=[a/12.92 if a<=0.04045 else ((a+0.055)/1.055)**2.4 for a in rgb]
    return sum(a*b for a,b in zip(rgb,(.2126,.7152,.0722)))
def ratio(a,b):
    x,y=sorted((rgb_luma(a),rgb_luma(b))); return (y+.05)/(x+.05)

def check(data):
    if not obj(data,"schema direction theme_source_sha256 theme comparisons"): return
    if type(data["schema"]) is not int or data["schema"]!=1 or not note(data["direction"]) or not digest(data["theme_source_sha256"]):
        fail("contract-identity")
    th=data["theme"]
    if not obj(th,"colors spacing_css_px radius_css_px materials type_min_css_px"): return
    for k,x in th.items():
        if not isinstance(x,dict) or not x or not all(note(n) for n in x):
            fail("theme-token-map"); return
        if k=="colors" and not all(isinstance(v,str) and HEX.fullmatch(v) for v in x.values()): fail("color-token")
        elif k in {"radius_css_px","spacing_css_px","type_min_css_px"} and not all(number(v,-.00001 if k!="type_min_css_px" else 0) for v in x.values()): fail("numeric-token")
        elif k=="materials" and not all(note(v) for v in x.values()): fail("material-token")
    colors=th["colors"]; mins=th["type_min_css_px"]
    pairs=data["comparisons"]
    if not isinstance(pairs,list) or not pairs: fail("comparison-required"); return
    for c in pairs:
        if not obj(c,"scene locale viewport_css_px orientation renderer_method shared_conditions before after texts controls"): continue
        if not all(note(c[k]) for k in ("scene","locale","renderer_method","shared_conditions")): fail("matching-conditions")
        vp=c["viewport_css_px"]; ori=c["orientation"]
        if not isinstance(vp,list) or len(vp)!=2 or not all(number(n) for n in vp) or ori not in ("portrait","landscape") or (ori=="portrait" and vp[0]>vp[1]) or (ori=="landscape" and vp[0]<vp[1]): fail("viewport-orientation")
        for k in ("before","after"):
            if obj(c[k],"candidate_sha256 capture_sha256") and not all(digest(v) for v in c[k].values()): fail("capture-digest")
        if not isinstance(c["texts"],list) or not c["texts"]: fail("text-roles-required"); continue
        for t in c["texts"]:
            if not obj(t,"role size_css_px weight foreground_token background_token surface fit"): continue
            role=t["role"]; size=t["size_css_px"]; weight=t["weight"]
            if not isinstance(role,str) or role not in mins or not number(size) or not number(weight) or not number(mins[role]) or size<mins[role]: fail("type-size"); continue
            fg,bg=t["foreground_token"],t["background_token"]
            if not isinstance(fg,str) or fg not in colors or not isinstance(bg,str) or bg not in colors or t["fit"] is not True: fail("text-token-or-fit"); continue
            if t["surface"]=="complex": review.add("manual-complex-background")
            elif t["surface"]=="solid":
                if HEX.fullmatch(colors[fg]) and HEX.fullmatch(colors[bg]) and ratio(colors[fg],colors[bg])<(3 if size>=24 or (size>=18.67 and weight>=700) else 4.5): fail("text-contrast")
            else: fail("surface-kind")
        if not isinstance(c["controls"],list) or not c["controls"]: fail("control-required"); continue
        for u in c["controls"]:
            if not obj(u,"role width_css_px height_css_px safe_fit dense_exception states"): continue
            w,h=u["width_css_px"],u["height_css_px"]
            if not note(u["role"]) or not number(w) or not number(h) or u["safe_fit"] is not True: fail("control-geometry"); continue
            if min(w,h)<48:
                e=u["dense_exception"]
                if obj(e,"reason touch_capture_sha256") and note(e["reason"]) and digest(e["touch_capture_sha256"]): review.add("manual-dense-touch")
                else: fail("control-size")
            elif u["dense_exception"] is not None: fail("unexpected-size-exception")
            if not isinstance(u["states"],dict) or set(u["states"])!=STATES: fail("state-coverage"); continue
            for k,state in u["states"].items():
                if digest(state): continue
                if k=="normal" or not obj(state,"not_applicable_reason") or not note(state["not_applicable_reason"]): fail("state-evidence")
    review.add("independent-visual-and-action-review")

def main():
    try:
        raw=Path(sys.argv[1]).read_text(encoding="utf-8")
        def no_duplicates(pairs):
            result={}
            for k,v in pairs:
                if k in result: raise ValueError("duplicate")
                result[k]=v
            return result
        data=json.loads(raw,object_pairs_hook=no_duplicates,parse_constant=lambda _: (_ for _ in ()).throw(ValueError()))
        check(data)
    except (OSError,ValueError,TypeError,KeyError,IndexError,AttributeError,OverflowError):
        fail("invalid-input")
    print(json.dumps({"status":"HOLD" if issues else "MEASUREMENTS_CONSISTENT_ONLY","issue_codes":sorted(set(issues)),"manual_review":sorted(review),"release_approved":False}))
    return int(bool(issues))
if __name__=="__main__": raise SystemExit(main())
