"""Next compatibility equations on either affine large-angle shape."""
import sys
import sympy as s

r,v,F,e,m,b,al,P=s.symbols('r v F e m b al P')
I=s.I
L=b*m
Z=2*F/v


def trunc(q,order):
    out=[]
    for t in s.Add.make_args(s.expand(q)):
        ex=t.as_powers_dict()
        if ex.get(e,0)-ex.get(F,0)<=order:
            out.append(t)
    return sum(out,s.S.Zero)


def vr(q):
    return s.factor(s.cancel(q.subs(v,4*(1-r))))


def sources(lam):
    a,j=((-8,-10-2/r),(0,6-10/r))[lam]
    A=e*L*F*a
    J=e*L*F*j
    H=-lam*F/r+(1-2*lam)*(J-2)/F
    T=r*H+F
    X=Z+r/(2*Z)
    invN=(1-r/(2*Z**2)+e*L*v/(2*Z))/Z
    # scaled arclength divided by r-velocity, dot = d/dr along motion
    de=e**2*L/Z
    dm=4*I*e**2/v**2-2*e*al/(v*Z)
    dF=trunc(-H-e*L*invN*(v*H/2+F*(v/(4*r)-2)),1)
    def dot(q):
        return trunc(s.diff(q,r)-4*s.diff(q,v)+s.diff(q,F)*dF+s.diff(q,e)*de+s.diff(q,m)*dm,2)
    dT=trunc((-2*A/v+e*L*(3*T-6*Z)+6*I*b*e**3*X/v)*invN,3)
    dH=trunc((dT-dF-H)/r,1)  # use exact identity at next degree below
    dH=trunc((dT+e*L*invN*(v*H/2+F*(v/(4*r)-2)))/r,3)
    # omit lower terms of order >= 4
    RA=-e**2*b*al*v*Z
    srcA=trunc(4*e*L*A/Z-2*RA/(v*Z)-dot(A),2)
    srcJ=trunc(H*dT+T*dH-dot(J),2)
    K=J-A+e*L*v**2*(X-e*L)/(4*r)
    dx=(H-2*Z)*Z-v/4+e*L*v*X/(2*r)
    dz=(H-2*Z)*X+e*L*v*Z/(2*r)
    other=-P+b*(-13*m/8+2*m*r/v+2*m*dx/v-2*I*e**2*dz/v**2+3*al*e*X/v)
    srcK=trunc(2*e*L*K/(v*Z)+4*(Z-X)*A/(v**2*Z)+2*RA/(v**2*Z)
               +2*e*other*invN-dot(K/v),2)
    return srcA,srcJ,srcK


def main():
    for lam in [0,1]:
        print('shape',lam,flush=True)
        allsrc=sources(lam)
        for i,source in enumerate(allsrc):
            z=vr(trunc(source,1))
            assert z==0,(lam,i,z)
            for a in range(1,4):
                val=vr(source.coeff(e,a).coeff(F,a-2)*r**(lam*(a-2)))
                print('AJK'[i],a,val,flush=True)
    print('Done.')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
