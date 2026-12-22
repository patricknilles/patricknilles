import assert from "node:assert/strict";
import worker,{tools,testAll,invoke} from "./worker.mjs";
assert.equal(testAll().passed,92);
assert.equal(new Set(tools.map(t=>t.id)).size,92);
for(const t of tools){
 const url="https://preview.example/tools/"+t.id;
 const html=await worker.fetch(new Request(url));
 assert.equal(html.status,200,t.id);
 assert.match(await html.text(),/<form method="post"/);
 const api=await worker.fetch(new Request("https://preview.example/api/preview/"+t.id,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(t.example)}));
 assert.equal(api.status,200,t.id);
 const {result}=await api.json();
 if(typeof t.expected==="number")assert.ok(Math.abs(result-t.expected)<=1e-9*Math.max(1,Math.abs(t.expected)),t.id);
 else assert.deepEqual(result,t.expected,t.id);
}
for(const [id,a] of [["gross-margin",{revenue:0,cost:2}],["discount-price",{price:1,discount_percent:110}],["json-field-extract",{text:"{}",path:["constructor"]}],["cost-per-lead",{spend:"100",leads:2}],["gross-margin",{revenue:100,cost:1,extra:2}]])assert.throws(()=>invoke(id,a),undefined,id);
const cat=await(await worker.fetch(new Request("https://preview.example/catalog.json"))).json();
assert.equal(cat.tools.length,92);
const openapi=await(await worker.fetch(new Request("https://preview.example/openapi.json"))).json();
assert.equal(Object.keys(openapi.paths).length,92);
assert.equal((await worker.fetch(new Request("https://preview.example/not-found"))).status,404);
console.log("92 calculation fixtures, 92 tool pages, 92 API routes, 5 validation cases and discovery contracts passed.");
