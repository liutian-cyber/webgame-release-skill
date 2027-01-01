// Offline consistency gate. It validates records, not pixels, rights or remote services.
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
const hash=x=>typeof x==='string'&&/^[0-9a-f]{64}$/.test(x);
const str=x=>typeof x==='string'&&x.trim().length>0;
const obj=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
const list=x=>Array.isArray(x)&&x.length>0;
const unique=x=>list(x)&&x.every(str)&&new Set(x).size===x.length;
const sameSet=(a,b)=>unique(a)&&unique(b)&&a.length===b.length&&a.every(k=>b.includes(k));
export function check(x){
 const errors=[];
 const must=(ok,msg)=>{if(!ok)errors.push(msg)};
 if(!obj(x))return {ok:false,errors:['invalid record']};
 must(str(x.project)&&hash(x.revision),'project and immutable game revision');
 must(['observed-browser','observed-device'].includes(x.validation),'actual play evidence declared');
 const art=x.art??{};
 must(['photographed','generated-realistic','original-illustrated'].includes(art.source)&&art.claim===art.source&&art.rightsVerified===true&&art.attributionPreserved===true,'art provenance, rights and complete attribution');
 if(x.kind==='difference'){
  const d=x.difference??{};
  must(d.expectedScenes===27&&unique(d.sceneIds)&&d.sceneIds.length===27,'frozen 27-scene profile roster');
  const scenes=Array.isArray(d.scenes)?d.scenes:[];
  must(scenes.every(obj)&&sameSet(d.sceneIds,scenes.map(s=>s?.id)),'all scene IDs exactly once');
  for(const s of scenes){
   must(obj(s)&&s.base===5&&s.extra===3&&s.visibleChanges===8&&s.independentTargets===8&&s.aligned===true&&s.nonTargetEqual===true&&s.played===true,'scene local 5+3, alignment, non-target equality and play: '+(s?.id??'?'));
  }
  must(d.oldSaveVerified===true,'old progress readback');
 }else if(x.kind==='shooter'){
  const s=x.shooter??{};
  must(sameSet(s.factions,s.reviewedFactions)&&s.realistic===true,'all frozen factions reviewed in motion');
  for(const k of ['expiryRestores','bossDefeated','settlement','longFrameRecorded'])must(s[k]===true,k);
  must(Number.isFinite(s.pauseThresholdBefore)&&s.pauseThresholdBefore>0&&s.pauseThresholdBefore===s.pauseThresholdAfter,'unchanged pause threshold');
 }else must(false,'unsupported profile');
 for(const channel of ['skill','x']){
  const s=x[channel]??{};
  must(str(s.id)&&s.revision===x.revision&&s.authorized===true&&s.status==='verified'&&str(s.receipt)&&hash(s.artifact)&&s.readback===s.artifact,'authorized exact artifact readback: '+channel);
 }
 must(x.skill?.id!==x.x?.id&&x.skill?.receipt!==x.x?.receipt,'distinct destination identities and receipts');
 must(list(x.segments)&&x.segments.every(s=>obj(s)&&s.project===x.project&&s.revision===x.revision&&s.imageRevision===x.revision&&str(s.imageRef)&&str(s.observedAction)),'each segment has matching actual image and action');
 must(Array.isArray(x.segments)&&unique(x.segments.map(s=>s?.postId))&&unique(x.segments.map(s=>s?.postReceipt))&&x.segments.every((s,i)=>s?.segment===i+1&&s.verified===true),'all thread positions independently verified once');
 return {ok:errors.length===0,errors};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 try{
  if(process.argv.length!==3)throw Error('Usage: node scripts/check_change_receipts.mjs record.json');
  const result=check(JSON.parse(readFileSync(process.argv[2],'utf8')));
  console.log(JSON.stringify(result,null,2));process.exitCode=result.ok?0:1;
 }catch(e){console.error(e.message);process.exitCode=2;}
}
