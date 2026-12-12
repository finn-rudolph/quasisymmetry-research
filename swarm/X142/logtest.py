"""Exact internal checks for schwarz.md. Run with swarm/sw run X142 swarm/X142/logtest.py"""
import sys
from fractions import Fraction as Q

import sympy as s

y,a=s.symbols("y a")

def check(test, name):
    if not test:
        print("INCOMPLETE", name)
        sys.exit(3)

def logcoef(p):
    """Independent radial convention r=1/(w-c), y=v-c, a=rho^2, 2c=1.
    Here w+v=1/r+1+y and the outer Schwarz relation is y=a*r.
    """
    ell=p-s.Rational(1,4)
    beta=p-s.Rational(1,2)
    half=s.Rational(1,2)
    L=2*p-1
    f=[s.Poly(1,y,a,domain=s.QQ)]
    # f = r^(-1/2) sum F_k. M=f/(1+r(1+y)), N=M/(1+r(1+y)).
    U=s.Poly(1+y,y,a,domain=s.QQ)
    G=[]
    for k in range(L+1):
        if k:
            M=f[-1]-U*M
            N=M-U*N
        else:
            M=N=f[0]
        dF=N.mul_ground(-ell/(k+half))
        g=f[k].mul_ground(half-k)+dF+M.mul_ground(2*beta)
        G.append(g)
        res=sum(u*a**(j+l) for i,Gk in enumerate(G) for (j,l),u in Gk.terms() if i+j==k)
        if k==L: return s.Poly(res,a,domain=s.QQ)
        if k:
            alpha=k*(L-k)/(k+half)
            c=s.Poly(-res/alpha,y,a,domain=s.QQ)
            f[k]+=c
            M+=c
            N+=c
            dF=N.mul_ground(-ell/(k+half))
            G[-1]=f[k].mul_ground(half-k)+dF+M.mul_ground(2*beta)
        f.append(dF.integrate(y))

def detchecks(p):
    # Small tridiagonal limits computed by trailing row expansion.
    for even in [False,True]:
        detprev,det=(1,4*p-2) if even else (0,1)
        L=1
        P=Q(3-4*p)
        for k in range(1,4*p+1):
            off=(2*k-1)*(2*k-4*p+1)
            if k==1 and even: off*=2
            detprev,det=det,(4*p-2-4*k)*det-off*detprev
            L*=-(2*k+1)
            P*=Q(2*k+3-4*p,2*k+1)
            pred=(1-P)/(4*p-2)
            if even: pred=4*p*pred-2
            check(det==L*pred and det!=0, ('recursion',p,k,even))

for n in [2,3,4,5]:
    p=n*n
    detchecks(p)
    r=logcoef(p)
    check(r.nth(0)==0 and r.nth(1)==s.Rational(2*(1-(2*p-1)**2),3),('obstruction',n))
    print(f"n={n}, both determinant formulas k=1..{4*p} OK, obstruction degree {r.degree()}, linear coefficient {r.nth(1)}")
print("all exact checks passed")
