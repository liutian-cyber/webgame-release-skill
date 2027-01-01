// Offline reported-trace comparison. No renderer, input dispatch or geometry engine.
import fs from 'node:fs';
import {pathToFileURL} from 'node:url';
const sha=v=>typeof v==='string'&&/^[0-9a-f]{64}$/.test(v);
const id=v=>typeof v==='string'&&v.length>0&&v.length<=128;
const number=v=>typeof v==='number'&&Number.isFinite(v)&&v>=0;
const unit=v=>Number.isSafeInteger(v)&&v>=0;
const classes=['MISS','OCCLUDED','PROTECTED','TARGET'];
const categories=['miss','occlusion','edge','contact','path'];
const exactSet=(a,b)=>{if(a.length!==b.length)return false;const x=[...a].sort(),y=[...b].sort();return x.every((v,i)=>v===y[i])};
const nearestShape=v=>v===null||(v&&id(v.object)&&unit(v.primitive)&&number(v.distance));
const rowShape=r=>r&&id(r.id)&&sha(r.inputSha256)&&classes.includes(r.classification)&&nearestShape(r.nearest)&&(r.occluder===null||id(r.occluder))&&typeof r.accepted==='boolean'&&Array.isArray(r.affected)&&r.affected.length<=10000&&[...r.affected].every(id)&&new Set(r.affected).size===r.affected.length&&['debit','balanceBefore','balanceAfter'].every(k=>unit(r[k]))&&sha(r.stateBeforeSha256)&&sha(r.stateAfterSha256)&&r.work&&unit(r.work.primitiveTests)&&unit(r.work.broadphaseTests);
export function checkHitEquivalence(data){
 const issues=new Set(),bad=x=>issues.add(x),empty=()=>({issues:[...issues],work:null});
 if(data?.schema!==1||!number(data.distanceTolerance)||!Array.isArray(data.cases)||!data.cases.length||data.cases.length>10000||!Array.isArray(data.baseline)||!Array.isArray(data.candidate)||data.baseline.length!==data.cases.length||data.candidate.length!==data.cases.length||[...data.cases].some(c=>!c||!id(c.id)||!categories.includes(c.category)||!sha(c.inputSha256))||new Set(data.cases.map(c=>c.id)).size!==data.cases.length){bad('record-shape');return empty()}
 if(categories.some(k=>!data.cases.some(c=>c.category===k))||!data.cases.some((c,i)=>c.category==='path'&&data.cases[i+1]?.category==='path'))bad('coverage');
 const work={baseline:{primitiveTests:0,broadphaseTests:0},candidate:{primitiveTests:0,broadphaseTests:0}};
 function validOutcome(r){
  if(r.debit>r.balanceBefore||r.balanceBefore-r.debit!==r.balanceAfter)bad('invalid-outcome');
  if(!r.accepted&&(r.debit!==0||r.affected.length||r.stateAfterSha256!==r.stateBeforeSha256))bad('invalid-outcome');
  if((r.classification==='MISS')!==(r.nearest===null))bad('invalid-outcome');
  if(r.classification==='OCCLUDED'&&(!r.nearest||r.occluder!==r.nearest.object))bad('invalid-outcome');
  if(r.classification!=='OCCLUDED'&&r.occluder!==null)bad('invalid-outcome');
  if(['MISS','OCCLUDED'].includes(r.classification)&&r.affected.length)bad('invalid-outcome');
 }
 for(let i=0;i<data.cases.length;i++){
  const c=data.cases[i],a=data.baseline[i],b=data.candidate[i];
  if(!rowShape(a)||!rowShape(b)){bad('row-shape');continue}
  if(a.id!==c.id||b.id!==c.id)bad('case-order');
  if(a.inputSha256!==c.inputSha256||b.inputSha256!==c.inputSha256)bad('input-identity');
  validOutcome(a);validOutcome(b);
  const required={miss:'MISS',occlusion:'OCCLUDED',contact:'TARGET'}[c.category];
  if(required&&(a.classification!==required||b.classification!==required))bad('coverage');
  if(c.category==='path'&&i>0&&data.cases[i-1].category==='path'){
   const pa=data.baseline[i-1],pb=data.candidate[i-1];
   if(!rowShape(pa)||!rowShape(pb)||pa.stateAfterSha256!==a.stateBeforeSha256||pb.stateAfterSha256!==b.stateBeforeSha256||pa.balanceAfter!==a.balanceBefore||pb.balanceAfter!==b.balanceBefore)bad('path-continuity');
  }
  if(a.classification!==b.classification)bad('classification');
  if((a.nearest===null)!==(b.nearest===null)||a.nearest&&b.nearest&&(a.nearest.object!==b.nearest.object||a.nearest.primitive!==b.nearest.primitive||Math.abs(a.nearest.distance-b.nearest.distance)>data.distanceTolerance))bad('nearest-contact');
  if(a.occluder!==b.occluder)bad('occlusion');
  if(a.accepted!==b.accepted)bad('acceptance');
  if(!exactSet(a.affected,b.affected))bad('affected');
  if(['debit','balanceBefore','balanceAfter'].some(k=>a[k]!==b[k]))bad('resource');
  if(a.stateBeforeSha256!==b.stateBeforeSha256||a.stateAfterSha256!==b.stateAfterSha256)bad('state');
  for(const [k,r] of [['baseline',a],['candidate',b]])for(const m of ['primitiveTests','broadphaseTests']){
   work[k][m]+=r.work[m];if(!unit(work[k][m]))bad('work-overflow');
  }
 }
 return {issues:[...issues],work:issues.size?null:work};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 try{
  const name=process.argv[2];if(process.argv.length!==3||!name||fs.statSync(name).size>16*1024*1024)throw Error();
  const result=checkHitEquivalence(JSON.parse(fs.readFileSync(name,'utf8')));
  if(result.issues.length){console.log('HOLD: '+result.issues.join(', '));process.exitCode=1}
  else{console.log('REPORTED OUTCOMES MATCH — independent geometry and device review required');console.log(JSON.stringify({work:result.work,scope:'reported component counters, not elapsed time or device performance'}))}
 }catch{console.log('HOLD: record-read');process.exitCode=1}
}
