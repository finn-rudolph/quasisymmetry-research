"""Symbolic identities for the forced sideband in matching.md."""
import sympy as sp

def zero(g):
    val=sp.cancel(g)
    assert val==0,sp.factor(val)

def cylinder():
    r,b,k,j,f,x,v,w,m,n,l,z=sp.symbols('r b k j f x v w m n l z')
    # v=x', w=x'', m=b', n=f', l=metric coefficient, displacement (x,i z)
    A=1+r**2*k**2
    D=1+r**2*b*k
    q=b-k
    J=v+(x-j*z)/r+l
    W=f*(2*r*b*(b*x-j*q*z)+2*l-(1+r**2*b**2)*J)
    U=f*(r*(2*b*x-j*(q+b)*z)-r**2*b*J)
    z0=(D*(x+r*v)-2*r**2*b*k*x+r*(D-2)*l)/(j*A)
    zero(W-q*U-f*j*A/r*(z-z0))
    zero(J.subs(z,z0)-(2*r*b*k*x-r*k*q*(x+r*v)+(2-r**2*k*q)*l)/A)
    def dif(g):
        return g.diff(r)+g.diff(b)*m+g.diff(f)*n+g.diff(x)*v+g.diff(v)*w
    z1=z0.subs(l,0)
    Z=f*(j*q*x-b*z1+r*b*dif(z1))  # coefficient of i
    p=-f*n-2*r*b**2*f**2-r**2*b*f*(m*f+b*n)
    residual=f*q*(-j*Z-dif(U.subs({z:z1,l:0})))-p*J.subs({z:z1,l:0})
    F=r*f**2*q**2/A
    V=f**2*(j**2*q**2/r+2*(q-r**2*b*k**2)*m/A-4*r*b*q*k**2/A**2
            -4*r*b**2*k**2/A+2*b*(2*q/A-b)*n/f)
    zero(residual-dif(F*(x+r*v))+V*r*x)
    zero(V.subs(k,b)-2*b**2*p/(1+r**2*b**2))
    S=W.subs({z:z1,l:0})*f/2-f**2*(1+r**2*b**2)*J.subs({z:z1,l:0})/2
    zero(S+F*(x+r*v)-(2*b*q/A-b**2)*f**2*r*x)
    print("General tangential elimination, radial operator, resonant potential and trace agree")
    Zb=z0.subs({j:1,k:0,l:r})
    Ub=U.subs({j:1,k:0,z:Zb,l:r})
    Zrb=f*(b*x-b*Zb+r*b*dif(Zb))
    Jb=J.subs({j:1,k:0,z:Zb,l:r})
    Sb=f*b*Ub/2-f**2*(1+r**2*b**2)*Jb/2
    Rb=f*b*(-Zrb-dif(Ub))-p*Jb
    zero(Jb-2*r)
    zero(Sb+r**2*b**2*f**2*v+r*f**2*(1+r**2*b**2))
    zero(dif(r*Sb)-r*f**2*(r**2*b**2-2)+r*Rb)
    print("Bending volume and integrated stress identities agree")
    h=1/(1+r**2)
    vw=V.subs({b:1,m:0,f:h,n:h.diff(r),k:2,j:1})
    u=r**2
    zero(r*vw/h**2-(1+u+4*u**2)/((1+u)*(1+4*u))-16*u/(1+4*u)**2)
    print("Unit-pitch wave potential agrees")

if __name__=='__main__':
    cylinder()
