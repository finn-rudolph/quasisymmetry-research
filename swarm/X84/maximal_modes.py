"""Solve the symmetric Euler symbols, then compare both-position moments."""
import sympy as sp
from maximal_euler import w,P,r,symbols
T,A,B,C,D,F,G,H,I,J,K=sp.symbols('T A B C D F G H I J K')
# ER=3R, R=T^6.  H=hF*omegaG.  C is the forced s-weight-3 coefficient.
def E(f):
    return sp.cancel(T*f.diff(T)/2)
def op(poly, f):
    p=sp.Poly(poly,w)
    z=sp.S.Zero
    for a in p.all_coeffs():
        z=E(z)+a*f
    return sp.cancel(z)
def moments():
    vals=symbols()
    cubic=4*w**3-45*w**2+132*w-71
    tr,li,_,_,_=vals['L4_W11']
    cond=sp.factor(tr.subs(P,3*(w-3))*(w-6)+4*(2*w-1)*li)
    print('irrational-mode trace numerator',cond,'gcd',sp.gcd(cond,cubic),flush=True)
    s=A+B*T**4+C*T**6
    S=s*T**6
    q=F+D*T+(A/sp.Integer(20)+H/30)*T**6+B*T**10/36+C*T**12/44
    C3=op(vals['C3'][0],q)+op(vals['C3'][1],S)-2*H*T**6
    assert C3==0
    # unknown M=(Ec)(Ed), with exceptional weights 3 and 7/2.
    H30,l,co,j,wt=vals['H30']
    f=op(H30.subs(P,0),q)+op(l,S)-4*(-35*C/11)*T**12
    coef=H30.diff(P)
    M=G*T**6+I*T**7
    for (i,),c in sp.Poly(f,T).terms():
        M-= c/coef.subs(w,sp.Rational(i,2))*T**i
    assert op(coef,M)+f==0
    print('s =',s,'q =',q,'M =',M,flush=True)
    constraint=sp.Poly(sp.expand(M*(s*s-4*q) - (s*E(s)*E(q)-q*E(s)**2-E(q)**2)),T)
    for (i,),c in reversed(constraint.terms()):
        print(i,sp.factor(c),flush=True)
    return s,q,M,constraint
if __name__=='__main__':
    moments()
    print('complete')
