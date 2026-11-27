# Last updated 2026-11-27 06:11 by X43
"""Test flatness of the new Bn locus at the graph pivots through projective lengths."""
import sys
from collections import defaultdict
from pathlib import Path

from flint import nmod_mpoly, nmod_mpoly_ctx, nmod_poly
from qslib import msolve, singular
from inputs import digest

p=65521
src,graph,dest=map(Path,sys.argv[1:4])
dest.mkdir(exist_ok=True,parents=True)
data=msolve.parse_input(src.read_text()); assert data.report.ok and data.char==p
names=[v for v in data.variables if v!='h0']+['h0']
keys=[data.variables.index(v) for v in names]
rows=[{tuple(e[i] for i in keys):c for e,c in row.items()} for row in data.polys]
inp=dest/'Bn_projective.ms';msolve.write_input(str(inp),rows,p,names)
run=msolve.run_msolve(str(inp),timeout=90,threads=2,mode='g2',linalg=2,elim=5,elim_drl=0)
print('PROJECTIVE',digest(inp),run.summary(),flush=True)
if not run.answer.ok:
    sys.exit(3)

def coefficient(values):
    return nmod_poly([values.get(i,0) for i in range(max(values,default=0)+1)],p)

piv=nmod_poly([1],p)
ring=nmod_mpoly_ctx.get(names,p)
for f in graph.read_text().strip().split(','):
    terms=nmod_mpoly(f,ctx=ring).to_dict()
    jet_positions=[names.index(v) for v in ('a2','a3','sig','zg')]
    active=[j for j in jet_positions if any(e[j] for e in terms)]
    if not active:
        continue
    j,=active
    assert all(e[j]<=1 and (not e[j] or sum(e[:-1])==1) for e in terms)
    piv*=coefficient({e[-1]:c for e,c in terms.items() if e[j]})
projective=[]
for row in run.answer.basis:
    terms=msolve.parse_polynomial(row,names)
    degree=max(sum(e[:-1]) for e in terms)
    by=defaultdict(dict)
    for e,c in terms.items():
        by[e[:-1]+(degree-sum(e[:-1]),)][e[-1]]=int(c)
    projective.append({e:coefficient(co) for e,co in by.items()})
homogeneous=names[:-1]+['W']
for f,_ in piv.factor()[1]:
    if f.degree()==1 and f[0]==0:
        continue
    extension=f.degree()>1
    if extension:
        field=f'({p},t)'
        minpoly=f'minpoly={str(f).replace("x","t")};'
    else:
        field=str(p)
        minpoly=''
        value=-int(f[0])*pow(int(f[1]),-1,p)%p
    forms=[]
    for row in projective:
        terms=[]
        for ex,co in row.items():
            c=co%f if extension else int(co(value))
            if c:
                coeff=str(c).replace('x','t') if extension else str(c)
                terms.append(f'({coeff})'+''.join(f'*{v}^{k}' for v,k in zip(homogeneous,ex) if k))
        forms.append('+'.join(terms) or '0')
    code=f'ring r={field},({",".join(homogeneous)}),dp;{minpoly}'
    code+=f'ideal I={",".join(forms)};ideal G=std(I);'
    code+='print("DIM "+string(dim(G)));print("LENGTH "+string(mult(G)));'
    r=singular.run(code,timeout=35,max_rss_gb=1.4)
    print('FIBRE',str(f),r.ok,r.reason,round(r.seconds,2),
          [v for v in r.output.splitlines() if v.startswith(('DIM ','LENGTH '))],flush=True)
    if not r.ok:
        print(r.output[-350:])
        sys.exit(3)
