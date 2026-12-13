"""Check all coefficient identities in algebraicity.md, over Q.
Run from the repository root with
  SW_MEM_GB=2 swarm/sw run X151 swarm/X151/algebraicity.py
"""
import sympy as sp

import high
import pfiber
from jet import export, fmpq, group, head, rescale


def send(r, f, **args):
    return f.compose(*[args.get(s, r.g[s]) for s in r.names])


def fronts(r, fs):
    g = r.g
    weights = dict(p=1, pi=-1, x=1, w=2)
    n, k, T, T1, T2, T3, I = (g[s] for s in "nu k T0 T1 T2 T3 I2".split())
    # The e,lambda chart is an ordinary polynomial ring. Do not apply
    # r.red to it, since it uses p and pi for unrelated variables here.
    chart = {}
    for name, d, m in [("C32", 4, 3), ("H", 6, 4), ("F", 3, 2)]:
        assert head(r, fs[name], **weights)[0] == d
        assert head(r, fs[name], x=1, w=1)[0] == m
        chart[name] = rescale(r, fs[name], d, m)
        print(name, len(fs[name]), "terms, bounds", d, m)
    y, v = sp.symbols("y v")
    f = head(r, fs["F"], **weights)[1]
    p, w, x, pi = (g[s] for s in ("p", "w", "x", "pi"))
    assert f == -pi*w*w+x*(p*p+w)/2+2*p*w
    f = r.red(-2*k*k*head(r, fs["H"], **weights)[1])
    f = send(r, f, p=r.one, pi=r.one)
    assert all(d <= 0 or s in ["x", "w"] for s,d in zip(r.names,f.degrees()))
    R = sp.sympify(str(f), locals={"x": y, "w": v})
    print("R =", R)
    L = y*(y-v)*sp.diff(R,y)+(-3*v**2+(2+y/2)*v+y/2)*sp.diff(R,v)
    for u in [v, y]:
        assert sp.resultant(R,L,u) != 0
    assert R.subs({y:0,v:0}) != 0 and R.subs({y:0,v:sp.Rational(2,3)}) != 0
    assert R.subs({y:1,v:1}) == 0
    print("Two resultants nonzero. Only stationary zero is (1,1).")
    Cz = head(r, fs["C32"], **weights)[1]
    Cz = send(r, Cz, p=r.one, pi=r.one, x=r.one, w=r.one)
    assert r.red(k*k*Cz-14*k*k*T+13*k*k*I-37*n)==0
    print("C at (1,1) times k^2 =",r.red(k*k*Cz))
    R4 = sum(c*y**a*v**b for (a,b),c in sp.Poly(R,y,v).terms() if a+b==4)
    print("infinity", sp.factor(R4))
    assert sp.gcd(R4.subs(y,1),v*(4*v+1)) == v
    C, H = chart["C32"], chart["H"]
    Cparts = group(r,C,pi=-1,p=-1,w=-1)
    Hparts = group(r,H,pi=-1,p=-1,w=-1)
    assert max(Cparts)==0 and max(Hparts)==-1
    assert Cparts[0] == 7*T1-11*T2/2+T3
    assert Hparts[-1] == -45*r.ki**2*(p+w)/2
    assert Cparts[-1] == (27*r.ki**2*n-T/2+5*T1/2+6*T2-3*T3-5*I)*p+(9*T/2+T1/2-T2)*w
    for row in (C,H*k*k):
        coeff = group(r,row,p=-1)[0]
        # regular at k=0 for regular T_i
        assert r.red(coeff).degrees()[r.idx["ki"]] <= 0
    print("second chart linear parts and regularity at lambda=0 checked")
    return chart


def euclidean_identities(r, chart):
    # x is free and p,T algebraic in k. Use unused symbols for E^j p.
    g=r.g
    k,n,p,pi,A,B,C,T,U,V,W=(g[s] for s in "k nu p pi T6 T7 T8 T0 T1 T2 T3".split())
    G=p*p+T*T
    G1=2*(p*A+T*U)
    G2=2*(p*B+T*V+A*A+U*U)
    G3=2*(p*C+T*W+3*A*B+3*U*V)
    S=G3-5*G2/2+G1
    L=p*U-T*A
    L1=p*V-T*B
    L2=p*W-T*C+A*V-U*B
    N=A*A+U*U
    N1=2*(A*B+U*V)
    N2=2*(A*C+U*W+B*B+V*V)
    # d = k^2(2-4 b20+2 b02-pp)
    d=2*G1-4*G2
    sub=dict(p=r.zero,pi=pi,w=-A*pi,pp=2-4*g["b20"]+2*g["b02"]-r.ki**2*d)
    c=r.red(p*send(r,chart["C32"],**sub))
    h=r.red(p*p*k*k*send(r,chart["H"],**sub))
    assert r.red(c-L2+11*L1/2-7*L-T*pi*S/2)==0
    assert r.red(h-15*G1+15*G2/2-2*N2+13*N1-21*N+2*A*pi*S)==0
    print("Euler identities for area and squared speed checked")

    a, rows = pfiber.derive(mmax=2)
    f, ag = rows["Q2"], a.g
    b20,b02,pp,t,t1,t2,p,p1,p2,x=(ag[s] for s in "b20 b02 pp T0 T1 T2 P0 P1 P2 x".split())
    k,n,ki = a.k,a.nu,a.ki
    D=2-4*b20+2*b02-pp
    G1=2*(p*p1+t*t1)
    G2=2*(p*p2+t*t2+p1**2+t1**2)
    assert head(a,f,x=1)==(2,x*x*(D*k*k+4*G2-2*G1)/3)
    # p=0 or both p and t constant. Check the terms at k=0.
    f0=send(a,f,x=a.zero,P0=a.zero,P1=a.zero,P2=a.zero)
    lead=8*ki**4*n**2*(t*t+t*t1)/3+ki**2*n**2*D/3
    delta=group(a,f0-lead,ki=1,k=-1)
    assert max(delta)<=2
    assert 1 not in delta
    assert delta[2].subs({"T0":0})==0
    fc=send(a,f,x=a.zero,P1=a.zero,P2=a.zero,T1=a.zero,T2=a.zero)
    assert head(a,fc,ki=1,k=-1)==(4,8*ki**4*n**2*(t*t+p*p)/3)
    print("Q2 quadratic term, p=0 and constant-vector cases checked")


def main():
    # Add formal generators for E p, E^2 p, E^3 p without using them in
    # the reduced D. They are named T6,T7,T8 only in euclidean_identities.
    r,fs=export()
    chart=fronts(r,fs)
    euclidean_identities(r,chart)
    high.test()
    print("EXACT_ALGEBRAICITY_COEFFICIENTS_PASS")


if __name__ == "__main__":
    main()
