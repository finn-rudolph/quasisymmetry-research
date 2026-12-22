/* Parse each delimited formula with locally installed KaTeX. Nothing is written to the public tree. */
const path=require('node:path');
const fs=require('node:fs');
const root=path.join(process.env.HOME,'Code','quasisymmetry-lean');
const katex=require(path.join(process.env.HOME,'Code','quasisymmetry','node_modules','katex'));
const docs=['README.md','PROOF.md',...fs.readdirSync(path.join(root,'statements')).filter(s=>s.endsWith('.md')).map(s=>'statements/'+s),'gen/README.md','gen/transverse/README.md'];
let inline=0,display=0,multiline=0,issues=0,offsets={},descs={},warnings={},bySize=[];
for (const name of docs) {
    const source=fs.readFileSync(path.join(root,name),'utf8');
    const text=source.replace(/^~~~.*$\n[^]*?^~~~$/gm,m=>m.replace(/[^\n]/g,' ')).replace(/[\x60][^\x60]*?[\x60]/g,m=>m.replace(/[^\n]/g,' '));
    let i=0;
    while ((i=text.indexOf('$', i))>=0) {
        const d=text.charAt(i+1)==='$', delim=d?'$$':'$';
        let j=text.indexOf(delim,i+delim.length);
        const line=text.slice(0,i).split('\n').length;
        if(j<0)throw new Error('dollar delimiter '+name+':'+line);
        const eq=text.slice(i+delim.length,j);
        const ref=name+':'+line;
        if(!d && eq.includes('\n'))multiline++;
        if(!d && (eq.trim()!==eq || eq.includes('\n\n'))) {
            console.log('Delimiter or empty paragraph:',ref,JSON.stringify(eq.slice(0,100)));
            issues++;
        }
        try {
            const result=katex.renderToString(eq,{displayMode:d,throwOnError:true,strict:(type,msg,tok)=>{
                warnings[type]=(warnings[type]||0)+1;
                if(!descs[type])descs[type]=[ref,msg];
                return 'ignore';
            },trust:false});
            if(d)bySize.push([Math.max(...eq.split('\\\\').map(x=>x.trim().length)),ref]);
            if(d)display++;else inline++;
        }catch(e){console.log('FAIL',ref,e.message);issues++;}
        i=j+delim.length;
    }
}
console.log('KaTeX',katex.version,docs.length,'Markdown files,',display,'displays and',inline,'inline formulas.',multiline,'inline formulas span lines.');
console.log('Diagnostic types:',JSON.stringify(warnings),JSON.stringify(descs));
console.log('Longest display rows, in source characters:',bySize.sort((a,b)=>b[0]-a[0]).slice(0,9));
console.log('Parse or delimiter errors:',issues);
process.exitCode=Number(issues>0);
