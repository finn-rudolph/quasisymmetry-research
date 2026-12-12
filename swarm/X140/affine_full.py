"""Full polynomial-in-epsilon residual at order F^0, affine shapes.
m now denotes the shifted variable m-i epsilon^2/v.
"""
from affine import *
from affine_check import obstruction


def cut(q,lower=0):
    return sum((t for t in s.Add.make_args(s.expand(q)) if t.as_powers_dict().get(F,0)>=lower),s.S.Zero)


def outer(lam):
    a,j=((-8,-10-2/r),(0,6-10/r))[lam]
    A=e*L*F*a
    J=e*L*F*j-I*b*e**3*F/(2*r)
    l=L+I*b*e**2/v
    H=-lam*F/r+(1-2*lam)*J/F
    T=r*H+F
    X=Z
    invN=(1+e*l*v/(2*Z))/Z
    de=e**2*l/Z
    dm=cut((4*I*e**2*Z/v**2-2*e*al/v)*invN-2*I*e*de/v-4*I*e**2/v**2,-1)
    dF=cut(-H-e*l*invN*(v*H/2+F*(v/(4*r)-2)))
    def dot(q):
        return cut(s.diff(q,r)-4*s.diff(q,v)+s.diff(q,F)*dF+s.diff(q,e)*de+s.diff(q,m)*dm)
    dT=cut((-2*A/v+e*l*(3*T-6*Z)+6*I*b*e**3*X/v)*invN,-1)
    dH=cut((dT+e*l*invN*(v*H/2+F*(v/(4*r)-2)))/r,-1)
    RA=-e**2*b*al*v*Z
    srcA=cut(4*e*l*A/Z-2*RA/(v*Z)-dot(A))
    srcJ=cut(H*dT+T*dH-dot(J))
    K=J-A+e*l*v**2*(X-e*l)/(4*r)
    dx=(H-2*Z)*Z-v/4+e*l*v*X/(2*r)
    dz=(H-2*Z)*X+e*l*v*Z/(2*r)
    other=2*l*dx/v-2*I*b*e**2*dz/v**2+3*b*al*e*X/v
    srcK=cut(2*e*l*K/(v*Z)+2*RA/(v**2*Z)+2*e*other*invN-dot(K/v))
    sources=[srcA,srcJ,srcK]
    for q in sources:
        assert vr(cut(q,1))==0
        assert s.Poly(cut(q).coeff(F,0),e).degree()<=6
    return [vr(q.coeff(F,0)) for q in sources]


def inner(lam):
    src=sources(lam)
    return [vr(q.coeff(e,1).coeff(F,-1)/r**lam) for q in src]


def main():
    for lam in [0,1]:
        print('shape',lam,flush=True)
        src=outer(lam)
        for a in range(1,7):
            vv=[s.factor(s.expand(q).coeff(e,a)) for q in src]
            if not any(vv):
                continue
            print('epsilon',a,*vv)
            print('obstruction',obstruction(lam,*vv),flush=True)
        iv=inner(lam)
        print('inner',*iv)
        print('obstruction',obstruction(lam,*iv))
        print('C term',obstruction(lam,s.S.Zero,s.S.Zero,-4*(1-r)/r**lam),flush=True)
    print('Done.')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
