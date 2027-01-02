import test from 'node:test';
import assert from 'node:assert/strict';
import { check } from './check_stage_bests.mjs';

// Synthetic only. Both the UI and the storage reads are independent assertions.
const empty = {rows:[], total:0, clears:0};
const a = {stage:1,id:'a',points:13,ms:2000};
const b = {...a,id:'b',ms:1999};
const c = {...a,id:'c',stage:2,points:6,ms:2001};
const first = {rows:[a],total:13,clears:1};
const second = {rows:[b],total:13,clears:2};
const both = {rows:[b,c],total:19,clears:5};
const run = (id,patch={})=>({kind:'finish',id,stage:1,outcome:'clear',ms:2000,
  base:8,bonus:2,time:3,points:13,...patch});
const step = (event,board,mode='solo')=>({mode,event,ui:structuredClone(board),read:structuredClone(board)});
const view = kind=>({kind});
const sample = ()=>({storage:'local',limitMs:5000,steps:[
  step(view('legacy'),empty),step(run('a'),first),step(run('a'),first),
  step(view('open'),first),step(view('reload'),first),step(view('restart'),first),
  step(run('b',{ms:1999}),second),
  step(run('d',{ms:1999}),{...second,clears:3}),
  step(run('e',{base:2,points:7}),{...second,clears:4}),
  step(run('c',{stage:2,ms:2001,base:2,time:2,points:6}),both),
  step({kind:'finish',id:'f',stage:2,outcome:'fail'},both),
  step({kind:'finish',id:'g',stage:2,outcome:'practice'},both),
  step(view('open'),empty,'other'),step(view('reload'),both)
]});
const denied=()=>({storage:'session',limitMs:5000,steps:[
  step(run('a'),first),step(view('open'),first),step(view('reload'),empty)
].map(s=>({...s,read:null}))});
test('valid transitions and modes',()=>check(sample()));
test('storage denied: session only',()=>check(denied()));
test('zero points are not a missing record',()=>{
  const z=run('z',{base:0,bonus:0,ms:5000,time:0,points:0});
  check({...sample(),steps:[step(z,{rows:[{stage:1,id:'z',points:0,ms:5000}],total:0,clears:1})]});
});
for(const [label,idx,mutate] of [
 ['legacy invented',0,s=>s.ui=first],
 ['wrong sum',1,s=>s.event.points++],
 ['fractional ms',1,s=>s.event.ms+=0.1],
 ['null time',1,s=>s.event.time=null],
 ['NaN value',1,s=>s.event.base=NaN],
 ['negative elapsed',1,s=>s.event.ms=-1],
 ['negative seconds',1,s=>s.event.time=-1],
 ['string seconds',1,s=>s.event.time='3'],
 ['boolean score',1,s=>s.event.points=false],
 ['negative bonus',1,s=>s.event.bonus=-2],
 ['overflow',1,s=>s.event.base=Number.MAX_SAFE_INTEGER],
 ['repeat credited',2,s=>s.read.clears++],
 ['same id changed',2,s=>s.event.ms--],
 ['reopen credited',3,s=>s.ui.clears++],
 ['reload lost',4,s=>s.read=empty],
 ['restart credited',5,s=>s.read.clears++],
 ['faster tie lost',6,s=>s.ui.rows=[a]],
 ['equal tie overwritten',7,s=>s.read.rows[0].id='d'],
 ['lower overwrite',8,s=>s.ui.rows[0].points=7],
 ['added attempts',9,s=>s.ui.total=52],
 ['rounded time up',9,s=>s.event.time++],
 ['duplicate row',9,s=>s.ui.rows.push(c)],
 ['failure credited',10,s=>s.ui.clears++],
 ['practice points',11,s=>s.event.points=5],
 ['mixed modes',12,s=>s.ui=both],
 ['invented player',13,s=>s.ui.player='bot'],
 ['network board',13,s=>s.scope='online'],
 ['missing read',13,s=>delete s.read],
 ['unknown outcome',10,s=>s.event.outcome='timeout'],
 ['late finish',1,s=>s.event.ms=5001]
]) test(label,()=>{const t=sample();mutate(t.steps[idx]);assert.throws(()=>check(t),new RegExp('step '+(idx+1)+':'));});
test('session cannot claim durable read',()=>{const t=denied();t.steps[0].read=first;assert.throws(()=>check(t),/step 1:/);});
test('no events',()=>assert.throws(()=>check({...sample(),steps:[]})));
