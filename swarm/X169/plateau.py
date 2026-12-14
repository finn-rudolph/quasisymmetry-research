"""Explore a long constant-slope interval at a simple zero, numerical double data."""
import numpy as np
from math import sqrt
def coeffs(p,ll):
    C=p*(p+2); A=C**2-p**2; B=C**2-4*p**2
    den=p**3*(p+3)*(p+4)
    AA=2*(p**4+3*p**3+8*p**2+9*p+3)/den
    BB=(4*p**3-4*p+(3*p**3+11*p**2+16*p+6)*ll)/den
    CC=2*p*(p-1)*ll/den
    return np.array([AA,BB,CC])
def plateau(p,ll):
    C=p*(p+2); A=C**2-p**2; B=C**2-4*p**2
    v=(-ll+sqrt(ll**2+16*p**2-4*C*ll))/2
    l=C-2-B/(v+C)
    dw=ll+2*v
    # t'=-pt-lam W, W'=(p-lam)W+(C-p)t, (-FP)=A t^2+B Wt+C W^2
    D=np.array([[-2*p,C-p,0],[-2*ll,-ll,2*(C-p)],[0,-ll,2*(p-ll)]])
    # Dividing the inner -F source primitive by m at x1, and the outer integral extending to the far right
    # by w(1)m(1). Should use only when l>ll; w*m decays fast enough for the forward integral.
    d=coeffs(p,ll)
    a=np.linalg.solve(l*np.eye(3)+D,d)
    f=np.linalg.solve((dw-l)*np.eye(3)-D,d)
    return v,l-ll,a[0],f[0],(a[0]+f[0])/dw
if __name__=='__main__':
    for p in (1,2,3,4,5,6,10,20,50,100):
        C=p*(p+2); l0=2*p**2/(C+sqrt(C*C-p*p))
        print('p',p,'ll','v','l-ll','adj0','forw','tot')
        for ll in (l0,.6,.63,.8,1):
            if l0>ll:continue
            print('  ',*(f'{n:.7g}' for n in [ll,*plateau(p,ll)]))
