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
    print("F",s.collect(F,z))
    eq=s.expand(s.diff(F,rho)+H1*z*s.diff(F,z)-F2.subs(F1,F))
    for p in range(-2,3):
        print(p,s.factor(eq.coeff(z,p)),flush=True)

    L=F.subs({H1:0,rho:r})
    R2=s.expand(R.subs(f,L*l+F0)).coeff(l,2)
    M=s.expand(-(R2-R2.coeff(F0)*F0)/R2.coeff(F0))
    rr=s.expand(D(L*l+M)-df)
    check(s.diff(rr,f,2),'linear in f')
    rem=s.expand(rr.subs(f,0)+rr.coeff(f)*(L*l+M))
    print('degree in l',rem.as_poly(l).degree(),flush=True)
    eq1=s.expand(rem.coeff(l,1).subs(Z,rho/z))
    h_der=s.expand(dh.subs({f:L*l,Z:rho/z})).coeff(l,1)
    h_der=s.expand(h_der.subs(Z,rho/z))
    print('h derivative',h_der)
    print('h coefficient',s.factor(eq1.coeff(h)),flush=True)
    K=s.Symbol('K')
    h_sol=z/(4*u*rho)-rho/(2*z)-G*u*rho/(4*B**2)+K
    check(s.diff(h_sol,rho)-h_der,'h primitive')
    imp=s.expand(eq1.subs(h,h_sol))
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
