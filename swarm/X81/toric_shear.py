"""Unimodular changes of parameters in the localized all-Hessian shear equations.

Optimize integral powers of ell on the support, or apply supplied powers.
No restriction to a slice is made since ell is a guard.
"""
import argparse
from hashlib import sha256
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds,LinearConstraint,milp
from flint import nmod_mpoly_ctx,fmpq_mpoly_ctx
from hodograph import HERE,NAMES,context,generate
from qslib import msolve

def arrays(rows):
    return [np.array([tuple(map(int,e)) for e in f.monoms()],dtype=int) for _,_,f,_ in rows]

def optimize(rows):
    supports=arrays(rows)
    other=[0,1,2,3,4,5,7]
    es=[p[:,other] for p in supports]
    geom=[p[:,6] for p in supports]
    size=7+len(es)+1
    lo=[-12]*7+[-1000]*len(es)+[0]
    hi=[12]*7+[1000]*len(es)+[1000]
    obj=np.zeros(size)
    obj[-1]=1
    A,B=[],[]
    powers=np.zeros(7,dtype=int)
    lower=np.zeros(len(es),dtype=int)
    upper=0
    for _ in range(100):
        satisfied=True
        for i,(e,l) in enumerate(zip(es,geom)):
            v=l+e@powers
            j=v.argmin()
            if v[j]<lower[i] or not A:
                constraint=np.zeros(size)
                constraint[:7]=-e[j]
                constraint[7+i]=1
                A.append(constraint);B.append(l[j])
                satisfied=False
            total=v+e.sum(axis=1)-lower[i]
            j=total.argmax()
            if total[j]>upper:
                constraint=np.zeros(size)
                constraint[:7]=e[j]
                constraint[7+i]=-1
                constraint[-1]=-1
                A.append(constraint);B.append(-l[j]-e[j].sum())
                satisfied=False
        if satisfied:return powers.tolist(),upper
        sol=milp(obj,integrality=np.ones(size),bounds=Bounds(lo,hi),
                 constraints=LinearConstraint(np.asarray(A),-np.inf,np.asarray(B)))
        assert sol.success,sol.message
        pt=np.rint(sol.x).astype(int)
        powers,lower,upper=pt[:7],pt[7:-1],pt[-1]
    raise RuntimeError('integer support optimization did not terminate')

def transform(rows,p,powers):
    ctx=nmod_mpoly_ctx.get(tuple(NAMES),p) if p else fmpq_mpoly_ctx.get(tuple(NAMES))
    out=[]
    for n,j,f,s in rows:
        terms={}
        for e,c in f.to_dict().items():
            k=list(map(int,e))
            k[6]+=sum(a*b for a,b in zip(powers,k[:6]+k[7:]))
            terms[tuple(k)]=c
        low=min(e[6] for e in terms)
        terms={e[:6]+(e[6]-low,e[7]):c for e,c in terms.items()}
        h=ctx.from_dict(terms)
        out.append(h)
        print('shape',n,j,'terms',len(h),'degree',int(f.total_degree()),'->',int(h.total_degree()),
              'removed ell power',s+low,flush=True)
    return out

def compress(polys,p,power):
    """Use the graph E=ell^power. The standard powers of ell stay below power."""
    if power==1:return NAMES,polys
    assert power>=2
    names=NAMES+['E']
    ctx=nmod_mpoly_ctx.get(tuple(names),p) if p else fmpq_mpoly_ctx.get(tuple(names))
    out=[]
    for f in polys:
        terms={}
        for e,c in f.to_dict().items():
            m=list(e)
            top,m[6]=divmod(m[6],power)
            terms[tuple(m)+(top,)]=c
        v=ctx.from_dict(terms)
        assert len(v)==len(f)
        out.append(v)
    gens=ctx.gens()
    out.append(gens[6]**power-gens[-1])
    print('graph power',power,'degrees',[int(f.total_degree()) for f in out],flush=True)
    return names,out

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('n',type=int)
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--powers',default='opt')
    ap.add_argument('--input',action='store_true')
    ap.add_argument('--run',action='store_true')
    ap.add_argument('--exact',action='store_true')
    ap.add_argument('--threads',type=int,default=32)
    ap.add_argument('--memory',type=float,default=344)
    ap.add_argument('--timeout',type=int,default=21600)
    ap.add_argument('--weight',type=int,default=4)
    ap.add_argument('--ell-power',type=int,default=1)
    args=ap.parse_args()
    _,t,cast=context(args.prime,None)
    rows,_=generate(args.n,t,cast,verify=False)
    if args.powers=='opt':
        powers,cost=optimize(rows)
        print('optimal total degree',cost,flush=True)
    else:powers=[int(x) for x in args.powers.split(',')]
    assert len(powers)==7
    print('powers',powers,flush=True)
    names,pol=compress(transform(rows,args.prime,powers),args.prime,args.ell_power)
    if args.input or args.run:
        scratch=HERE/'scratch'
        scratch.mkdir(exist_ok=True)
        inp=scratch/f"toric_{args.n}_{args.prime}_{'_'.join(map(str,powers))}_e{args.ell_power}_w{args.weight}.in"
        gens=pol[0].context().gens()
        guard=gens[1]*gens[6]*gens[7]
        msolve.write_input(inp,pol,args.prime,variables=names,guards=[guard],guard_weight=args.weight)
        print(inp.name,'sha256',sha256(inp.read_bytes()).hexdigest(),flush=True)
        if args.run:
            la=2 if args.exact else 44
            out=inp.with_suffix(f'.l{la}.out')
            print('msolve -g 1 -l',la,'-t',args.threads,flush=True)
            res=msolve.run_msolve(inp,out,timeout=args.timeout,threads=args.threads,
                 max_rss_gb=args.memory,linalg=la,mode='g1',verbose=2,log_path=out.with_suffix('.log'))
            print(res.summary(),flush=True)
            if not res.answer.ok or (not res.answer.is_unit and not args.exact):
                print('UNFINISHED: nonunit or incomplete pass',flush=True)
                raise SystemExit(3)
            print('UNIT' if res.answer.is_unit else 'NONUNIT','modulo',args.prime,flush=True)
    print('PASS',flush=True)

if __name__=='__main__':main()
