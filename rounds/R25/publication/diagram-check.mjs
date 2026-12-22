/* Use the stock Mermaid flowchart grammar installed with VS Code. Collect
   vertices and edges at parse time. This does not require rendering a DOM. */
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
const dir='/usr/share/code/resources/app/extensions/mermaid-markdown-features/webview-out/';
const file=(await fs.readdir(dir)).find(p=>p.startsWith('flowDiagram-'));
const mod=await import(dir+file);
const doc=await fs.readFile(process.env.HOME+'/Code/quasisymmetry-lean/PROOF.md','utf8');
const parts=doc.split('~~~mermaid\n');
assert.equal(parts.length,2);
const source=parts[1].split('~~~')[0];
const {parser,db}=mod.diagram;
const labels=new Map();
const refs=new Set();
const edges=new Map();
db.setDirection=(dir)=>assert.equal(dir.trim(),'TD');
db.addVertex=(id,label,style)=>{
    refs.add(id);
    if (!label)return;
    const text=label.text;
    assert.equal(style,'square');
    assert(text?.length);
    assert(!labels.has(id));
    labels.set(id,text);
};
db.addLink=(a,b,style)=>{
    assert.equal(style.type,'arrow_point');
    for (const x of a) for (const y of b){
        if(!edges.has(x))edges.set(x,new Set());
        assert(!edges.get(x).has(y));
        edges.get(x).add(y);
    }
};
parser.yy=parser.parser.yy=db;
assert(await parser.parse(source));
const visited=new Set(),active=new Set();
function walk(id) {
    assert(labels.has(id));
    if(visited.has(id))return;
    assert(!active.has(id),'cycle');
    active.add(id);
    if(id!=='result')assert(edges.get(id)?.size);
    for(const n of edges.get(id)??[])walk(n);
    active.delete(id);
    visited.add(id);
}
walk('band');
assert.equal(labels.get('result'),'QS.Rigidity');
assert(!edges.has('result'));
assert.deepEqual(visited,refs);
assert.deepEqual(visited,new Set(labels.keys()));
console.log('PASS: Mermaid syntax for',visited.size,'labelled nodes and',[...edges.values()].reduce((s,v)=>s+v.size,0),'arrows.');
console.log('Every node lies on a path from the surface hypotheses to QS.Rigidity. The diagram is acyclic.');
console.log('Parser and graph structure checked. No browser rendering required for this check.');
