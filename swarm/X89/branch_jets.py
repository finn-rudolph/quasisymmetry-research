"""Finite local jets at the conic branch v=1 or u=1, at universal profiles and positions."""
import argparse
from collections import defaultdict

from flint import fmpq, fmpq_mpoly_ctx
from qslib import singular

from generators import DEGREES, HERE, data, own


def jets(centre, degree):
    names = tuple(k for k in ("a","u","v","e","h") if k!=centre)
    params = ("t","c","d",*own.PROF)
    ring = fmpq_mpoly_ctx.get((*names,*params))
    result = []
    for i,deg in enumerate(DEGREES):
        terms = defaultdict(fmpq)
        for (t,c,d,a,u,v,e,*prof),co in data(i):
            h = deg-(a+u+v+2*e)
            loc = (a,u if centre=="v" else v,e,h)
            if sum(loc)<=degree:
                terms[(*loc,t,c,d,*prof)] += co
        offsets = [min(m[j] for m in terms) for j in range(4,7)]
        result.append(ring.from_dict({(*m[:4],*(v-w for v,w in zip(m[4:7],offsets)),*m[7:]):co
                                      for m,co in terms.items() if co}))
    return names, params, result


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--centre",choices=["u","v"],default="v")
    ap.add_argument("--degree",type=int,default=4)
    ap.add_argument("--prime",type=int,default=0)
    args=ap.parse_args()
    names,params,fs=jets(args.centre,args.degree)
    print("centre",args.centre,"degree",args.degree,"row sizes",[len(f) for f in fs],flush=True)
    src=[singular.ring(args.prime,names,params=params,order="ds"),
         singular.ideal(fs,(*names,*params),char=args.prime),
         f"ideal B=I+maxideal({args.degree+1});",
         "ideal G=std(B);",singular.emit("total","vdim(G)"),
         singular.emit("boundary","vdim(std(B+ideal(h)))"),
         singular.emit("square","vdim(std(B+ideal(h^2)))")]
    result=singular.run("\n".join(src),timeout=180,max_rss_gb=2)
    print(result.summary(),flush=True)
    if not result.ok:
        print(result.error_lines,result.reason)
        raise SystemExit(3)
    print(result.values)


if __name__=="__main__":
    main()
