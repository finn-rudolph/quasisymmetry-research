"""Localize an already assembled model at W!=0, without rebuilding jets."""
import argparse,json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,nmod_mpoly_ctx,nmod_mpoly
from model import constant_eliminate,span_reduce,laurent_reduce
ap=argparse.ArgumentParser();ap.add_argument('model');ap.add_argument('--tag',default='localized');args=ap.parse_args()
ts=time.time();d=json.loads(Path(args.model).read_text());p=d.get('prime',0)
lines=d.get('equations',[])
for fname in d.get('equation_files',[]):lines+=json.loads(Path(fname).read_text())
for parts in d.get('long_equations',[]):lines.append(''.join(json.loads(Path(f).read_text()) for f in parts))
names=d['variables']+['rankW','iv_rankW']
C=nmod_mpoly_ctx.get(names,p,ordering='degrevlex') if p else fmpq_mpoly_ctx.get(names,ordering='degrevlex')
poly=nmod_mpoly if p else fmpq_mpoly
eqs=[poly(e,C) for e in lines];W=poly(d['ranktwo'],C)
for j in range(len(names)-3,-1,-1):
    coeff=W.derivative(j)
    if coeff and coeff.is_constant():break
else:raise ValueError('W has no constant linear pivot')
coeff=coeff.coefficient(0);wi=len(names)-2;ii=len(names)-1;wg=C.gen(wi)
rhs=(wg-W+coeff*C.gen(j))/coeff;sub=list(C.gens());sub[j]=rhs
eqs=[e.compose(*sub) for e in eqs];X=[wg];pairs=[(wi,ii)];subs=0
print('chart',names[j],str(rhs),'terms',sum(len(e) for e in eqs),flush=True)
while True:
    eqs,X,ns=constant_eliminate(eqs,X,C,[wi,ii],(),pairs);subs+=ns
    eqs=span_reduce(eqs,C,p)
    if not ns:break
# Clear Laurent denominators by units, then remove scalar duplicate rows.
# This retains the W!=0 variety and leaves iv_rankW only in its inverse row.
clean=[];seen=set()
for e in eqs:
    if not e:continue
    deg=max(m[ii] for m in e.monoms())
    e=laurent_reduce(e*wg**deg,pairs,C)
    power=min(m[wi] for m in e.monoms())
    if power:e=e/wg**power
    e=e/e.leading_coefficient();key=str(e)
    if key not in seen:seen.add(key);clean.append(e)
eqs=clean
active=sorted(set(k for e in eqs for k,v in enumerate(e.degrees()) if v>0)|{wi,ii})
eqs.append(wg*C.gen(ii)-1)
out=dict(prime=p,source=args.model,stage=d['stage'],pars=d['pars'],fixed3=d.get('fixed3',{}),
         variables=[names[k] for k in active],ranktwo='rankW',chart_substitution={names[j]:str(rhs)},
         equations=[],equation_files=[],long_equations=[])
stem='swarm/X13/runs/'+args.tag;chunk=[];size=0
for e in eqs:
    line=str(e)
    if len(line)>1500000:
        parts=[]
        for pos in range(0,len(line),1500000):
            fn=stem+f'.long_{len(out["long_equations"])}_{len(parts)}.json';Path(fn).write_text(json.dumps(line[pos:pos+1500000]));parts.append(fn)
        out['long_equations'].append(parts);continue
    if size+len(line)>1500000:
        fn=stem+f'.eq_{len(out["equation_files"])}.json';Path(fn).write_text(json.dumps(chunk));out['equation_files'].append(fn);chunk=[];size=0
    chunk.append(line);size+=len(line)
if out['equation_files'] or out['long_equations']:
    if chunk:
        fn=stem+f'.eq_{len(out["equation_files"])}.json';Path(fn).write_text(json.dumps(chunk));out['equation_files'].append(fn)
else:out['equations']=chunk
out['stats']=dict(substitutions=subs,equations=len(eqs),active=len(active),max_degree=int(max(e.total_degree() for e in eqs)),terms=sum(len(e) for e in eqs),seconds=time.time()-ts)
Path(stem+'.json').write_text(json.dumps(out,indent=2));print(out['stats'],flush=True)
