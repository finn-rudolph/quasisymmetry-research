"""Six-variable ratio slice in the torus embedding by three coordinates and their pairwise products."""
import argparse
import random
from flint import nmod_mpoly_ctx
from r4_mod import Model
from torus_r4 import solve


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--k',type=int,default=8)
    ap.add_argument('--prime',type=int,default=65537)
    ap.add_argument('--seed',type=int,default=64)
    ap.add_argument('--seconds',type=int,default=480)
    ap.add_argument('--mib',type=int,default=4600)
    ap.add_argument('--threads',type=int,default=6)
    ap.add_argument('--killing',action='store_true')
    ap.add_argument('--build-only',action='store_true')
    args=ap.parse_args()
    m=Model(args.prime,args.seed,args.killing)
    B=pow(20,-1,m.p) if args.killing else random.Random(401).randrange(1,m.p)
    names=list('auvjtcdxyz')
    chars=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1)]
    ctx=nmod_mpoly_ctx.get(tuple(names),modulus=m.p)
    def normal(ex):
        lo=min(ex)
        ee=[z-lo for z in ex]
        fac=pow(B,lo,m.p)
        aux=[]
        for i,j in ((0,1),(0,2),(1,2)):
            red=min(ee[i],ee[j])
            ee[i]-=red;ee[j]-=red
            aux.append(red)
        return fac,tuple(ee+aux)
    relations=[]
    for i,x in enumerate(chars):
        for j,y in enumerate(chars[i:],i):
            coeff,ex=normal([a+b for a,b in zip(x,y)])
            f=ctx.gen(4+i)*ctx.gen(4+j)-ctx.term(coeff=coeff,exp_vec=(0,)*4+ex)
            if f:relations.append(f)
    assert len(relations)==9
    f,den=m.num0,m.den0
    print('p,delta,B',m.p,m.delta,B,flush=True)
    for k in range(1,args.k+1):
        f,den=m.prolong(f,den)
        coeffs={}
        for (t,a,c,d,u,v,j),co in f.terms():
            fac,ex=normal((t,c,d))
            key=(a,u,v,j)+ex
            coeffs[key]=coeffs.get(key,0)+fac*int(co)
        poly=ctx.from_dict({e:co%m.p for e,co in coeffs.items() if co%m.p})
        relations.append(poly)
        print('k',k,'terms',len(poly),'degree',poly.total_degree(),flush=True)
    if args.killing:
        t,a,c,d,u,v,j=m.killing_point()
        pt=[a,u,v,j,t,c,d,t*c%m.p,t*d%m.p,c*d%m.p]
        assert all(not f(*pt) for f in relations)
    if not args.build_only:
        solve(names,relations,m.p,args.threads,args.seconds,args.mib,1,'f4')


if __name__=='__main__':
    main()
