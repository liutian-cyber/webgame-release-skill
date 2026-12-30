// Original fictional host and toy runtime; no production or external account data.
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import {test} from 'node:test';
const runtime=readFileSync(new URL('./classic_startup_example.js',import.meta.url),'utf8');
const key="example.owned-product.classic-startup.v1";
const run=(ctx,code)=>vm.runInContext(code,ctx);
function realm(){
 const calls={boot:0,action:0,listener:0};
 let resolve,reject;
 const pending=new Promise((yes,no)=>{resolve=yes;reject=no});
 const ctx=vm.createContext({fakeBoot(){calls.boot++;return pending},fakeAttach(){calls.listener++},fakeAction(){calls.action++}});
 return {ctx,calls,resolve,reject};
}
function get(ctx){return run(ctx,`globalThis[Symbol.for('${key}')]`)}
function load(ctx){return run(ctx,runtime)}
test('ordinary isolated classic entry initializes and attaches once after real boot',async()=>{
 const h=realm();load(h.ctx);const record=get(h.ctx);assert.equal(record.status,'starting');assert.equal(h.calls.listener,0);h.resolve();await record.promise;assert.equal(record.status,'ready');assert.equal(h.calls.boot,1);assert.equal(h.calls.listener,1);
});
test('host same-realm lexical names survive classic script evaluation',async()=>{
 const h=realm();run(h.ctx,'let localState = 123; const internalBuild = "host";');load(h.ctx);h.resolve();await get(h.ctx).promise;assert.equal(run(h.ctx,'localState + internalBuild.length'),127);
});
test('duplicate classic evaluation must not boot or install listeners again',async()=>{
 const h=realm();load(h.ctx);const a=get(h.ctx);load(h.ctx);assert.equal(get(h.ctx),a);h.resolve();await a.promise;load(h.ctx);assert.equal(h.calls.boot,1);assert.equal(h.calls.listener,1);
});
test('concurrent secondary entry shares one pending operation',async()=>{
 const h=realm();load(h.ctx);const a=get(h.ctx);const x=a.start(),y=a.start();assert.equal(x,a.promise);assert.equal(y,x);h.resolve();await x;assert.equal(h.calls.boot,1);assert.equal(h.calls.listener,1);
});
test('reentrant synchronous callback during boot shares published promise',async()=>{
 const h=realm();let captured;h.ctx.fakeBoot=()=>{captured=get(h.ctx).start();h.calls.boot++;return Promise.resolve()};load(h.ctx);const a=get(h.ctx);await a.promise;assert.equal(captured,a.promise);assert.equal(h.calls.boot,1);
});
test('boot rejection stays failed and does not install listener or auto replay',async()=>{
 const h=realm();load(h.ctx);const a=get(h.ctx);h.reject(new Error('fictional unavailable dependency'));await assert.rejects(a.promise,/unavailable/);assert.equal(a.status,'failed');load(h.ctx);assert.equal(get(h.ctx),a);assert.equal(a.start(),a.promise);assert.equal(h.calls.boot,1);assert.equal(h.calls.listener,0);
});
test('unknown or different build occupying owned key is a conflict, not overwritten',()=>{
 const h=realm();run(h.ctx,`globalThis[Symbol.for('${key}')]=Object.freeze({build:'different'});`);assert.throws(()=>load(h.ctx),/startup ownership conflict/);assert.equal(get(h.ctx).build,'different');assert.equal(h.calls.boot,0);
});
test('state action gated before readiness; natural interaction changes toy state only after boot',async()=>{
 const h=realm();load(h.ctx);const a=get(h.ctx);assert.equal(a.action(),false);assert.equal(h.calls.action,0);h.resolve();await a.promise;assert.equal(a.action(),true);assert.equal(h.calls.action,1);
});
