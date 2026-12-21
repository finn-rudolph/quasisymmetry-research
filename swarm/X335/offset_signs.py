"""Ball check for the pressure and rates in the offset example.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/offset_signs.py
"""
from flint import arb, ctx
from constants import central, column, fields, jet, Grid, require
from shear_signs import shear


def check():
    ctx.prec=160
    ctx.cap=7
    Grid.width=arb(1)/20
    print(f"Precision {ctx.prec} bits, grid {Grid.n}, boxes {Grid.boxes}, strip {Grid.width}",
          flush=True)
    s,c=Grid.trig()
    e=arb(1)/2
    r=1+c*e
    z=s*e
    X=((r*r-z*z)/2,z,r)
    r2=central(e,s,c,r)
    D0,Q0,G,A=fields(X)
    H=shear(X)
    D,Q,dG,dA=fields(jet(X,G,A))
    ad=D.v
    Z=tuple(h.u-g.v for h,g in zip(dA,dG))
    zd=fields(jet(X,G,Z))[0].v
    agd=fields(jet(X,G,A,column(dG,"v")))[0].w
    Dh,_,dgh,_=fields(jet(X,G,H))
    hd=Dh.v
    hgd=fields(jet(X,G,H,column(dgh,"v")))[0].w
    L=hd/ad*agd-hgd
    print("D",D0,"GD",D.u,"AD-GQ",ad-Q.u,"Q",Q0)
    print("AD",ad)
    print("HD",hd)
    print("HD/AD",hd/ad)
    print("A(GD)",agd)
    print("H(GD)",hgd)
    print("L",L)
    print("L/AD",L/ad)
    print("ZD",zd)
    print("r2",r2,"ZD+r2",zd+r2)
    print("lambda_4^2 (a=1,c=16)",-L/ad*(zd+16*r2)/16,flush=True)
    require(D0.contains(0) and D.u.contains(0) and (ad-Q.u).contains(0),"consistency")
    require(hd<0 and ad<0 and L>0,"pressure sign")
    require(zd<0 and r2>0 and zd+4*r2>0,"rates for all even nonzero frequencies")
    print("PASS offset construction signs")


if __name__=="__main__":
    check()

