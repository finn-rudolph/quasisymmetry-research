"""Static linear row reductions as rational functions of the two unrestricted rates."""
from functools import lru_cache
from affine_graph import Free, sym, Scalars, tables
import sympy as sp
import sys


@lru_cache(None)
def covectors(engine):
    sc=Scalars({"kap":0,"rho":0})
    keys=("W30","W31","H30","H41","H42","DW30","DW31","DH41","DH42","H40","DH30","DH40")
    t=tables(engine,1,sc,keys)
    rows={k:[v.get(m,sc.Z) for m in ((1,0,0),(0,1,0))] for k,v in t.items()}
    w,b=rows["W30"],rows["W31"]
    det=w[0]*b[1]-w[1]*b[0]
    sol={k:(sym((u*b[1]-v*b[0])/det),sym((v*w[0]-u*w[1])/det)) for k,(u,v) in rows.items()}
    return sol


if __name__=="__main__":
    for k,sol in covectors(sys.argv[1]).items():print(k,*sol)
    print("complete")
