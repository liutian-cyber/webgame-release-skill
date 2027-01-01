import test from 'node:test';
import assert from 'node:assert/strict';
import {check} from './check_change_receipts.mjs';
const H='a'.repeat(64),J='b'.repeat(64);
const status=(id,rev=H)=>({id,revision:rev,artifact: id==='skill' ? J : H,status:'verified',authorized:true,receipt:'receipt-'+id,readback:id==='skill' ? J : H});
const base=()=>({project:'example-sky',revision:H,kind:'shooter',validation:'observed-browser',
  art:{source:'generated-realistic',claim:'generated-realistic',rightsVerified:true,attributionPreserved:true},
  shooter:{factions:['ally','enemy'], reviewedFactions:['ally','enemy'],realistic:true,expiryRestores:true,bossDefeated:true,settlement:true,pauseThresholdBefore:150,pauseThresholdAfter:150,longFrameRecorded:true},
  skill:status('skill'),x:status('x'),segments:[{project:'example-sky',revision:H,imageRevision:H,imageRef:'frame-1',observedAction:'boss',postId:'post-1',postReceipt:'post-r1',segment:1,verified:true}]});
const diffs=()=>({project:'example-pairs',revision:H,kind:'difference',validation:'observed-browser',
  art:{source:'generated-realistic',claim:'generated-realistic',rightsVerified:true,attributionPreserved:true},
  difference:{expectedScenes:27,sceneIds:Array.from({length:27},(_,i)=>'s'+i),scenes:Array.from({length:27},(_,i)=>({id:'s'+i,base:5,extra:3,aligned:true,nonTargetEqual:true,visibleChanges:8,independentTargets:8,played:true})),oldSaveVerified:true},
  skill:status('skill'),x:status('x'),segments:[{project:'example-pairs',revision:H,imageRevision:H,imageRef:'frame-2',observedAction:'scene',postId:'post-2',postReceipt:'post-r2',segment:1,verified:true}]});
const reject=(o)=>assert.equal(check(o).ok,false);
test('valid shooter report',()=>assert.equal(check(base()).ok,true));
test('valid complete difference report',()=>assert.equal(check(diffs()).ok,true));
test('AI realism is not photography',()=>{const x=base();x.art.claim='photographed';reject(x)});
test('26/27 scenes not enough',()=>{const x=diffs();x.difference.scenes.pop();reject(x)});
test('duplicate scene cannot substitute for missing scene',()=>{const x=diffs();x.difference.scenes[26].id='s0';reject(x)});
test('global repaint fails',()=>{const x=diffs();x.difference.scenes[0].nonTargetEqual=false;reject(x)});
test('changed count or overlapping spots fail',()=>{const x=diffs();x.difference.scenes[0].independentTargets=7;reject(x)});
test('old save and attribution are independent',()=>{const x=diffs();x.difference.oldSaveVerified=false;reject(x);const y=diffs();y.art.attributionPreserved=false;reject(y)});
test('one unreviewed faction fails',()=>{const x=base();x.shooter.reviewedFactions.pop();reject(x)});
test('expiry and boss settlement separate',()=>{for(const k of ['expiryRestores','bossDefeated','settlement']){const x=base();x.shooter[k]=false;reject(x)}});
test('raised pause threshold does not fix long frame',()=>{const x=base();x.shooter.pauseThresholdAfter=200;reject(x)});
test('unknown publication result and wrong-version readback fail',()=>{const x=base();x.skill.status='timeout';reject(x);const y=base();y.x.readback=J;reject(y)});
test('no authorization or receipt means not synchronized',()=>{const x=base();x.x.authorized=false;reject(x);const y=base();y.skill.receipt='';reject(y)});
test('each X segment has same project and version of actual image evidence',()=>{const x=base();x.segments.push({...x.segments[0],project:'other'});reject(x);const y=base();y.segments[0].imageRevision=J;reject(y);const z=base();z.segments[0].imageRef='';reject(z)});
test('synthetic fixture not actual acceptance',()=>{const x=base();x.validation='synthetic';reject(x)});
test('reused operation id receipt not proof of both destinations',()=>{const x=base();x.x={...x.skill};reject(x)});
test('malformed or empty report fails safely',()=>{for(const x of [null,{},[],{...base(),segments:[]}])reject(x)});
test('sync identity binds project revision independently of each artifact hash',()=>{const x=base();x.skill.revision=J;reject(x)});
test('scene roster must match declared count and thresholds not self-reduced',()=>{const x=diffs();x.difference.expectedScenes=26;x.difference.scenes.pop();x.difference.sceneIds.pop();reject(x);const y=diffs();y.difference.scenes[0].base=4;reject(y)});
test('separate first/last actual action and long-frame observation cannot be omitted',()=>{const x=base();delete x.shooter.longFrameRecorded;reject(x);const y=base();y.segments[0].observedAction='';reject(y)});

test('partially verified thread is not synchronized',()=>{const x=base();x.segments.push({...x.segments[0],segment:2,postId:'post-2',postReceipt:'post-r2',verified:false});reject(x)});
test('same thread position or post cannot be counted twice',()=>{const x=base();x.segments.push({...x.segments[0],segment:2});reject(x);const y=base();y.segments.push({...y.segments[0],postId:'another',postReceipt:'another'});reject(y)});
