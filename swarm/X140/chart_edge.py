"""Highest coefficients of the compatibility system as l=E' grows."""
import sys
from complex_chart import *


def main():
    H1,F1,rho,F0=s.symbols("H1 F1 rho F0")
    def scale(q):
        return s.expand(q.subs({h:H1*l,f:F1*l,Z:rho/z}))
    R3=scale(R).coeff(l,3)
    F2=scale(df).coeff(l,2)
    F=s.expand(-(R3-R3.coeff(F1)*F1)/R3.coeff(F1))
    J=G*u/B**2
    check(R3.subs(F1,F),'degree three in R')
    expected=(z*(H1**3*rho**3/2-H1**2*rho**2+H1*rho/2-2-w/(4*rho))
              +(-H1**3*rho**4/2+H1**2*rho**3/2+5*H1*rho**2/2-w*H1*rho/8+rho/2)/z
              +J*(H1*rho**2/2-rho/4))
    check(F-expected,'value of F')
    check(F2+(rho/z+z)*(1+w/(4*rho))*H1+F1/rho+(2*z-rho/z)/rho+J/2,'degree two in Df')
    print("F",s.collect(F,z))
    eq=s.expand(s.diff(F,rho)+H1*z*s.diff(F,z)-F2.subs(F1,F))
    check(eq.coeff(z,0)-3*J*H1*rho/2,'constant term in z')
    check(eq.coeff(z,1)-H1**2*rho*(H1**2*rho**2+2*H1*rho-5)/2,'linear term in z')
    for p in range(-2,3):
        print(p,s.factor(eq.coeff(z,p)),flush=True)

    L=F.subs({H1:0,rho:r})
    R2=s.expand(R.subs(f,L*l+F0)).coeff(l,2)
    M=s.expand(-(R2-R2.coeff(F0)*F0)/R2.coeff(F0))
    check(R2.subs(F0,M),'second trial term in f')
    assert s.degree(M,h)<=1
    rr=s.expand(D(L*l+M)-df)
    check(s.diff(rr,f,2),'linear in f')
    rem=s.expand(rr.subs(f,0)+rr.coeff(f)*(L*l+M))
    assert s.degree(rr.coeff(f),l)<=1 and s.degree(rr.coeff(f),h)==0
    assert s.degree(rem,l)==1 and s.degree(rem.coeff(l,0),h)<=2
    assert s.degree(rem.coeff(l,1),h)==1
    print('PASS polynomial degree estimates for (40) and Q')
    print('degree in l',rem.as_poly(l).degree(),flush=True)
    eq1=s.expand(rem.coeff(l,1).subs(Z,rho/z))
    h_der=s.expand(dh.subs({f:L*l,Z:rho/z})).coeff(l,1)
    h_der=s.expand(h_der.subs(Z,rho/z))
    print('h derivative',h_der)
    print('h coefficient',s.factor(eq1.coeff(h)),flush=True)
    check(eq1.coeff(h)-rho*(16+3*J*z)/(2*z),'slope')
    K=s.Symbol('K')
    h_sol=z/(4*u*rho)-rho/(2*z)-G*u*rho/(4*B**2)+K
    check(s.diff(h_sol,rho)-h_der,'h primitive')
    imp=s.expand(eq1.subs(h,h_sol))
    check(imp.coeff(rho,2)-(6-73*J*z-6*J**2*z**2)/(8*z**2),'last obstruction')
    for p in range(-3,5):
        if imp.coeff(rho,p):
            print(p,s.factor(imp.coeff(rho,p)),flush=True)
    print("Done.")


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
