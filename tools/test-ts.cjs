const {test}=require('node:test'), assert=require('node:assert/strict'), fs=require('node:fs'), os=require('node:os'), path=require('node:path'); const {analyze}=require('./impact-ts.cjs');
function fixture(t,files){const r=fs.mkdtempSync(path.join(os.tmpdir(),'idef-'));t.after(()=>fs.rmSync(r,{recursive:true,force:true}));for(const [f,s] of Object.entries(files)){fs.mkdirSync(path.dirname(path.join(r,f)),{recursive:true});fs.writeFileSync(path.join(r,f),s);}return r;}
test('transitive and unrelated',t=>{const r=fixture(t,{'a.ts':'export const a=1','b.ts':'import {a} from "./a"','c.ts':'export * from "./b"','z.ts':'export const z=0'});assert.deepEqual(analyze(r,'a.ts').affected,['b.ts','c.ts']);});
test('alias',t=>{const r=fixture(t,{'tsconfig.json':'{"compilerOptions":{"baseUrl":".","paths":{"@/*":["src/*"]}}}','src/a.ts':'export const a=1','b.ts':'import {a} from "@/a"'});assert.deepEqual(analyze(r,'src/a.ts').affected,['b.ts']);});
test('cycle',t=>{const r=fixture(t,{'a.ts':'import "./b"','b.ts':'import "./a"'});assert.deepEqual(analyze(r,'a.ts').affected,['b.ts']);});
test('dynamic warning and literal',t=>{const r=fixture(t,{'a.ts':'export {}','b.ts':'import("./a"); import(name)'});const x=analyze(r,'a.ts');assert.deepEqual(x.affected,['b.ts']);assert.ok(x.warnings.some(w=>w.includes('nonliteral')));});
test('map budget',t=>{const r=fixture(t,{'a.ts':'export const a=1','b.ts':'import "./a"'});const x=analyze(r,'a.ts',1);assert.equal(x.omitted,1);assert.deepEqual(x.map[0].symbols,['a']);});
test('no execution',t=>{const r=fixture(t,{'a.ts':'throw Error("never execute")'});assert.equal(analyze(r,'a.ts').target,'a.ts');});
test('unknown target',t=>{const r=fixture(t,{'a.ts':''});assert.throws(()=>analyze(r,'b.ts'));});
test('unresolved warning',t=>{const r=fixture(t,{'a.ts':'import "./missing"'});assert.ok(analyze(r,'a.ts').warnings.some(w=>w.includes('unresolved')));});
