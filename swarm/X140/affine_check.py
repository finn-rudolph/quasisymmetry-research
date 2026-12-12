"""Compatibility of the three equations for the next correction."""
from affine import *


def obstruction(lam,sa,sj,sk,print_a=False):
    a=s.symbols('a')
    sign=2*lam-1
    w=4*(1-r)
    j=a+w/4*(w*sk+sa-sj-sign*a/r)
    resid=s.cancel(s.diff(j,r)+s.diff(j,a)*sa-sj-sign*a/r)
    A=s.factor(s.cancel(-resid.subs(a,0)/resid.diff(a)))
    if print_a:
        print('A',A)
    return s.factor(s.cancel(A.diff(r)-sa))


def main():
    for lam in [0,1]:
        print('shape',lam,flush=True)
        src=sources(lam)
        for a in range(1,4):
            vals=[vr(q.coeff(e,a).coeff(F,a-2)*r**(lam*(a-2))) for q in src]
            result=obstruction(lam,*vals,print_a=True)
            print(a,'residue',s.collect(result,P),flush=True)
        print('C term',obstruction(lam,s.S.Zero,s.S.Zero,-4*(1-r)/r**lam))
    print('Done.')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
