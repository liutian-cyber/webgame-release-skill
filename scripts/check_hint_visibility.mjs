// Synthetic single-target trace checker: declarations, not pixel or touch analysis.
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const must=(ok,msg)=>{if(!ok)throw Error(msg)};
const eq=(a,b)=>a.target===b.target && a.x===b.x && a.y===b.y;
const natural=n=>Number.isSafeInteger(n)&&n>=0;
export function check(trace){
  must(Array.isArray(trace)&&trace.length,'empty trace');
  let before=null, used=0, found=0, reduced=false;
  for(const [i,r] of trace.entries()){
    try {
      const {action,overlay}=r;
      must(typeof r.reduced==='boolean','invalid motion preference');
      must(natural(r.used)&&natural(r.found),'invalid counts');
      if(i===0)reduced=r.reduced;
      if(action==='hint'){must(!before,'charge only a new hint');used++}
      else if(action==='hit'){must(before,'hit needs active hint');found++}
      else if(action==='next'){/* discard the current overlay */}
      else {must(['settle','panZoom','reload','repeat','miss','reduceMotion'].includes(action)&&before,'invalid transition');}
      if(action==='reduceMotion')reduced=r.reduced;
      must(r.reduced===reduced,'unexpected motion preference');
      must(r.used===used&&r.found===found,'wrong charge or answer count');
      if(action==='hit'||action==='next'){must(overlay===null,'stale overlay');before=null;continue}
      must(overlay&&['pulse','still'].includes(overlay.phase),'missing or invalid overlay');
      if(reduced||action!=='hint')must(overlay.phase==='still','must retain static ring');
      for(const ring of [overlay.top,overlay.bottom]){
        must(ring&&typeof ring.target==='string'&&/^[a-z0-9_-]{1,40}$/.test(ring.target),'invalid target');
        must([ring.x,ring.y].every(v=>typeof v==='number'&&Number.isFinite(v)&&v>=0&&v<=1),'invalid normalized coordinate');
        must(['hollow','nonblocking','darkVisible','lightVisible'].every(k=>ring[k]===true),'visibility or input claim missing');
      }
      must(eq(overlay.top,overlay.bottom),'paired target differs');
      if(before){
        must(overlay.top.target===before.top.target,'target changed');
        if(action!=='panZoom')must(eq(overlay.top,before.top),'unexpected relocation');
      }
      before=structuredClone(overlay);
    }catch(e){throw Error('step '+(i+1)+': '+e.message)}
  }
  return trace.length;
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
  try {must(process.argv.length===3,'usage: node check_hint_visibility.mjs trace.json');
    console.log('CONSISTENT / 声明一致: '+check(JSON.parse(readFileSync(process.argv[2],'utf8')))+' steps; not real play / 不代替实玩');
  }catch(e){console.error('HOLD / 核对: '+(e.code||e.message));process.exitCode=1;}
}
