"""Rational double-trace certificate with arbitrary slope variation."""
from fractions import Fraction as F
from itertools import product
from barrier import positive,add,diff,mul

PAIRS=[None,"""
-.335559966080 -.254055107460 -.168487909654 0 1.814934866882 .836439568844
-.337955495699 .446061855636 .089259181676 0 -.430972842754 .074629899260
""","""
-.066252809285 -.099385459626 -.066137515952 0 1.518508749036 .791705973213
-.067189541558 .063755760611 -.001570232442 0 -.269510430723 .062182726700
"""]
def verify(p):
    gamma=[None,F('.63'),F('.60613')][p]
    C=p*(p+2)
    B=C*C-4*p*p
    zl=[None,F('.239730762'),F('.090498027')][p]
    zr=[None,F('.834269238'),F('.230207598')][p]
    z0=F(1,C+2*p)
    f=lambda z:1-(2*C-gamma)*z+B*z*z
    if not (z0<zl<zr and f(zl)<0 and f(zr)<0):
        raise ArithmeticError('bounds on roots')
    rows=[tuple(map(F,u.split())) for u in PAIRS[p].strip().splitlines()]
    gap=rows[0][0]-rows[1][0]
    if len(rows)!=2 or gap<=0:
        raise ArithmeticError('jump')
    for i,row in enumerate(rows):
        K,M=row[:3],row[3:]
        if len(row)!=6 or M[0]!=0:
            raise ArithmeticError('endpoint')
        for lam,z in product((F(0),gamma),((z0,zl),(zr,None))[i]):
            def sym(H):
                a,b,c=H
                return (-2*p*a+2*(C-p)*b,(C-p)*c-lam*(a+b),2*(p-lam)*c-2*lam*b)
            Q=(F(12,5),9*lam/10,0) if p==1 else mul(F(1,120),(93,(53*lam+12)/2,2*lam))
            A=add(mul(C-2,K),sym(K),M)
            G=add(mul(-B,K),sym(M),mul(lam-C-2,M))
            positive(mul(-1,G) if z is None else diff(Q,add(A,mul(z,G))))
    print('p',p,'gamma',gamma,'eight inequalities with 9e-6 margin, gap',gap)
for p in (1,2):
    verify(p)
if not 9-15*F('.60613')+F('.60613')**2/4<0:
    raise ArithmeticError('D3 threshold comparison')
print('D3 first threshold strictly below .60613, all tests passed')
