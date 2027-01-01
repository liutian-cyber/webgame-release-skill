// Compare declared decision traces; no game, player, learning-effect or device authentication.
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { resolve } from 'node:path';
const passive = new Set(['hover','listen','relisten','subtitle','return','inspect']);
const need=(condition,message)=>{if(!condition)throw new TypeError(message);};
const validId=x=>typeof x==='string' && x.trim().length>0;
const vector=x=>Array.isArray(x)&&x.length>0&&x.every(validId);
const same=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
export function compareFirstDecisions(data){
 need(data&&Array.isArray(data.cases)&&data.cases.length>0,'nonempty case list required');
 need(Array.isArray(data.runs)&&data.runs.length>=2,'at least two comparison runs required');
 const targets=new Map();
 for(const c of data.cases){
   need(c&&validId(c.id)&&!targets.has(c.id)&&vector(c.expected),'invalid or duplicate case');
   targets.set(c.id,c.expected);
 }
 const runIds=new Set();
 const runs=data.runs.map(r=>{
   need(r&&validId(r.id)&&!runIds.has(r.id)&&Array.isArray(r.trials),'invalid or duplicate run');
   runIds.add(r.id);
   need(r.trials.length===targets.size,'every run must include every case, including unclosed trials');
   const seen=new Set();
   const summary={id:r.id,total:targets.size,firstSubmitted:0,firstCorrect:0,firstIndependentCorrect:0,revealedBeforeFirst:0,closedCorrect:0,recovered:0,unclosed:0,closedIncorrect:0,results:[]};
   for(const t of r.trials){
     need(t&&targets.has(t.caseId)&&!seen.has(t.caseId)&&Array.isArray(t.events),'missing or duplicate trial');
     seen.add(t.caseId);
     const target=targets.get(t.caseId);
     let first=null,last=null,revealed=false,finished=false,commits=0;
     for(const e of t.events){
       need(e&&typeof e.kind==='string'&&!finished,'invalid or post-terminal event in '+t.caseId);
       if(passive.has(e.kind)){
         need(e.kind!=='return'||first===null,'return is pre-submission only; committed withdrawal requires another trace model in '+t.caseId);
         continue;
       }
       if(e.kind==='reveal'){if(first===null)revealed=true;continue;}
       if(e.kind==='commit'){
         need(vector(e.choice)&&e.choice.length===target.length,'commit must contain every ordered decision in '+t.caseId);
         last=same(e.choice,target);
         if(first===null)first=last;
         commits++;
       }else if(e.kind==='finish'){
         need(first!==null,'finish without commit in '+t.caseId);
         finished=true;
       }else throw new TypeError('unknown event kind: '+e.kind);
     }
     const independent=first===true&&!revealed;
     const closedCorrect=finished&&last===true;
     const recovered=closedCorrect&&first===false;
     summary.firstSubmitted+=Number(first!==null);
     summary.firstCorrect+=Number(first===true);
     summary.firstIndependentCorrect+=Number(independent);
     summary.revealedBeforeFirst+=Number(revealed);
     summary.closedCorrect+=Number(closedCorrect);
     summary.recovered+=Number(recovered);
     summary.unclosed+=Number(!finished);
     summary.closedIncorrect+=Number(finished&&!last);
     summary.results.push({caseId:t.caseId,commits,firstCorrect:first,revealedBeforeFirst:revealed,independent,closedCorrect,recovered,finished});
   }
   return summary;
 });
 return {scope:'declared trace comparison only; not a human or learning assessment',runs};
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 try{
  need(process.argv.length===3,'Usage: node check_first_decision.mjs trace.json');
  console.log(JSON.stringify(compareFirstDecisions(JSON.parse(readFileSync(process.argv[2],'utf8'))),null,2));
 }catch(e){console.error(e.message);process.exitCode=1;}
}
