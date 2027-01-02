// Offline reference model for one timed ruleset; no game or storage access.
import {readFileSync} from 'node:fs';
import {isDeepStrictEqual} from 'node:util';
import {pathToFileURL} from 'node:url';

function requireValue(ok, why) { if (!ok) throw Error(why); }
function shape(o, names) {
  requireValue(o && typeof o==='object' && !Array.isArray(o) &&
    Object.keys(o).sort().join(' ')===names.split(' ').sort().join(' ') &&
    names.split(' ').every(n=>Object.hasOwn(o,n)), 'unexpected or missing field');
}
function uint(n,min=0) {
  requireValue(Number.isSafeInteger(n) && n>=min, 'invalid integer');
  return n;
}
function label(s) {
  requireValue(typeof s==='string' && /^[a-z0-9_-]{1,40}$/.test(s),'use short anonymous codes');
}
function finish(e, lane, limitMs) {
  const valid=e.outcome==='clear';
  shape(e,'kind id stage outcome'+(valid?' ms base bonus time points':''));
  label(e.id); uint(e.stage,1);
  requireValue(['clear','fail','practice'].includes(e.outcome),'unknown outcome');
  if (lane.seen.has(e.id)) {
    requireValue(isDeepStrictEqual(e,lane.seen.get(e.id)),'conflicting replay');
    return;
  }
  lane.seen.set(e.id,e);
  if (!valid) return;
  const {id,stage,points,ms}=e;
  requireValue(uint(ms)<=limitMs,'over time');
  requireValue(uint(e.time)===Math.floor((limitMs-ms)/1000),'whole seconds mismatch');
  requireValue(uint(points)===uint(uint(e.base)+uint(e.bonus)+e.time),'component sum mismatch');
  lane.clears++;
  const prev=lane.best.get(stage);
  if (!prev || points>prev.points || (points===prev.points && ms<prev.ms))
    lane.best.set(stage,{stage,id,points,ms});
}
export function check(t) {
  shape(t,'storage limitMs steps');
  const local=t.storage==='local';
  requireValue(local || t.storage==='session','invalid storage');
  uint(t.limitMs,1);
  requireValue(Array.isArray(t.steps) && t.steps.length,'empty trace');
  const lanes=new Map();
  for (const [i,s] of t.steps.entries()) {
    try {
      shape(s,'mode event ui read'); label(s.mode);
      const e=s.event;
      if (e.kind==='reload' && !local) lanes.clear();
      if (!lanes.has(s.mode)) lanes.set(s.mode,{best:new Map(),seen:new Map(),clears:0});
      const lane=lanes.get(s.mode);
      if (e.kind==='finish') finish(e,lane,t.limitMs);
      else {
        shape(e,'kind');
        requireValue(['open','reload','restart','legacy'].includes(e.kind),'unknown action');
        requireValue(e.kind!=='legacy' || i===0,'legacy must come first');
      }
      const rows=[...lane.best.values()].sort((x,y)=>x.stage-y.stage);
      const expected={rows,total:rows.reduce((n,r)=>uint(n+r.points),0),clears:lane.clears};
      requireValue(isDeepStrictEqual(expected,s.ui),'UI mismatch');
      requireValue(isDeepStrictEqual(local?expected:null,s.read),'storage mismatch');
    } catch(err) { throw Error('step '+(i+1)+': '+err.message); }
  }
  return t.steps.length;
}
if (process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) {
  try {
    requireValue(process.argv.length===3,'usage: node check_stage_bests.mjs trace.json');
    const n=check(JSON.parse(readFileSync(process.argv[2],'utf8')));
    console.log('CONSISTENT / 记录一致: '+n+' steps; not play evidence / 不代替试玩');
  } catch(err) {
    console.error('HOLD / 需核对: '+(err.code || (err instanceof SyntaxError?'invalid JSON':err.message)));
    process.exitCode=1;
  }
}
