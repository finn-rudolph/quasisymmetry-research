"""Limits at k=infinity in the algebraic moving-angle case, B nonzero."""
from shift_angle import sp,setup


def check():
    S,V=setup()
    a,q,l,t,y,c,B,H,x=V
    m=sp.Symbol('M')
    b=a-m
    def value(k,a0,beta,Y,cc,xx=0):
        return sp.factor(S[k].subs({q:b,l:(m-b*(1-xx))*b,x:xx,y:Y,c:cc,B:beta}).subs(a,a0))
    for k in S:
        print(k,'pole t small Y',value(k,1-m/2,0,0,0))
        print(k,'pole t Y=-4',value(k,1,0,-4,0))
        print(k,'m=-2 Y=residue',sp.factor(value(k,1,2*y+8,y,-2).subs(m,-2)))
        print(k,'m positive bounded ratio',value(k,-m/2,-4*m,0,1,1))
        print(k,'m positive slope',sp.factor(sp.diff(value(k,-m/2,-4*m,0,c,1),c)))
    assert not sp.expand(value('R',1-m/2,0,0,0)+16*(m**2-3*m+3))
    assert not sp.expand(value('R',-m/2,-4*m,0,1,1)+8*(m-2)**2*(m+1)*(m+2))
    for A0,Y0 in [(0,0),(1-m/2,0),(1,-4)]:
        print('s equation t^2=1',A0,Y0,value('l',A0,0,Y0,1,1))
    print('s equation t pole with q=1',value('l',1,0,y,0).subs(m,0))
    # at m=1, eps first correction of v=E log P, order k^-z
    # E P/P=v,  a= B/8,  B'/B=-2a-v
    # q=a-v, l=E q+v q for t=1
    z,r,w=sp.symbols('z r w')
    A=-sp.Rational(1,2)+r*w
    v=1+w
    Q=A-v
    L=-z*w*(r-1)+v*Q
    for k in ['R','N']:
        f=sp.expand(S[k].subs({a:A,q:Q,l:L,x:1,B:8*A,y:0}))
        u=sp.factor(f.coeff(c,1).coeff(w,1))
        if k=='R':
            assert f.subs({w:0,c:1})==-48
            assert not sp.cancel(u.subs(r,-1/(2*(z+1)))+4*(z-2))
        print(k,'limit',f.subs({w:0,c:1}),'first',u,'using B',sp.factor(u.subs(r,-1/(2*(z+1)))))


if __name__=='__main__':check()
