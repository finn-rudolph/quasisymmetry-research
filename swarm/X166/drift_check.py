"""Exact internal checks for drift (1)-(3), response (4)-(6) and (9)."""
from __future__ import annotations

import sys
import traceback
import sympy as s

from check import zero


def identities():
    M,N,G,I,h,b,u,xi,bt,bf=s.symbols("M N G I iota b u xi bt bf")
    C=G+h*I
    A=M*G+N*I
    w=M*h-N
    Xb=h*bt+bf
    Kb=N*bt+M*bf
    J=C/b**2
    a=(1+xi**2)/2
    g=a*(I*bf-G*bt)/(J*b**3)
    adot=u*xi*b/C
    bdot=adot*Xb
    xidot=-u*(1-xi**2)*Xb/(2*C)
    time=lambda f:s.diff(f,b)*bdot+s.diff(f,xi)*xidot
    zero(time((1-xi**2)/b))
    zero(s.diff(adot/b**2,b)*Xb+s.diff(xidot/b**2,xi))
    zero(time(xi/b)+u/C*a*Xb/b)
    zero(w*g-a*Kb/b-A/u*time(xi/b))
    print("PASS invariant pitch, weighted divergence, total derivative, undivided drift identity")

    f,Xf=s.symbols("f Xf")
    R=a*(bt/b-f*Xb/b)+xi**2*Xf
    zero(g+C/u*(time(xi/b)*(I/C-f)-xi/b*adot*Xf)+R)
    zero(R.subs({f:M/w,Xf:0})+a*Kb/(w*b))
    x,p,q=s.symbols("x p q")
    H=x/4+x**3/6+x**5/20
    H1=x**3/6+x**5/10
    H2=x**5/5
    zero(s.integrate((a*p+xi**2*q)**2,(xi,-x,x))/2-H*p**2-2*H1*p*q-H2*q**2)
    zero(H.subs(x,1)-s.Rational(7,15))
    print("PASS variational correction, target constant, all pitch integrals, H(1)=7/15")

    t,phase,y=s.symbols("t phase y")
    phi=phase+t/(h-N)
    theta=t+N*phi
    zero(s.det(s.Matrix([theta,phi]).jacobian([t,phase]))-1)
    zero(s.diff(theta-h*phi,phase)+(h-N))
    z=s.sqrt(1-b/y)
    zero(s.diff(z/b,b)+(1-b/(2*y))/(b**2*z))
    zero(s.diff(z,y)/b**2-1/(2*b*z*y**2))
    print("PASS Jacobian of well variables, action derivative, time measure in turning strength")

    # Frequencies at collisions and the signed pair change of basis.
    m,n,k,omega=s.symbols("m n k omega")
    zero((m+k/omega)**2-(n+k/omega)**2-(m-n)*(m+n+2*k/omega))
    rho=(m-n)/2
    mean=(m+n)/2+k/omega
    zero(m+k/omega-rho-mean)
    zero(n+k/omega+rho-mean)
    d=s.symbols("d")
    zero(s.diff((s.cos((rho+d)*t)-s.cos((rho-d)*t))/2,d).subs(d,0)+t*s.sin(rho*t))
    print("PASS collision factor, two frequencies, divided difference")
    print("DONE")


if __name__=="__main__":
    try:
        identities()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
