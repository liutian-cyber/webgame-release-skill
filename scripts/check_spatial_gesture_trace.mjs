// Offline structure-and-arithmetic checker for *distance-driven* gesture fixtures.
// It does not dispatch input, perform hit tests, or verify a real player/device.
import fs from 'node:fs';
import {pathToFileURL} from 'node:url';
const finite=v=>typeof v==='number'&&Number.isFinite(v);
const integer=v=>Number.isSafeInteger(v)&&v>=0;
const vertex=v=>v&&finite(v.x)&&finite(v.y)&&finite(v.nativeMs)&&v.nativeMs>=0&&typeof v.inside==='boolean';
const same=(a,b)=>a.x===b.x&&a.y===b.y&&a.nativeMs===b.nativeMs&&a.inside===b.inside;
export function checkSpatialTrace(record){
 const issues=new Set(),bad=code=>issues.add(code);
 const p=record?.policy,events=record?.events,samples=record?.samples;
 if(record?.schema!==1||!p||!finite(p.spacing)||p.spacing<=0||!finite(p.gapLimitMs)||p.gapLimitMs<=0||!integer(p.unitCost)||!p.unitCost||!integer(p.startBalance)||!Array.isArray(events)||!events.length||!Array.isArray(samples)||events.length>10000||samples.length>100000)return ['record-shape'];
 const tolerance=p.spacing*1e-7; // arithmetic comparison only, not a gameplay tolerance
 let stroke=null,balance=p.startBalance,cursor=0,dispatch=-1,presses=0;
 function expected(event,x,y){
  const s=samples[cursor++];
  if(!s||s.event!==event||!finite(s.x)||!finite(s.y)||Math.hypot(s.x-x,s.y-y)>tolerance){bad('spatial-slot');return false}
  if(typeof s.accepted!=='boolean'||typeof s.effect!=='boolean'||!integer(s.debit)||!integer(s.balanceAfter)){bad('sample-shape');return false}
  const debit=s.accepted?p.unitCost:0;
  if(s.debit!==debit||debit>balance||(!s.accepted&&s.effect))bad('unearned-resource-or-effect');
  balance-=debit;if(balance!==s.balanceAfter)bad('balance');
  return s.accepted;
 }
 function walk(v,event){
  if(!stroke)return;
  if(v.nativeMs<stroke.last.nativeMs)return; // stale vertex cannot change a newer real path
  if(!v.inside){stroke=null;return}
  const a=stroke.last,dx=v.x-a.x,dy=v.y-a.y,len=Math.hypot(dx,dy);
  if(!finite(len)||len/p.spacing>10000){bad('unbounded-segment');stroke=null;return}
  if(v.nativeMs-a.nativeMs>p.gapLimitMs&&len>p.spacing){stroke={last:v,residual:0};return}
  let done=0,rest=stroke.residual;
  while(stroke&&len-done+rest>=p.spacing-tolerance){
   const need=Math.max(0,p.spacing-rest);done=Math.min(len,done+need);const t=len===0?0:done/len;
   if(!expected(event,a.x+dx*t,a.y+dy*t)){stroke=null;return}
   rest=0;if(len-done<tolerance)break;
  }
  if(stroke){stroke.last=v;stroke.residual=Math.max(0,rest+len-done)}
 }
 for(let i=0;i<events.length;i++){
  const e=events[i];
  if(!e||!finite(e.dispatchMs)||e.dispatchMs<0||e.dispatchMs<dispatch||!['down','move','frame','up','cancel','view-change','hidden'].includes(e.kind)){bad('event-shape');return [...issues]}
  dispatch=e.dispatchMs;
  if(e.kind==='down'){
   if(!vertex(e.point)||e.point.nativeMs>dispatch+1e-6){bad('point-shape');return [...issues]}
   if(stroke||!e.point.inside)continue;
   presses++;stroke={last:e.point,residual:0};if(!expected(i,e.point.x,e.point.y))stroke=null;
  }else if(e.kind==='move'){
   if(!vertex(e.point)||e.point.nativeMs>dispatch+1e-6||!Array.isArray(e.coalesced)||e.coalesced.length>1000||[...e.coalesced].some(v=>!vertex(v)||v.nativeMs>e.point.nativeMs)){bad('point-shape');return [...issues]}
   const vertices=[...e.coalesced];if(!vertices.length||!same(vertices.at(-1),e.point))vertices.push(e.point);
   for(const v of vertices)walk(v,i);
  }else if(e.kind!=='frame')stroke=null; // display scheduling cannot create input vertices
 }
 if(!presses)bad('no-eligible-press');
 if(cursor!==samples.length)bad('extra-or-missing-slot');
 return [...issues];
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 try{
  const input=process.argv[2];if(process.argv.length!==3||!input||fs.statSync(input).size>8*1024*1024)throw Error();
  const issues=checkSpatialTrace(JSON.parse(fs.readFileSync(input,'utf8')));
  console.log(issues.length?'HOLD: '+issues.join(', '):'TRACE CONSISTENT — independent input, geometry and device review required');
  process.exitCode=issues.length?1:0;
 }catch{console.log('HOLD: record-read');process.exitCode=1}
}
