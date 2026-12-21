"""Ball checks at the elongated Kepler torus in shear.md.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/shear_signs.py
"""
from flint import arb, ctx
from constants import central, column, fields, jet, Grid, require


def shear(X):
    x, z, W = X
    R, p, q = 2*x, x.diff(), z.diff()
    u2 = W*W/(p*p+R*q*q)
    M = (W/R).av()
    Theta = 1+(W*u2/R).av()/(M*M*M)
    B = (W*u2).av()
    return (0*W, 0*W, W*(u2-B)/(2*Theta))


def exercise(k, e):
    ctx.cap = 7
    Grid.width = arb(1)/20
    print(f"Precision {ctx.prec} bits, grid {Grid.n}, boxes {Grid.boxes}, strip {Grid.width}",
          flush=True)
    s,c = Grid.trig()
    r = 1+c*e
    z = s*e*k
    X = ((r*r-z*z)/2, z, r)
    slope = central(e, s, c, r, k)
    print("r2",slope,flush=True)
    D0,Q0,G,A = fields(X)
    H = shear(X)
    print("D",D0,"Q",Q0,flush=True)
    D,Q,dG,dA = fields(jet(X,G,A))
    ca = D.v
    Z = tuple(y.u-x.v for x,y in zip(dG,dA))
    print("AD",ca,"GD",D.u,"AD-GQ",ca-Q.u,flush=True)
    require(-1 < ca < -arb(9)/10 and D0.contains(0) and D.u.contains(0)
            and (ca-Q.u).contains(0), "seed and commutator")
    zd = fields(jet(X,G,Z))[0].v
    print("ZD",zd,"ZD+r2",zd+slope,flush=True)
    require(-arb(41)/10 < zd < -4 and 4 < slope < arb(42)/10
            and arb(1)/10 < zd+slope < arb(13)/100, "rates")
    jgh = jet(X,G,H)
    Dh,_,dgh,_ = fields(jgh)
    dH = shear(jgh)
    W = tuple(y.u-x.v for x,y in zip(dgh,dH))
    agd = fields(jet(X,G,A,column(dG,"v")))[0].w
    D2,_,dG2,_ = fields(jet(X,G,W))
    wd = D2.v
    wgd = fields(jet(X,G,W,column(dG2,"v")))[0].w
    rc = wgd-agd*wd/ca
    print("HD",Dh.v)
    print("A(GD)",agd)
    print("WD",wd)
    print("W(GD)",wgd)
    print("R = W(GD)-A(GD) WD/AD",rc)
    print("R/AD",rc/ca)
    require(-arb(6)/10 < wd < -arb(5)/10 and -9 < rc < -8, "negative drive and memory")
    print("PASS certified signs for strictly decreasing pressure on the whole active region")


if __name__ == "__main__":
    ctx.prec = 160
    exercise(arb(3)/2,arb(1)/3)
