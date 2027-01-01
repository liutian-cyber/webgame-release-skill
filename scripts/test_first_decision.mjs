import test from 'node:test';
import assert from 'node:assert/strict';
import { compareFirstDecisions } from './check_first_decision.mjs';

const commit = (...choice) => ({kind:'commit', choice});
const finish = {kind:'finish'};
const cases = [{id:'a',expected:['clock','high']},{id:'b',expected:['flag','low']},{id:'c',expected:['clock','low']}];
const build=()=>({cases:structuredClone(cases),runs:[
  {id:'fixed', trials:[
    {caseId:'a',events:[commit('clock','high'),finish]},
    {caseId:'b',events:[commit('clock','high'),commit('flag','low'),finish]},
    {caseId:'c',events:[commit('clock','high'),commit('clock','low'),finish]}]},
  {id:'clue',trials:cases.map(c=>({caseId:c.id,events:[{kind:'relisten'},commit(...c.expected),finish]}))}]});
const edit=(i,j,events)=>{let x=build(); x.runs[i].trials[j].events=events;return x;};
test('equal closure masks first-choice gap',()=>{
 const [a,b]=compareFirstDecisions(build()).runs;
 assert.deepEqual([a.total,a.firstSubmitted,a.firstCorrect,a.firstIndependentCorrect,a.closedCorrect,a.recovered],[3,3,1,1,3,2]);
 assert.deepEqual([b.firstIndependentCorrect,b.closedCorrect,b.recovered],[3,3,0]);
});
test('passive and non-revealing help is not commitment',()=>{
 const events=['hover','listen','relisten','subtitle','return','inspect'].map(kind=>({kind}));
 const [a]=compareFirstDecisions(edit(0,0,[...events,commit('clock','high'),finish])).runs;
 assert.equal(a.firstIndependentCorrect,1);assert.equal(a.firstSubmitted,3);
});
test('guided answer is not independent',()=>{
 const [a]=compareFirstDecisions(edit(0,0,[{kind:'reveal'},commit('clock','high'),finish])).runs;
 assert.equal(a.firstCorrect,1);assert.equal(a.firstIndependentCorrect,0);assert.equal(a.revealedBeforeFirst,1);assert.equal(a.closedCorrect,3);
});
test('later help cannot retroactively alter first decision',()=>{
 const [a]=compareFirstDecisions(edit(0,0,[commit('clock','high'),{kind:'reveal'},finish])).runs;
 assert.equal(a.firstIndependentCorrect,1);
});
test('no commit and unfinished trials stay in denominator',()=>{
 const [a]=compareFirstDecisions(edit(0,0,[{kind:'hover'},{kind:'relisten'}])).runs;
 assert.equal(a.total,3);assert.equal(a.firstSubmitted,2);assert.equal(a.closedCorrect,2);assert.equal(a.unclosed,1);
});
test('correct but no finish is not closure',()=>{
 const [a]=compareFirstDecisions(edit(0,0,[commit('clock','high')])).runs;
 assert.equal(a.firstIndependentCorrect,1); assert.equal(a.closedCorrect,2);
});
test('latest wrong decision cannot count as correct closure',()=>{
 const [a]=compareFirstDecisions(edit(0,0,[commit('clock','high'),commit('flag','high'),finish])).runs;
 assert.equal(a.firstCorrect,1);assert.equal(a.closedCorrect,2);
});
test('joint choice is atomic, rejects incomplete or typed-wrong values',()=>{
 assert.throws(()=>compareFirstDecisions(edit(0,0,[commit('clock'),finish])));
 assert.throws(()=>compareFirstDecisions(edit(0,0,[commit('clock',null),finish])));
});
test('unknown action or post-terminal events fail closed',()=>{
 assert.throws(()=>compareFirstDecisions(edit(0,0,[{kind:'magic'},finish])));
 assert.throws(()=>compareFirstDecisions(edit(0,0,[commit('clock','high'),finish,commit('clock','high')])));
 assert.throws(()=>compareFirstDecisions(edit(0,0,[finish])));
});
test('comparison requires same unique complete case set',()=>{
 for(const alter of [x=>x.runs[0].trials.pop(),x=>x.runs[1].trials[1].caseId='a',x=>x.cases[1].id='a',x=>x.runs[1].id='fixed',x=>x.runs.pop(),x=>x.cases=[]]){
  let x=build();alter(x);assert.throws(()=>compareFirstDecisions(x));
 }
});
test('revealed without any submission counts in aggregate and case report',()=>{
 const a=compareFirstDecisions(edit(0,0,[{kind:'reveal'}])).runs[0];
 assert.equal(a.firstSubmitted,2);
 assert.equal(a.revealedBeforeFirst,1);
 assert.equal(a.results.find(r=>r.caseId==='a').revealedBeforeFirst,true);
 assert.equal(a.unclosed,1);
});
test('withdrawal and independently committed slots are outside atomic trace contract',()=>{
 assert.throws(()=>compareFirstDecisions(edit(0,0,[commit('clock','high'),{kind:'withdraw'},finish])));
 assert.throws(()=>compareFirstDecisions(edit(0,0,[{kind:'commit-slot',choice:['clock']},finish])));
});
test('return is pre-submission only; it cannot erase a committed decision',()=>{
 assert.throws(()=>compareFirstDecisions(edit(0,0,[commit('clock','high'),{kind:'return'},finish])));
 const a=compareFirstDecisions(edit(0,0,[{kind:'return'},commit('clock','high'),finish])).runs[0];
 assert.equal(a.firstIndependentCorrect,1);
});
