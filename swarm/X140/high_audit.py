"""Internal audit of the large-angle proof, starting from (30),(31).

Parametrize X^2-Z^2=R rationally, U=(X+Z)/2. Differentiate in original
arclength. No use of the right hand sides in (41) or (46) to generate the
residuals. Compare the leading coefficients after division by R' at the end.
"""
import sympy as s
import sys
from itertools import chain

U,R,v,e,z,b,al,c,d,g,k0,H,A=s.symbols("U R v e z b al c d g k0 H A")
i=s.I
# z=m-i/w
X=U+R/(4*U)
Z=U-R/(4*U)
F=v*Z/2
T=R*H+F
x=X/e
y=-i*Z/e
w=v/e**2
u=1/w
m=z+i*u
l=b*m
S=-i*T/e**3
a=-i*A/e**4
r=R/e**2
E=e**-2
h=-i*H/e
J=2+H*T


def expand(q):
    return s.expand(q)


def simplify(q):
    return s.factor(s.cancel(s.expand(q).subs(v,4*(1-R))))


def check(label,q):
    residual=simplify(q)
    if residual!=0:
        raise ValueError((label,residual))
    print('PASS',label,flush=True)


# Original motion (30),(31)
dx=expand((2*y-h)*y-w/4+b*w*m*x/(2*r))
dy=expand((h-2*y)*x+b*w*m*y/(2*r))
dm=al+2*u*y
dS=expand(a+3*b*(w*m*y-x))
da=expand(w*(c-d*m-g*(m*m+u*u)/2-b*(u*r/2+al*y)))
de=-e*l*v/2
dv=v*(2*x-l*v)
dR=-dv/4
dz=expand(dm+2*i*u*x)
dU=expand((e*(dx+i*dy)+de*(x+i*y))/2)
dT=expand(i*(3*e*e*de*S+e**3*dS))
dF=expand(s.diff(F,R)*dR+s.diff(F,v)*dv+s.diff(F,U)*dU)
dH=expand((dT-H*dR-dF)/R)
dA=expand(i*(4*e**3*de*a+e**4*da))
motion=(dU,dR,dv,de,dz,dH,dA)


def D(q):
    return expand(sum(s.diff(q,p)*dp for p,dp in zip((U,R,v,e,z,H,A),motion)))


HH=expand(2*E**2+w*w/16-(dx-2*y*y)**2-(dy+2*x*y)**2)
# Reduce HH by the exact norm before calculating the derivative.
Hr=expand(2*E**2-h*S+b*w*w*m*(x-b*m)/(4*r))
P=k0+3*c*m-3*d*m*m/2-g*m**3/2
calc=expand(e*(u*(D(u*Hr)-2*u*y*a)-P+(d+g*m)*u*u/2+
               b*(-13*m/8+2*m*u*r+2*u*m*dx+2*u*u*dy+3*al*u*x)))


def parts(q,minimum=-1):
    cols={}
    for term in s.Add.make_args(expand(q)):
        power=term.as_powers_dict().get(U,0)
        if power>=minimum:
            cols[power]=cols.get(power,s.S.Zero)+term/U**power
    return cols


def truncate(q,minimum=-1):
    return sum(U**n*expand(a) for n,a in parts(q,minimum).items())


def substitute(q,hs,aa,degree=-1):
    # q polynomial in H,A with Laurent coefficients. Avoid huge expansion
    # at large negative U-powers by multiplying one factor at a time.
    result=s.S.Zero
    for (hdeg,adeg),coef in s.Poly(q,H,A).terms():
        r=coef
        for j,factor in enumerate([hs]*hdeg+[aa]*adeg):
            r=truncate(r*factor,degree-(hdeg+adeg-1-j))
        result+=truncate(r,degree)
    return expand(result)


def verify_motion():
    check('norm',x*x+y*y-r)
    check('h expression',h-(S-w*y/2)/r)
    check('x',D(x)-dx)
    check('y',D(y)-dy)
    check('m',D(m)-dm)
    check('S',D(S)-dS)
    check('a',D(a)-da)
    check('H invariant',HH-Hr)
    check('D(H invariant)',D(HH)-D(Hr))
    print("top degrees H, A, U in e*B",s.degree(calc,H),s.degree(calc,A),max(parts(calc)),flush=True)


def trial(lam):
    ac,jc=((-8,-10-2/R),(0,6-10/R))[lam]
    aa=ac*e*b*z*F
    jj=jc*e*b*z*F-i*b*e**3*F/(2*R)
    if lam==0:
        aa+=e**2*(-6*al*b*R-2*al*b+96*b*b*z*z*R-48*b*b*z*z)-12*i*b*b*e**4*z
        jj+=(-b*b*e**6+e**4*(-56*i*b*b*z*R+8*i*b*b*z)
             +e**2*(-16*al*b*R**2-16*al*b*R+208*b*b*z*z*R**2-32*b*b*z*z*R+16*b*b*z*z))/(4*R)
    # Series of H=(J-2)/F-R*(J-2)^2/F^3+... (or the other root) by iteration.
    invF=2*(1+R/(4*U**2)+R*R/(16*U**4))/(U*v)
    hs=s.S.Zero
    for _ in range(4):
        hs=truncate((jj-2-R*hs**2)*invF,-3)
    if lam==1:
        hs=expand(-F/R-hs)
    for n,a0 in parts(hs*(R*hs+F)+2-jj,-2).items():
        if expand(a0)!=0:
            raise ValueError(('trial J',lam,n))
    return hs,aa,jj


def check_sources(lam):
    hs,aa,jj=trial(lam)
    print('shape',lam,'trial terms',len(s.Add.make_args(hs)),flush=True)
    # Derivatives of differences, in L. K=J-A+e*l*v^2*(X-e*l)/(4R).
    # The K equation with -2*C/N omitted is obtained by adding 2*calc/N
    # to the physical derivative of (K-K_trial)/v.
    ra=substitute(dA-D(aa),hs,aa,0)
    rj=substitute(D(J)-D(jj),hs,aa,0)
    rc=substitute(calc,hs,aa,0)
    rk=expand(rj-ra-v*v*rc/e)
    # Divide ra,rj by dR=-v*N/(2e), rk by v*dR. Rather than invert
    # it, compare Laurent coefficients of the cross-multiplied equation.
    if lam==0:
        outer=[0,0,0]
        inner=[16*b*z,4*b*z*(3*R*R+4*R-3)/R,
               (8*P*(R-1)+b*z*(29*R-13))/2]
    else:
        outer=[2*al*b,2*b*(3*al*R*R-5*al*R+b*z*z*(26*R*R-8*R-50))/R**2,
               b*(-2*al*R+b*z*z*(8*R-17))/R**2]
        inner=[0,-4*b*z*(3*R**3-10*R**2+9*R+6)/R,
               (R-1)*(8*P*R+19*b*z*R+6*b*z)/(2*R)]
    for k,(q0,o,j) in enumerate(zip((ra,rj,rk/v),outer,inner)):
        q=parts(q0,0)
        for power,coef in q.items():
            if power>=2:
                check('shape %d component %d U^%d'%(lam,k,power),coef)
        rem=expand(q.get(1,s.S.Zero)+v*e*o/2)
        if not lam:
            check('shape 0 full constant residual %d'%k,rem)
        else:
            for term in s.Add.make_args(rem):
                assert term.as_powers_dict().get(e,0)>=-8
            reduced=simplify(rem)
            assert reduced==0 or min(s.Poly(expand(reduced),e).monoms())[0]>=2,(k,reduced)
            print('PASS shape 1 constant residual',k,flush=True)
        low=s.expand(q.get(0,s.S.Zero)+j)
        for term in s.Add.make_args(low):
            assert term.as_powers_dict().get(e,0)>=-8
        for power in range(-8,1):
            cf=low.coeff(e,power)
            if cf:
                check('shape %d inverse F %d epsilon^%d'%(lam,k,power),cf)
        print('PASS shape',lam,'coefficient epsilon/F',k,flush=True)


def main():
    print('SymPy',s.__version__)
    verify_motion()
    for lam in (0,1):
        check_sources(lam)
    print('All checks passed.')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',str(exc)[:500],file=sys.stderr)
        sys.exit(3)
