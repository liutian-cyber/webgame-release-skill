import {test} from 'node:test';
import assert from 'node:assert/strict';
import {checkHitEquivalence} from './check_hit_equivalence.mjs';
const h=n=>n.toString(16).padStart(64,'0');
const fixtures=[
 ['empty','miss','MISS',null,null,false,[],0],
 ['covered','occlusion','OCCLUDED',{object:'panel',primitive:3,distance:2.5},'panel',false,[],0],
 ['boundary','edge','PROTECTED',{object:'tile',primitive:5,distance:4.25},null,true,[],2],
 ['contact','contact','TARGET',{object:'tile',primitive:6,distance:4.75},null,true,['a'],2],
 ['route-a','path','TARGET',{object:'tile',primitive:7,distance:5},null,true,['b','c'],2],
 ['route-b','path','MISS',null,null,true,[],2]
];
function sample(){
 const cases=fixtures.map(([id,category],i)=>({id,category,inputSha256:h(i+1)}));
 const rows=fixtures.map(([id,category,classification,nearest,occluder,accepted,affected,debit],i)=>({id,inputSha256:h(i+1),classification,nearest,occluder,accepted,affected,debit,balanceBefore:20,balanceAfter:20-debit,stateBeforeSha256:h(15),stateAfterSha256:accepted?h(15+i):h(15),work:{primitiveTests:30+i,broadphaseTests:2}}));
 rows[5].stateBeforeSha256=rows[4].stateAfterSha256;rows[5].balanceBefore=rows[4].balanceAfter;rows[5].balanceAfter=rows[5].balanceBefore-rows[5].debit;
 const baseline=structuredClone(rows),candidate=structuredClone(rows);
 for(const r of candidate){r.work.primitiveTests=8;r.work.broadphaseTests=7}
 return {schema:1,distanceTolerance:.00001,cases,baseline,candidate};
}
test('all required fixture categories, exact effects, and work separately',()=>{const r=checkHitEquivalence(sample());assert.deepEqual(r.issues,[]);assert(r.work.candidate.primitiveTests<r.work.baseline.primitiveTests);assert(r.work.candidate.broadphaseTests>r.work.baseline.broadphaseTests)});
test('same hit boolean with different primitive or nearest depth fails',()=>{let x=sample();x.candidate[3].nearest.primitive++;assert(checkHitEquivalence(x).issues.includes('nearest-contact'));x=sample();x.candidate[3].nearest.distance+=.01;assert(checkHitEquivalence(x).issues.includes('nearest-contact'))});
test('occlusion or protected classification cannot change despite equal apparent hit',()=>{let x=sample();x.candidate[1].occluder='different';assert(checkHitEquivalence(x).issues.includes('occlusion'));x=sample();x.candidate[2].classification='TARGET';assert(checkHitEquivalence(x).issues.includes('classification'))});
test('resource balance, affected identities, state and accept/reject must match',()=>{for(const [k,v,code] of [['debit',3,'resource'],['balanceAfter',14,'resource'],['affected',['a','b'],'affected'],['stateAfterSha256',h(99),'state'],['accepted',false,'acceptance']]){let x=sample();x.candidate[3][k]=v;assert(checkHitEquivalence(x).issues.includes(code),k)}});
test('same final count cannot hide swapped path effects',()=>{let x=sample();x.candidate[4].affected=['a','c'];assert(checkHitEquivalence(x).issues.includes('affected'))});
test('input identity and order must be frozen; insufficient fixture categories fail',()=>{let x=sample();x.candidate[2].inputSha256=h(99);assert(checkHitEquivalence(x).issues.includes('input-identity'));x=sample();[x.candidate[2],x.candidate[3]]=[x.candidate[3],x.candidate[2]];assert(checkHitEquivalence(x).issues.includes('case-order'));x=sample();x.cases=x.cases.slice(0,1);x.baseline=x.baseline.slice(0,1);x.candidate=x.candidate.slice(0,1);assert(checkHitEquivalence(x).issues.includes('coverage'))});
test('both sides agreeing on invalid rejection does not pass',()=>{let x=sample();for(const y of [x.baseline,x.candidate]){y[0].debit=2;y[0].balanceAfter=18;y[0].affected=['invisible']}assert(checkHitEquivalence(x).issues.includes('invalid-outcome'))});
test('near floating distance within declared tolerance allowed, duplicate IDs not allowed',()=>{let x=sample();x.candidate[3].nearest.distance+=.000001;assert.deepEqual(checkHitEquivalence(x).issues,[]);x=sample();x.candidate[4].affected=['b','b'];assert(checkHitEquivalence(x).issues.includes('row-shape'))});
test('empty or malformed evidence and negative work cannot pass',()=>{assert(checkHitEquivalence({}).issues.includes('record-shape'));let x=sample();x.candidate[1].work.primitiveTests=-1;assert(checkHitEquivalence(x).issues.includes('row-shape'));x=sample();x.cases[2].id=x.cases[1].id;assert(checkHitEquivalence(x).issues.includes('record-shape'))});

test('labelled fixture must demonstrate expected category and path states must join',()=>{let x=sample();for(const y of [x.baseline,x.candidate]){y[3].classification='PROTECTED'}assert(checkHitEquivalence(x).issues.includes('coverage'));x=sample();for(const y of [x.baseline,x.candidate])y[5].stateBeforeSha256=h(88);assert(checkHitEquivalence(x).issues.includes('path-continuity'))});
