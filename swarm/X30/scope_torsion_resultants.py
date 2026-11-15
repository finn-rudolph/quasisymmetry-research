"""Bounded exact resultant probes for torsion-only all-eta augmented minors."""
import argparse,json,time
from pathlib import Path
import sympy as s
ap=argparse.ArgumentParser();ap.add_argument('--inspect',action='store_true');ap.add_argument('--pair',default='0,1');ap.add_argument('--variable',default='x',choices=['x','y']);a=ap.parse_args()
start=time.time();d=json.loads(Path('swarm/X30/runs/scope_torsion_minors.json').read_text());x,y=s.symbols('x y')
polys=[s.sympify(r['polynomial'].replace('^','**')) for r in d['minors']]
if a.inspect:
    for i,f in enumerate(polys[:7]):
        co,ff=s.factor_list(f)
        print('FACTOR',i,[(str(g) if s.count_ops(g)<10 else 'degree (%s,%s), %s terms'%(s.degree(g,x),s.degree(g,y),len(s.Poly(g,x,y).terms())),m) for g,m in ff],flush=True)
    print('elapsed',time.time()-start,flush=True)
else:
    i,j=map(int,a.pair.split(','));elim=x if a.variable=='x' else y;remaining=y if elim==x else x
    print('RESULTANT',i,j,'eliminate',elim,flush=True)
    dom=s.QQ.poly_ring(remaining)
    f=s.Poly(polys[i],elim,domain=dom);g=s.Poly(polys[j],elim,domain=dom)
    result=f.resultant(g).as_expr()
    coeff,factors=s.factor_list(result,remaining)
    print('resultant factors',[(s.degree(v,remaining),int(m)) for v,m in factors],'elapsed',time.time()-start,flush=True)
    target='swarm/X30/runs/scope_torsion_resultant_%s_%d_%d.json'%(a.variable,i,j)
    out={'eliminated':str(elim),'pairs':[i,j],'resultant':str(result),'factors':[{'polynomial':str(v),'multiplicity':int(m)} for v,m in factors],
         'content':str(coeff),'seconds':time.time()-start}
    txt=json.dumps(out,indent=2);assert len(txt)<2_000_000
    Path(target).write_text(txt)
