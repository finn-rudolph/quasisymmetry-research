"""Probe the global height argument of X64 on the parameter-independent leading system."""
from functools import lru_cache

from flint import fmpq_mpoly_ctx

from first_derivative import highest,universal


def compute():
    ring,rows=universal()
    ctx=fmpq_mpoly_ctx.get(("s","eta"))
    s,eta=ctx.gens()
    base=(1,2,3,5,7,11)
    stride=(7,3,5,2,11,1)
    @lru_cache(None)
    def unit(i,e):
        return (base[i]+stride[i]*s)**e

    polys=[]
    for row in rows:
        poly=ctx.constant(0)
        for j,f in enumerate(row):
            _,terms=highest(f)
            for ex,co in terms:
                term=ctx.constant(co)*eta**j
                for i in range(6):
                    if ex[i]:term*=unit(i,int(ex[i]))
                poly+=term
        polys.append(poly)
    res=[polys[i].resultant(polys[j],1) for i,j in ((0,1),(0,2),(1,2))]
    res[0]//=unit(0,4)*unit(2,6)*unit(3,6)
    g=res[0].gcd(res[1]).gcd(res[2])
    print("Top resultant degrees",list(map(lambda r:int(r.degrees()[0]),res)),flush=True)
    print("Common factors on the affine line",g.factor(),flush=True)


if __name__=="__main__":
    compute()
