"""Exact projection identities and leading sensitivities for near-return controls."""
import sys
import traceback
from pathlib import Path
import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"M185"/"brief"))
from branches import A,r,x,F,D1,PP,VN


def main():
    a=sp.Symbol("a",positive=True)
    b=1/a
    p,q=(a+b)/2,(a-b)/2
    aa=(a*a+b*b)/2
    dd=(a*a-b*b)/2
    U,W,Z=sp.symbols("U W Z")
    xsin, ycos=-U-W,U-W   # multiplied by omega
    L=q*U+p*W
    S=(b*xsin+a*ycos)/2
    R=(-b*xsin+a*ycos)/2
    assert not sp.cancel(S-(q*U-p*W))
    assert not sp.cancel(R-(p*U-q*W))
    # No division by 1+r or 1-r.
    E=q*((1+r)*U-p*Z)-p*((1-r)*W-q*Z)
    assert not sp.cancel(S+r*L-E)
    assert not sp.cancel(dd*R-(1-r*aa)*L-aa*E)
    print("first Fourier coefficient identities checked including r = +-1")
    d,t,s=sp.symbols("d t s",positive=True)
    sub={A:1+d*s,r:-1/s,x:s*t}
    f,g=map(sp.cancel,((s*F).subs(sub),(s*s*D1).subs(sub)))
    unit={d:sp.Rational(4,27),t:sp.Rational(3,2)}
    assert f.subs(s,0)==24*d*t**2-8
    assert not sp.expand(g.subs(s,0)-24*t*(2*t-3))
    J=sp.Matrix([f,g]).jacobian([d,t]).subs(s,0).subs(unit)
    assert J.det()==3888
    print("scaled F,D1 Jacobian",J)
    slope=sp.cancel(PP.subs(sub)).subs(s,0)
    wave=sp.cancel(((A*A-1)*x*VN**2).subs(sub)).subs(s,0)
    assert slope.subs(unit)==-3 and wave.subs(unit)==sp.Rational(1,4)
    print("slope and squared wave amplitude limits",slope,wave)
    dt,dh,dd0=sp.symbols("dt dh dd")
    # s=1/h and h' is bounded on the meeting chart.
    dA=s*dd0-d*s*s*dh
    dlogX=dt/t-s*dh
    beta=sp.cancel(s*(r*dlogX+(1-r*A)*dA/(A*A-1)).subs(sub)).subs(s,0)
    assert not sp.cancel(beta+dt/t-dd0/(2*d))
    assert sp.cancel(beta.subs({dt:1,dd0:-2*d/t}))==-2/t
    assert sp.cancel(beta.subs({dd0:1,dt:0}))==1/(2*d)
    print("angle one-form divided by h",beta,"on F=0 and D1=0", -2/t,1/(2*d))
    K=sp.Symbol('K')
    fac=x*(2*A*K*x*r**2-5*K+4*x*r**2)/(10*A*K**2)
    assert sp.cancel(fac.subs(sub)).subs({s:0,K:1})==3*t**2/5
    print("Q4/F at the limiting geometry",3*t**2/5)
    u,v=sp.symbols('u v')
    c=[u**3,u*u*v,u*v*v,v**3]
    R=sp.Matrix([[sp.expand(u*q.diff(v)-v*q.diff(u)).coeff(p) for q in c] for p in c])
    assert R.det()==9
    print("cubic R determinant",R.det())
    print("PASS. Exact algebra for the angle variation and the three controls.")


if __name__=="__main__":
    try:main()
    except Exception:
        traceback.print_exc()
        print("FAIL. Angle identities incomplete.")
        raise SystemExit(3)

