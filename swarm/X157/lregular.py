"""Internal checks for the G=O(x^2+y^2) regular-angle chart in lsurface.md."""
from lrodlead import scaled,subst,modx,conj
from lproject import *
def regular(r):
    rows=polys(r)
    wt=dict(p0=1,t0=1,K=2,r=-2,G=2,iG=-2,H=1,A=4,m=1)
    H=[r.group(f,**wt) for f in rows]
    assert [max(ff) for ff in H]==[2,7,6,3]
    a=H[2][6]
    same(convert(r,a),-288*w*v**2*m**4/e)
    J=scaled(r)
    F=scaled(r,mode=1)
    at={b:0,z:0}
    T=J.jacobian([u,b,z]).subs(at)
    for i in (0,1,2,3):
        assert subst(J[i].subs(at))==0
        for j in range(i):
            assert subst(F[i].subs(at)*T[j,0]-F[j].subs(at)*T[i,0])==0
    print('normal rod, all U,t minors vanish on (6)')
    # Numerator of the rank test after imposing the rod and x^2=1-y^2.
    a=s.Symbol('a')
    Q=subst(T.extract((0,1,3),(0,1,2)).det(method='domain-ge'))
    pp,dd=s.fraction(s.cancel(Q))
    assert len(s.Poly(dd,L,u).terms())==1
    Q1=s.Poly(pp,u)
    assert all(int(m[0])%2==0 for m,c in Q1.terms())
    F1=sum(c*((1+L/4)*a)**(m[0]//2) for m,c in Q1.terms())
    R=s.Poly(s.expand(F1),L)
    gcd=s.gcd_list(R.all_coeffs())
    assert s.Poly(gcd,a).degree()==0
    assert set(R.as_expr().free_symbols) <= {a,L}
    print('normal rod rank, degree and coefficient gcd',R.degree(),gcd)
    # Verify leading B at z=0 as derivative of moment on energy-preserving flow.
    # Here G is an independent coordinate before x^2+y^2=G reduction.
    S=G*u+w*y/2
    E=G+w/4
    D0={x:(2*y-u)*y-w/4,y:(u-2*y)*x,G:-w*x/2,w:2*w*x,u:b/G,b:0}
    deriv=lambda f:s.expand(sum(s.diff(f,k)*q for k,q in D0.items()))
    g0=2*E**2-u*S
    f0=4*(-deriv(g0/w)+2*y*b/w)/(3*w)
    a=deriv(f0).subs({G:1,w:L})-J[0].subs(z,0)
    assert not modx(s.cancel(a).as_numer_denom()[0])
    print('normal B leading moment checked')
    W,V=s.symbols('W V')
    cc=4*(2/V-V)
    F0=-W**3+(4-V**2)*W**2-2*V*cc*W-cc**2
    disc=s.factor(s.discriminant(F0,W))
    same(disc,256*(V**2-2)**2*(3*V**4+52*V**2-108)/V**4)
    g=s.gcd(s.fraction(disc)[0],s.fraction(s.cancel(s.discriminant(F0.diff(W),W)))[0])
    print('discriminant, gcd with derivative discriminant',disc,g)
    assert g and g.is_Rational
def stationary(r):
    c,P,H22,H13,pp=s.symbols('a P H22 H13 p')
    d,piv=s.symbols('d piv')
    h0=3*L**2+16*L-32
    ph=3*e*c-6*e*P+12*H22+36*H13*z/e+72*v*z*z/e**2
    Q=L*(L-8)*pp+e*(4*L**2-8*L+96)+(24*L**2+424*L+640)*x*x+(36*L**2+176*L)*x*z+(21*L**2-80*L)*z*z
    U2=(8*L**2*pp+e*(56*L**2+128*L)+(3*L**3+88*L**2+1440*L+1280)*x*x+(6*L**3+128*L**2+448*L)*x*z+(6*L**3+104*L**2)*z*z)/(8*h0)
    wt=dict(p0=0,t0=1,K=2,r=-2,G=2,iG=-2,H=1,A=3,m=0)
    for sn in [1,-1]:
        results=[]
        for row,deg,factor in [(r.B,2,e),(r.rel['D'],5,1)]:
            tab=r.group(row,**wt)
            assert max(tab)<=deg
            env=dict(K=L,r=1/L,G=1,iG=1,H=sn*(2-L/4)+sn*d*t**2,A=-sn*L*((16+L)*x+(24+L)*z)/16,m=z/e,t0=sn*(1-x*x*t*t/2))
            ans=s.expand(factor*sum(t**(deg-q)*convert(r,P0,**env) for q,P0 in tab.items() if q>=deg-2))
            assert not ans.coeff(t,0) and not ans.coeff(t,1)
            results.append(ans.coeff(t,2))
            # No linear A perturbation affects degree two at these weights.
            env['A']=piv
            AT=convert(r,tab.get(deg-1,r.zero),**env).subs(t,0)
            assert not AT.diff(piv)
        assert results[0].diff(d)!=0 and results[0].diff(d).free_symbols<={L}
        same(results[0].subs(d,U2.subs(pp,ph)),0)
        same(results[1].subs(d,U2.subs(pp,ph)),-sn*Q.subs(pp,ph)/8)
        print('stationary sign',sn,'equations checked')
    LF=L*(2*x+L*(x+z)/2)
    XF=s.factor(-U2-(1+L/8)*x*x-L*x*z/4)
    M=s.factor((16+L)*XF+(8+L)*e+((16+L)*x+L*z)*(2*x-L*(x+z)/4)+LF*(x+z))
    F=-(L**2*(x+z)**2+4*L*e+32*e+128*x*x)/(4*(L+16))
    same(XF.subs(pp,s.solve(M,pp)[0]),F)
    N=40*L**3*x*x+41*L**3*x*z+13*L**3*z*z+L**2*(32*e+476*x*x+320*x*z+28*z*z)+L*(160*e+1792*x*x+384*x*z)+128*e+1536*x*x
    same(M.subs(pp,s.solve(Q,pp)[0]),16*N/((L-8)*h0))
    H=s.cancel(-M*h0)
    print('M',H)
    D=lambda f:s.expand(s.cancel(4*(L+16)*(s.diff(f,x)*F+s.diff(f,z)*e+s.diff(f,L)*LF)))
    ec=s.solve(N.subs(L,1),e)[0]
    f=D(N)
    p1,p2=[s.Poly(s.cancel(ff.subs(L,1).subs(e,ec)),x,z) for ff in (f,D(f))]
    assert p1.is_homogeneous and p2.is_homogeneous and p1.total_degree()==3 and p2.total_degree()==4
    res=s.resultant(p1.as_expr().subs(z,1),p2.as_expr().subs(z,1),x)
    assert p1.as_expr().subs({x:1,z:0})!=0 and res!=0
    print('stationary resultant at L=1',res)
if __name__=='__main__':
    r=Reduced()
    stationary(r)
    regular(r)
    print('L REGULAR PASS')
