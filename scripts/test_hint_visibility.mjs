import test from 'node:test';
import assert from 'node:assert/strict';
import {check} from './check_hint_visibility.mjs';
const ring=(x=.2,y=.6)=>({target:'a',x,y,hollow:true,nonblocking:true,darkVisible:true,lightVisible:true});
const paired=(phase='still',x=.2,y=.6)=>({phase,top:ring(x,y),bottom:ring(x,y)});
const row=(action,overlay,used=1,found=0,reduced=false)=>({action,overlay,used,found,reduced});
const sample=()=>[
 row('hint',paired('pulse')),
 row('settle',paired()),
 row('panZoom',paired('still',.4,.5)),
 row('reload',paired('still',.4,.5)),
 row('repeat',paired('still',.4,.5)),
 row('miss',paired('still',.4,.5)),
 row('reduceMotion',paired('still',.4,.5),1,0,true),
 row('hit',null,1,1,true),
 row('next',null,1,1,true)
];
test('normal sequence',()=>check(sample()));
test('reduced motion from start',()=>check([row('hint',paired(),1,0,true),row('hit',null,1,1,true)]));
for(const [name,i,change] of [
 ['wrong target',0,r=>r.overlay.bottom.target='b'],
 ['mismatch position',2,r=>r.overlay.top.x=.2],
 ['out of bounds',0,r=>r.overlay.bottom.x=2],
 ['null coordinate',0,r=>r.overlay.bottom.y=null],
 ['hollow false',0,r=>r.overlay.top.hollow=false],
 ['blocking',0,r=>r.overlay.bottom.nonblocking=false],
 ['dark invisible',0,r=>r.overlay.top.darkVisible=false],
 ['light invisible',0,r=>r.overlay.top.lightVisible=false],
 ['fake boolean',0,r=>r.overlay.top.lightVisible='yes'],
 ['settle vanished',1,r=>r.overlay=null],
 ['settle pulsing',1,r=>r.overlay.phase='pulse'],
 ['pan charge',2,r=>r.used++],
 ['reload charge',3,r=>r.used++],
 ['repeat charge',4,r=>r.used++],
 ['miss clears',5,r=>r.overlay=null],
 ['auto answer',0,r=>r.found++],
 ['motion pulsing',6,r=>r.overlay.phase='pulse'],
 ['hit persists',7,r=>r.overlay=paired()],
 ['next persists',8,r=>r.overlay=paired()],
 ['hit not found',7,r=>r.found=0],
 ['null count',1,r=>r.used=null],
 ['reload target changed',3,r=>{r.overlay.top.target=r.overlay.bottom.target='b'}],
 ['reload relocated',3,r=>{r.overlay.top.x=r.overlay.bottom.x=.6}]
])test(name,()=>{const t=sample();change(t[i]);assert.throws(()=>check(t),new RegExp('step '+(i+1)+':'));});
test('empty',()=>assert.throws(()=>check([])));
