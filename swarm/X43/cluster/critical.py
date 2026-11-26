# Last updated 2026-11-26 18:44 by X43
"""Eliminate a nonzero relative tangent on the e-boundary. Four projective tangent patches."""
import argparse
from pathlib import Path
import sys
from flint import nmod_mpoly_ctx
from qslib import msolve

sys.path.insert(0,'swarm/X43/work')
from inputs import digest, make
P=65521

def build(bd,unit,j,dest,point):
    inp=msolve.parse_input(bd.read_text()); assert inp.report.ok and inp.char==P
    names=list(inp.variables)
    aff=names[:4]; assert aff[:3]==['a2','a3','sig'] and aff[3] in ('m','mp')
    tangent=['v'+str(i) for i in range(j+1,4)]
    variables=aff+tangent+['zg','h0','g0']
    ctx=nmod_mpoly_ctx.get(variables,P); X=ctx.gens(); rows=[]; deriv=[]
    for poly in inp.polys:
        if any(e[names.index('n')] for e in poly): continue
        dd={tuple(e[names.index(n)] if n in names else 0 for n in variables):int(c) for e,c in poly.items()}
        f=ctx.from_dict(dd)
        if f:
            rows.append(f)
            if not any(e[names.index('zg')] for e in poly):
                df=f.derivative(aff[j])
                for i in range(j+1,4): df+=f.derivative(aff[i])*X[variables.index('v'+str(i))]
                if df: deriv.append(df)
    if unit=='Bn': rows.append(X[3]) # new points on Bn, mp=0. No derivative of this extra restriction.
    if point: rows.extend([X[-2]-13,X[-1]-11])
    fname=dest/f'critical_{unit}_{j}{("_sample" if point else "")}.ms'
    msolve.write_input(str(fname),[f.to_dict() for f in rows+deriv],P,variables)
    print('INPUT',fname.name,digest(fname),'rows',len(rows),len(deriv),'unknowns',len(variables),flush=True)
    return fname,variables

def solve(fname,variables,args):
    run=msolve.run_msolve(str(fname),timeout=args.time,mode='g2',threads=args.threads,
                          linalg=2,elim=0 if args.sample else len(variables)-2,elim_drl=None if args.sample else 0,
                          log_path=str(fname)+'.log')
    print('RUN',run.summary(),flush=True)
    if not run.answer.ok: return False
    if run.answer.is_unit: print('PROJECTION 1',flush=True);return True
    if args.sample: print('Surprise: ramification at the selected control.');return False
    ctx=nmod_mpoly_ctx.get(['h0','g0'],P); polys=[]
    for s in run.answer.basis:
        d=msolve.parse_polynomial(s,variables)
        if any(any(e[:-2]) for e in d): continue
        polys.append(ctx.from_dict({e[-2:]:int(c) for e,c in d.items()}))
    saved=Path(str(fname)+'.projection')
    saved.write_text('\n'.join(str(f) for f in polys)+'\n')
    print('PROJECTION',len(polys),'generators',digest(saved),'degrees',[f.total_degree() for f in polys],flush=True)
    for f in polys:
        for b,k in f.factor()[1]:
            print('FACTOR',b.total_degree(),len(b),'multiplicity',k,str(b) if len(b)<=20 else '(see projection)',flush=True)
    return True

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('unit',choices=['Bs','Bn']); ap.add_argument('j',type=int,choices=range(4));ap.add_argument('dir',type=Path)
    ap.add_argument('--src',type=Path,required=True);ap.add_argument('--sample',action='store_true')
    ap.add_argument('--gen',action='store_true');ap.add_argument('--time',type=int,default=165600)
    ap.add_argument('--threads',type=int,default=16)
    a=ap.parse_args()
    assert digest(a.src)=='ea0af13d576a0cef7b3d45c76e592291fc5cec2cf07b23466c08ef03d0d45fbf'
    a.dir.mkdir(parents=True,exist_ok=True)
    # Give each command a job-private directory; hash-check the reduced boundary as well.
    make(a.src,a.dir,[a.unit],[1],True); bd=a.dir/f'{a.unit}_bd_g1.ms'
    fn,names=build(bd,a.unit,a.j,a.dir,a.sample)
    if not a.gen and not a.sample:
        hashes=dict(l.split() for l in Path('swarm/X43/cluster/criticalhashes.txt').read_text().splitlines()[2:])
        assert digest(fn)==hashes[fn.name]
    if not a.gen and not solve(fn,names,a): sys.exit(3)
