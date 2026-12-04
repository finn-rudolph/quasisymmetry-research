"""Unrestricted flux Cauchy data at a fixed Hessian ratio in the strict invariant sector."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'X79'/'axis'))
sys.path.insert(0,str(HERE.parents[1]))
from higher import polys,setup
from qslib import msolve

NAMES=['f3','v0','f4','s1','v1','c','g']

def make(n,p,ell=Q(1),fixed=None,report=True):
    fixed=fixed or {}
    names=[v for v in NAMES if v not in fixed]
    cast,gens=setup(names,p)
    par=dict(zip(names,gens))
    par.update((v,cast(k)) for v,k in fixed.items())
    g=par['g']
    args=[par[x] for x in NAMES[:5]]+[g*par['c']]
    rows=[]
    def collect(m,eq,sec):
        shapes=[]
        for _,j,f in eq:
            if g:
                v=f//g
                assert v*g==f
            else:
                raise ValueError("g=0 must be specialized only after division")
            rows.append(v)
            shapes.append((j,len(v),int(v.total_degree()),tuple(map(int,v.degrees()))))
        if report and shapes:print('W',m+1,'rows',shapes,'elapsed',round(sec,1),flush=True)
    polys(n,Q(ell),Q(1),cast,args,collect,slope_factor=g)
    return names,rows,par

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--n',type=int,default=14)
    ap.add_argument('--ell',default='1')
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--guards',choices=['all','none'],default='all')
    ap.add_argument('--weight',type=int,default=4)
    ap.add_argument('--run',action='store_true')
    ap.add_argument('--exact',action='store_true')
    ap.add_argument('--threads',type=int,default=32)
    ap.add_argument('--memory',type=float,default=340)
    ap.add_argument('--timeout',type=int,default=21600)
    args=ap.parse_args()
    names,rows,par=make(args.n,args.prime,Q(args.ell))
    scratch=HERE/'scratch'
    scratch.mkdir(exist_ok=True)
    inp=scratch/f"shear_{args.ell.replace('/','_')}_{args.n}_{args.prime}_{args.guards}_{args.weight}.in"
    guards=[par['v0']*par['g']] if args.guards=='all' else []
    msolve.write_input(inp,rows,args.prime,variables=names,guards=guards,guard_weight=args.weight)
    print(inp.name,'sha256',sha256(inp.read_bytes()).hexdigest(),flush=True)
    if not args.run:
        print('BUILD COMPLETE',flush=True)
        return
    la=2 if args.exact else 44
    out=inp.with_suffix(f'.l{la}.out')
    print('msolve -l',la,'-g 1 -t',args.threads,flush=True)
    answer=msolve.run_msolve(inp,out,timeout=args.timeout,threads=args.threads,
               max_rss_gb=args.memory,linalg=la,mode='g1',verbose=2,log_path=out.with_suffix('.log'))
    print(answer.summary(),flush=True)
    if not answer.answer.ok or (not answer.answer.is_unit and not args.exact):
        print('UNFINISHED: no verified unit; a nonunit requires an exact -l 2 run',flush=True)
        raise SystemExit(3)
    print('UNIT' if answer.answer.is_unit else 'NONUNIT','modulo',args.prime,flush=True)

if __name__=='__main__':main()
