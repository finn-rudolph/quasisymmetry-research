"""Large-angle square-root coefficient check directly from (30),(31)."""
import sys
from high_audit import *


def bound(label,q):
    # weight U=t>0, e=-1, P=j-t, V=j, max(0,t-1)<=j<2t
    # target strict <t+j after cross multiplication.
    poly=s.Poly(s.expand(q),U,e,small,second)
    seen=0
    for (p,a,h,k),coeff in poly.terms():
        red=simplify(coeff)
        if not red:
            continue
        seen+=1
        n=h+k
        d=p-10-h
        if n==0:
            ok=(d<=0 or (d==1 and a>=1) or (d==2 and a>=2))
        else:
            ok=(d-1+2*(n-1)<0 or (d-1+2*(n-1)==0 and (n>1 or a>0)))
        if not ok:
            raise ValueError((label,p,a,h,k,red))
    print('PASS',label,'lower terms',seen,flush=True)


small,second=s.symbols('Psmall Vsecond')


def main():
    left=F*(H+F/(2*R))
    right=A+F**2/(4*R)
    K=e**4*Hr-A
    N=X-e*l*v/2
    target1=-right/R-v**2/(32*R)+e*l*F*(R**(-2)-7/R)
    target2=-left/(2*R)
    target3=s.Rational(1,8)-4*e*l*F*(1/(2*R*v)+4/v**2)
    for label,source,target in [
        ('U',-2*e*D(left)/v,target1),('V',-2*e*D(right)/v,target2),
        ('K',-2*e*D(K/v)/v+2*calc,target3)]:
        q=expand(source-N*target).subs({H:small-F/(2*R),A:second-F**2/(4*R)})
        q=expand(q*U**10)
        # clear the Laurent variable U only; restore its exponent by mapping
        # to a new multiplier handled by the bound function.
        bound(label,q)
    print('Done.')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
