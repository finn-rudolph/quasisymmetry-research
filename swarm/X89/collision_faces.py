"""Compute the first scalar equations after removing the quadratic boundary at q0."""
import argparse

from generators import own
from radial import Radial


PARAMS=tuple("g" if p=="omF" else "k" if p=="lFG" else "b" if p=="mFGG" else p for p in own.PROF)


def forms(case,position,indices=(0,3,6,1,2),return_residual=False):
    if case=="first":
        weights=(4,5)
        fn,gn=40,35
        params=PARAMS
    else:
        weights=(2,3)
        fn,gn=24,21
        params=tuple(p for p in PARAMS if p!="k" and not (case=="third" and p=="g"))
    r=Radial(fn+weights[1],weights,{},params,position=position,indices=indices,reparam=True)
    values,rem=r.solve()
    s0,s1=values[2]
    A,B=rem[1]
    f=r.cut(A*A+A*B*s1-B*B*s0,fn)
    minors={j:r.cut(A*d-B*c,gn) for j,(c,d) in rem.items() if j!=1}
    if return_residual:
        return r,f,minors,B
    return r,f,minors


def coefficients(r,f):
    """Strip z and group by its bidegree in z,h."""
    from collections import defaultdict
    from flint import fmpq_mpoly_ctx
    ctx=fmpq_mpoly_ctx.get(r.ring.names()[2:])
    coeff=defaultdict(dict)
    for m,c in f.terms():
        coeff[int(m[0]),int(m[1])][m[2:]]=c
    return {m:ctx.from_dict(line) for m,line in sorted(coeff.items())}


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("case",choices=["first","second","third"])
    ap.add_argument("--position",nargs=3,type=int,default=(1,3,5))
    ap.add_argument("--more",nargs="*",type=int,default=[])
    args=ap.parse_args()
    r,f,others=forms(args.case,args.position,(0,3,6,1,2,*args.more))
    for name,p in [("norm",f),*others.items()]:
        print("case",args.case,"scalar",name,flush=True)
        for m,c in coefficients(r,p).items():
            print(m,c.factor())
