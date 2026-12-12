"""Exact inhomogeneous compatibility, including the order-zero correction."""
from affine_full import *


def formula(lam,sa,sj,sk):
    a=s.symbols('a')
    sign=2*lam-1
    V=4*(1-r)
    j=a+V/4*(V*sk+sa-sj-sign*a/r)
    resid=s.cancel(s.diff(j,r)+s.diff(j,a)*sa-sj-sign*a/r)
    A=s.factor(s.cancel(-resid.subs(a,0)/resid.diff(a)))
    J=s.factor(j.subs(a,A))
    return A,J


def main():
    for lam in [0,1]:
        outer_src=outer(lam)
        coeff=s.Symbol('Csrc')
        A,J=formula(lam,*outer_src)
        print('shape',lam)
        if not lam:
            V=4*(1-r)
            sa,sj,sk=outer_src
            assert s.cancel(s.diff(A,r)-sa)==0
            assert s.cancel(s.diff(J,r)+A/r-sj)==0
            assert s.cancel(s.diff((J-A)/V,r)-sk)==0
            print('A0',s.collect(s.expand(A),e))
            print('J0',s.collect(s.cancel(J),e))
            print('PASS order F^0')
        print('edge obstruction',s.collect(obstruction(lam,*outer_src),e))
        AA=inner(lam)
        print('inverse F obstruction',obstruction(lam,*AA))
        print('C term',obstruction(lam,s.S.Zero,s.S.Zero,-4*(1-r)/r**lam),flush=True)
    print('Done.')


if __name__=="__main__":
    try:
        main()
    except Exception as exc:
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
