"""Isolate an isodynamic torus with q=1, D=GD=0 and certify ZD, GGD.
MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/isodynamic_signs.py
"""
from flint import arb, arb_mat, ctx
from constants import Grid, Jet, require, fields, jet, column


def sqrt_ball(x):
    if isinstance(x, Grid):
        require(all(y[0].real > 0 for y in x.v), "right half-plane for square root")
        return Grid([y.sqrt() for y in x.v])
    require(x > 0, "positive scalar square root")
    return x.sqrt()


def root(y):
    f = sqrt_ball(y.f)
    u, v = y.u/(2*f), y.v/(2*f)
    return Jet(f, u, v, (y.w-2*u*v)/(2*f))


def residual(e, k, a, s, c):
    R=1+e*c
    dR=-e*s
    dz=k*e*c
    dl=root(dR*dR+dz*dz)
    n=dz/dl
    T=dR/dl
    K=k*e*e/dl/dl/dl
    L=n/R
    def avg(f): return (f*dl).av()
    h=R*R-a
    w=root(h).inv()
    C=avg((K-L)*w*w/R)
    E=avg(n*w*w*w*w)
    V=avg(R*w*w*w)
    J=-2*a*C/V
    q=root(a)*avg(w/R)
    D=2*avg((K+L*a/h)/R)
    gd=2*avg(w/R*(2*K*K+(-1+5*a/h)*K*L-4*a*L*L/h + R*R*T*T/h/h))+2*J*(C+3*E)
    return q-1,D,gd


def check():
    ctx.prec = 200
    ctx.cap = 1
    Grid.n, Grid.boxes, Grid.width = 1536, 384, arb(1)/16
    s,c=Grid.trig()
    def values(x):
        e,k,a=x
        f=residual(Jet(e,1),Jet(k,0,1),Jet(a),s,c)
        g=residual(Jet(e),Jet(k),Jet(a,1),s,c)
        return arb_mat([[r.f] for r in f]),arb_mat([[r.u,r.v,t.u] for r,t in zip(f,g)])
    y=list(map(arb,['0.78255081','4.26906912','0.006426857455']))
    for it in range(3):
        F,Jac=values(y)
        update=Jac.solve(F)
        y=[(v-update[i,0]).mid() for i,v in enumerate(y)]
        print("iteration",it,*y,flush=True)
    F,Jac=values(y)
    M=Jac.inv()
    eps=arb('1e-20')
    large=[u+arb(0,eps) for u in y]
    _,interval=values(large)
    change=M*F
    residual_jac=M*interval-arb_mat([[1,0,0],[0,1,0],[0,0,1]])
    print('residual',F,'scaled residual',change,'Jacobian error',residual_jac,flush=True)
    for i in range(3):
        require(abs(change[i,0])<eps/10,"Newton displacement less than 1/10 radius")
        require(sum(abs(residual_jac[i,j]) for j in range(3)) < arb(1)/10,"contraction row")
    print("Certified unique solution within maximum distance",eps,"of last midpoint",flush=True)
    ctx.cap=7
    s,c=Grid.trig()
    e,k,a=large
    R=1+e*c
    z=e*k*s
    dl=e*sqrt_ball(s*s+c*c*k*k)
    w=1/sqrt_ball(R*R-a)
    W=R*w*dl
    T=W.av()
    X=(R*R/2,z,W/T)
    D0,Q0,G,A=fields(X)
    D,Q,dG,dA=fields(jet(X,G,A))
    Z=tuple(y.u-x.v for x,y in zip(dG,dA))
    zd=fields(jet(X,G,Z))[0].v
    ggd=fields(jet(X,G,G,column(dG,"u")))[0].w
    print("T",T,"normalized squared speed",T*T,"Q",Q0)
    print("D",D0,"GD",D.u,"AD",D.v,"GQ",Q.u)
    print("ZD",zd,"GGD",ggd,"pressure coefficient",-ggd/zd,flush=True)
    require(all(x.contains(0) for x in (D0,D.u,D.v,Q.u)), "consistency")
    require(zd>0 and not ggd.contains(0), "controls")
    print("PASS isodynamic join signs",flush=True)


if __name__ == "__main__":
    check()

