"""Six-dimensional slice with delta fixed and (t c d) fixed and nonzero."""
import argparse
import random
from flint import nmod_mpoly_ctx
from r4_mod import Model
from torus_r4 import solve


def system(m,B,kmax,names,scales):
    """Scale the four additive coordinates by Laurent monomials in t, c and d.
    In t*c*d=B, d is the inverse of t*c up to a constant. The third exponent
    in each scale can therefore be taken to be zero."""
    g=dict(zip(m.names,m.ctx.gens()))
    out=nmod_mpoly_ctx.get(tuple(names),modulus=m.p)
    order=[m.names.index(v) for v in names]
    polys=[(g['t']*g['c']*g['d']-B).project_to_context(out)]
    num,den=m.num0,m.den0
    for k in range(1,kmax+1):
        num,den=m.prolong(num,den)
        coeffs={}
        for e,v in num.terms():
            e=list(e)
            for power,(ts,cs) in zip((e[1],e[4],e[5],e[6]),scales):
                e[0]+=power*ts
                e[2]+=power*cs
            red=min(e[0],e[2],e[3])
            e[0]-=red
            e[2]-=red
            e[3]-=red
            key=tuple(e[i] for i in order)
            coeffs[key]=coeffs.get(key,0)+int(v)*pow(B,red,m.p)
        f=out.from_dict({e:v%m.p for e,v in coeffs.items() if v%m.p})
        print('k',k,'terms',len(f),'degree',f.total_degree(),'multidegree',f.degrees(),flush=True)
        polys.append(f)
    return polys


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=65537)
    ap.add_argument('--seed',type=int,default=64)
    ap.add_argument('--slice-seed',type=int,default=401)
    ap.add_argument('--k',type=int,default=7)
    ap.add_argument('--order',default='tacduvj')
    ap.add_argument('--scales',default='0,0,0,0,0,0,0,0')
    ap.add_argument('--threads',type=int,default=1)
    ap.add_argument('--mib',type=int,default=1400)
    ap.add_argument('--seconds',type=int,default=240)
    ap.add_argument('--la',type=int,default=2)
    ap.add_argument('--algorithm',choices=('f4','singular','build'),default='f4')
    ap.add_argument('--killing',action='store_true')
    args=ap.parse_args()
    m=Model(args.prime,args.seed,args.killing)
    B=pow(20,-1,m.p) if args.killing else random.Random(args.slice_seed).randrange(1,m.p)
    print('p,i,params,delta,B',m.p,m.i,m.params,m.delta,B,flush=True)
    names=list(args.order)
    sc=list(map(int,args.scales.split(',')))
    assert len(sc)==8 and set(names)==set(m.names)
    scales=list(zip(sc[::2],sc[1::2]))
    ps=system(m,B,args.k,names,scales)
    if args.killing:
        pt=dict(zip(m.names,m.killing_point()))
        for x,(ts,cs) in zip('auvj',scales):
            pt[x]=pt[x]*pow(pt['t'],-ts,m.p)*pow(pt['c'],-cs,m.p)%m.p
        assert all(f(*[pt[v] for v in names])==0 for f in ps)
    if args.algorithm!='build':
        solve(names,ps,m.p,args.threads,args.seconds,args.mib,args.la,args.algorithm)


if __name__=='__main__':
    main()
