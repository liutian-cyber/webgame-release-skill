import {test} from 'node:test';
import assert from 'node:assert/strict';
import {checkSpatialTrace} from './check_spatial_gesture_trace.mjs';
const pt=(x,y,nativeMs,inside=true)=>({x,y,nativeMs,inside});
const move=(dispatchMs,point,coalesced=[])=>({kind:'move',dispatchMs,point,coalesced});
const sample=(event,x,y,balanceAfter,accepted=true,effect=true)=>({event,x,y,balanceAfter,accepted,effect,debit:accepted?4:0});
// Entirely invented measurement units and geometry, no product/runtime trace.
const fixture=()=>({schema:1,policy:{spacing:7,gapLimitMs:90,unitCost:4,startBalance:40},events:[
 {kind:'down',dispatchMs:2,point:pt(2,3,2)},move(8,pt(7,3,8)),
 {kind:'frame',dispatchMs:40}, // display frames cannot supersede an older native vertex
 move(57,pt(7,9,16),[pt(7,9,16)]),
 move(65,pt(15,9,22)),
 {kind:'up',dispatchMs:120},{kind:'frame',dispatchMs:130},
],samples:[sample(0,2,3,36),sample(3,7,5,32),sample(4,10,9,28)]});
test('real polyline, late move and duplicate outer coalesced event',()=>assert.deepEqual(checkSpatialTrace(fixture()),[]));
test('missing a delayed vertex or chord across corner fails',()=>{let x=fixture();x.samples.splice(1,1);assert(checkSpatialTrace(x).includes('spatial-slot'));x=fixture();x.samples[1].x=6;assert(checkSpatialTrace(x).includes('spatial-slot'))});
test('timer-driven debit or repeat outer sample fails',()=>{let x=fixture();x.samples.push(sample(6,15,9,24));assert(checkSpatialTrace(x).includes('extra-or-missing-slot'))});
test('wrong cost or invented effect on rejected command fails',()=>{let x=fixture();x.samples[1].debit=8;assert(checkSpatialTrace(x).includes('unearned-resource-or-effect'));x=fixture();x.samples[0].accepted=false;assert(checkSpatialTrace(x).includes('unearned-resource-or-effect'))});
test('cancel, view change and outside events cannot continue existing stroke',()=>{for(const terminal of ['cancel','view-change','hidden','up']){let x=fixture();x.events[2].kind=terminal;x.samples=x.samples.slice(0,1);assert.deepEqual(checkSpatialTrace(x),[])}let x=fixture();x.events[1].point.inside=false;x.samples=x.samples.slice(0,1);assert.deepEqual(checkSpatialTrace(x),[])});
test('long unobserved jump starts a new anchor without cleaning imaginary path',()=>{let x=fixture();x.events=[x.events[0],move(180,pt(80,70,170)),move(190,pt(87,70,185)),{kind:'up',dispatchMs:200}];x.samples=[sample(0,2,3,36),sample(2,87,70,32)];assert.deepEqual(checkSpatialTrace(x),[])});
test('single delayed release no extra; explicit valid miss may cost without effect',()=>{let x=fixture();x.events=[x.events[0],{kind:'frame',dispatchMs:150},{kind:'up',dispatchMs:200}];x.samples=[sample(0,2,3,36,true,false)];assert.deepEqual(checkSpatialTrace(x),[])});
test('malformed arrays, invalid policy or nonmonotonic dispatch fail',()=>{let x=fixture();x.events[3].coalesced=Array(1);assert(checkSpatialTrace(x).includes('point-shape'));x=fixture();x.policy.spacing=0;assert(checkSpatialTrace(x).includes('record-shape'));x=fixture();x.events[4].dispatchMs=10;assert(checkSpatialTrace(x).includes('event-shape'))});
test('rejected sample has no effect or debit and requires a fresh stroke',()=>{let x=fixture();x.samples=[sample(0,2,3,40,false,false)];assert.deepEqual(checkSpatialTrace(x),[])});
test('old native event after newer vertex is ignored; it cannot move the anchor',()=>{let x=fixture();x.events.splice(4,0,move(60,pt(1,1,5)));x.samples[2].event=5;assert.deepEqual(checkSpatialTrace(x),[]);x.samples.splice(2,0,sample(4,1,1,28));assert(checkSpatialTrace(x).includes('spatial-slot'))});
test('equal straight path sampled sparsely or densely yields same spatial positions and costs',()=>{
 const a=fixture();a.events=[a.events[0],move(24,pt(23,3,24)),{kind:'up',dispatchMs:30}];a.samples=[sample(0,2,3,36),sample(1,9,3,32),sample(1,16,3,28),sample(1,23,3,24)];assert.deepEqual(checkSpatialTrace(a),[]);
 const b=fixture();b.events=[b.events[0],move(7,pt(6,3,7)),move(11,pt(11,3,11)),move(18,pt(17,3,18)),move(24,pt(23,3,24)),{kind:'up',dispatchMs:30}];b.samples=[sample(0,2,3,36),sample(2,9,3,32),sample(3,16,3,28),sample(4,23,3,24)];assert.deepEqual(checkSpatialTrace(b),[]);
});
test('frame-only trace is not enough to pass',()=>{let x=fixture();x.events=[{kind:'frame',dispatchMs:2}];x.samples=[];assert(checkSpatialTrace(x).includes('no-eligible-press'))});
