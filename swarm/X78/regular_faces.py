"""Exact regular boundary equations with arbitrary slopes and branch parameters."""
import argparse
from functools import lru_cache
from pathlib import Path
import sys

from flint import fmpq, fmpq_mpoly_ctx
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"X75"))
from alt1_faces import raw, PARAMS

ROWS=("C3","L4_W11","W30","W31","H30","H31","H32","H33","H40","H41","H42","H43","H44")

def polys(ch):
    names=("x","Y","b")+tuple("P%d"%j for j in range(1,8))+tuple(sorted(PARAMS))
    C=fmpq_mpoly_ctx.get(names);g=dict(zip(names,C.gens()))
    x,Y,b=g["x"],g["Y"],g["b"]
    c=C.constant
    par={n:g[n] for n in PARAMS}
    if ch=="parabolic":
        par.update(hF=c(0), hFF=c(0),omF=c(4))
        dx=-x**2
    elif ch=="stationary":
        par["hF"]=x**2
        par["hFF"]=(9-par["omF"])*x**2-2*x**3*par["omG"]
        dx=c(0)
    elif ch=="stationary0":
        x=c(0)
        par.update(hF=c(0),hFF=c(0))
        dx=c(0)
    else:
        raise ValueError(ch)
    def der(f):
        vals=(dx,g["P1"],c(0),*[g[f"P{j+1}"] for j in range(1,7)])
        return sum((f.derivative(i)*a for i,a in enumerate(vals)),c(0))
    env=dict(par)
    for pre,sgn in (("Q",1),("Qb",-1)):
        val=sgn*Y*fmpq(1,2)
        for j in range(7):
            env[f"{pre}{j}"]=val
            val=der(val)-sgn*2*Y*val
    @lru_cache(None)
    def prod(m):
        if not m:
            return c(1)
        v,e=m[-1]; factor=c((-1)**(e//2)) if v=="I" else env[v]**e
        return prod(m[:-1])*factor
    rows={}
    for n in ROWS:
        p=raw(n);top=max(key[0] for key in p)
        rows[n]=sum((fmpq(q.numerator,q.denominator)*x**xp*b**bp*prod(tuple(m)) for (k,xp,bp,m),q in p.items() if k==top),c(0))
    return names,C,g,par,rows,der

def main():
    ap=argparse.ArgumentParser();ap.add_argument('chart',choices=['parabolic','stationary','stationary0'])
    args=ap.parse_args()
    names,C,g,par,rows,der=polys(args.chart)
    for name,f in rows.items():
        if name=="W30":
            f=f-fmpq(35,4)*rows["L4_W11"]
        print(name,f)
if __name__=="__main__":
    main()
