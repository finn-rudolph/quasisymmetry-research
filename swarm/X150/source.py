"""Mixed source at unit constant pitch, using complex Fourier amplitudes."""
import sympy as sp
r=sp.Symbol('r',positive=True)
u=r**2
A=1+u
B=1+4*u
f=1/A
X,Y,L,E=sp.symbols('X Y L E')
Xp=-A/r-E*A**2/r**3
Ep=r*(u-2)/A**2
# Wave: (F(rY)')'=V r Y
F=r*f**2/B
V=f**2/r*((1+u+4*u**2)/(A*B)+16*u/B**2)
Lp=sp.factor((V*r*Y-F.diff(r)*(Y+r*L)-2*F*L)/(F*r))
def d(g):
    return sp.factor(sp.diff(g,r)+sp.diff(g,E)*Ep+sp.diff(g,X)*Xp+sp.diff(g,Y)*L+sp.diff(g,L)*Lp)
def run():
    Zb=sp.factor(X+r*Xp-u)
    Z=sp.factor(((1+2*u)*(Y+r*L)-4*u*Y)/B)
    P=sp.factor(X-Zb)
    T=sp.factor(Y+Z)
    R=sp.factor(Y-Z)
    Jb=2*r
    Jw=sp.factor(L+R/r)
    Wb=sp.factor(2*r*P+2*r-A*Jb)
    Ww=sp.factor(2*r*T-A*Jw)
    Ub=sp.factor(2*r*P-u*Jb)
    Uw=sp.factor(2*r*Y-u*Jw)
    Zrb=sp.factor(P+r*d(Zb))
    Zrw=sp.factor(-T+r*d(Z))
    assert sp.cancel(-Zrb*f-d(f*Ub))==0
    assert sp.cancel(-Zrw*f-d(f*Uw))==0
    assert sp.cancel(Wb-Ub)==0 and sp.cancel(Ww+Uw)==0
    print("first modes OK")
    # Choose J_m=W_m=0
    x=sp.factor((-2*R-4*P*T+Wb*Jw+Ww*Jb)/(2*r))
    Jsrc=sp.factor(R + r*Jw+((Xp+d(Zb))*R+P*(L+d(Z)))/r)
    z=sp.factor((r*d(x)+x+r*Jsrc)/2)
    Um=sp.factor(r*(2*x-2*z)+2*P*T-Ub*Jw-Uw*Jb)
    Zrm=sp.factor(-z+r*d(z)+P*(L+d(Z))+T*(d(Zb)-Xp)-Zrb*Jw-Zrw*Jb)
    Cm=sp.factor(-2*Zrm*f-d(f*Um))
    formula=(4*(u*(6*u+1)*L-4*r*(2*u**2+7*u+2)*Y)/(A**2*B)
             +4*E*((3*u-1)*L-4*A*(u+2)*Y/r)/(A*B))
    assert sp.cancel(Cm-formula)==0
    print("Mixed source in matching.md agrees at general radius")
    m=1/r+r+16*r/B
    delta=F*(m.diff(r)+m*m)+F.diff(r)*m-V
    assert sp.cancel(delta-r*(4*u**3+13*u**2-3*u+40)/(A**3*B**2))==0
    assert sp.expand(4*B*(2*u**2+7*u+2)-(6*u+1)*u*(B+16))==8*u**3+14*u**2+43*u+8
    print("Wave barrier and negative endpoint sign polynomials agree")
    # singular cancellations at the axis for the regular wave
    c,e=sp.Rational(7,2),sp.Symbol("e")
    series={E:-u+sp.Rational(5,4)*u**2,Y:1+c*u+e*u**2,L:2*c*r+4*e*r**3}
    assert Lp.subs(series).limit(r,0)==2*c
    assert x.subs(series).series(r,0,1).removeO()==0
    assert (z-x).subs(series).series(r,0,3).removeO()==0
    assert formula.subs(series).series(r,0,5).removeO()==-16*r**3
    print("The source starts with -16 r^3 and the chosen displacement has the regular axis form")
if __name__=='__main__':
    run()
