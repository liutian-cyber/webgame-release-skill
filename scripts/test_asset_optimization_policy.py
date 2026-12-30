#!/usr/bin/env python3
"""Fictional policy examples only: decoded pixel invariants and hard-link isolation.
No production codec, browser, 3D renderer, assets, game data or permission checks.
"""
import hashlib,os,tempfile
from pathlib import Path
N=12; M=10
orig=[[(x*11,y*13,(x+y)*7,0) for x in range(N)] for y in range(M)]
# A fictional clip with semitransparent visible content. The one-pixel guard is illustrative.
clip=(4,3,7,6);guard=1
inside=lambda x,y:clip[0]-guard<=x<clip[2]+guard and clip[1]-guard<=y<clip[3]+guard
orig[4][5]=(20,40,80,127);orig[5][6]=(100,200,40,255)
norm=[[(0,0,0,0) if px[3]==0 and not inside(x,y) else px for x,px in enumerate(row)]for y,row in enumerate(orig)]
def exact(a,b):return all(a[y][x]==b[y][x] for y in range(M)for x in range(N)if inside(x,y))
def composite(a,bg=(80,90,100)):
    return [[tuple((px[c]*px[3]+bg[c]*(255-px[3])+127)//255 for c in range(3))for px in row]for row in a]
assert exact(orig,norm);assert composite(orig)==composite(norm)
bad=[row[:]for row in norm];bad[4][5]=(0,0,0,127);assert not exact(orig,bad);assert composite(orig)!=composite(bad)
bad=[row[:]for row in norm];bad[2][3]=(0,0,0,0);assert not exact(orig,bad) # even invisible guard byte is preserved by the exact contract
bad=[row[:]for row in norm];bad[0][0]=(0,0,30,255);assert exact(orig,bad) and composite(orig)!=composite(bad) # whole composite is a separate necessary check
assert (1000-250)/1000==.75 # fictional triangle reduction is arithmetic only, not FPS
with tempfile.TemporaryDirectory(prefix='fictional-inode-') as t:
    p=Path(t);a=p/'baseline.bin';b=p/'candidate.bin';c=p/'other-link.bin';a.write_bytes(b'fictional immutable master');os.link(a,b);os.link(a,c)
    sha=lambda k:hashlib.sha256(k.read_bytes()).hexdigest();old=sha(a);inode=a.stat().st_ino
    assert a.stat().st_nlink==3 and b.stat().st_ino==inode
    temp=p/'new-temp.bin';temp.write_bytes(b'fictional independent derivative');assert temp.stat().st_ino!=inode
    assert sha(a)==old and sha(b)==old # failed/precommit conversion has not touched old bytes
    new=sha(temp);os.replace(temp,b)
    assert sha(a)==sha(c)==old and a.stat().st_ino==c.stat().st_ino==inode
    assert sha(b)==new and b.stat().st_ino!=inode and not temp.exists()
print('12 fictional assertions: exact clip/guard and composite, triangle arithmetic only, immutable shared inode and atomic replacement. No actual renderer/codec/phone/release proven.')
