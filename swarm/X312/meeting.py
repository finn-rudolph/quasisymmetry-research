"""Exact limiting polynomials for the spatial meetings of moving P5 conics."""
import sys
import traceback
from pathlib import Path
import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"M185"/"brief"))
from branches import A,r,x,F,D0,D1,PP,VN

u,d,t,s=sp.symbols('u d t s')


def limit(expr,scale,**change):
    f=sp.cancel(scale*expr.subs({A:change["A"],r:change["r"],x:change["x"]}))
    assert sp.denom(f).is_number
    return sp.factor(f.subs(s,0))


def large():
    def lead(p):return sp.factor(limit(p,1,A=1/s,r=r,x=s*t))
    f=lead(s*F)
    formula=12*u**2+4*u*t+8*u-2*t-3
    assert sp.expand(f-formula.subs(u,r**2*t))==0
    assert sp.expand(lead(PP)-t*(r**2*t-sp.Rational(1,2)))==0
    assert lead(VN)==sp.factor((1-2*r**2*t)/4)
    for i,di in enumerate((D0,D1)):
        z=lead(s**2*di)
        g=(2*u-1)*(36*u**2+24*t-5+12*i*(3*u-1))
        assert not sp.expand(z-g.subs(u,r**2*t))
        tau=(5-36*u**2-12*i*(3*u-1))/24
        P=sp.expand(12*formula.subs(t,tau))
        a,b=sp.Rational(27,100),sp.Rational(28,100)
        assert P.subs(u,a)<0<P.subs(u,b)
        assert sp.Poly(P,u).count_roots(a,b)==1
        assert sp.gcd(P,P.diff(u))==1
        assert 0<tau.subs(u,b)<tau.subs(u,a)<a
        assert b<9*tau.subs(u,b)
        print("large A",i,"D",sp.factor(g),"P",P)
        print("  endpoints",P.subs(u,a),P.subs(u,b),"t interval",tau.subs(u,b),tau.subs(u,a))
        print("  signs verified, simple root, 1 < abs(r) < 3, negative slope, V/n positive for active case")


def singular():
    def lead(p):return limit(p,1,A=1+s*d,r=-1/s,x=s*t)
    f=lead(s*F)
    assert not sp.expand(f-24*d*t**2+8)
    for i,di in enumerate((D0,D1)):
        g=lead(s**2*di)
        print("singular",i,"F",f,"D",g)
        assert not sp.expand(g-24*t*((3*i-1)*t-3))
    sol={d:sp.Rational(4,27),t:sp.Rational(3,2)}
    assert f.subs(sol)==g.subs(sol)==0
    mat=sp.Matrix([f,g]).jacobian([d,t]).subs(sol)
    print("  active Jacobian",mat.det(),"slope",lead(PP).subs(sol),"scaled V/n",lead(s*VN).subs(sol))
    assert mat.det()!=0 and lead(PP).subs(sol)==-3 and lead(s*VN).subs(sol)==-sp.Rational(3,4)
    # Pointwise high-spin expansion. z stands for cos(2 theta), w for sqrt(1/h).
    w,z=sp.symbols("w z")
    K=1+sol[d]*w**2+w*sp.sqrt(2*sol[d]+sol[d]**2*w**2)*z
    rate=sp.sqrt((1+w**2/K)**2+w**2*K/sol[t])
    print("  rate/h",sp.series(rate,w,0,4))
    assert sp.series(rate,w,0,4).removeO().expand().coeff(w,2)==sp.Rational(4,3)


def generators():
    a,b,c,h,l,k,z,v=sp.symbols('a b c h lambda k z v',real=True)
    hat=lambda x,y,w:sp.Matrix([[0,-w,y],[w,0,-x],[-y,x,0]])
    # R_y(phi) R_y(phi)^t=1 and the conjugated bounded generator.
    m=sp.Matrix([[sp.cos(v),0,sp.sin(v)],[0,1,0],[-sp.sin(v),0,sp.cos(v)]])
    assert sp.simplify(m*m.T)==sp.eye(3)
    assert sp.simplify(m.diff(v)-m*hat(0,1,0))==sp.zeros(3)
    q=m*hat(b,0,c)*m.T
    assert sp.simplify(q-hat(b*sp.cos(v)+c*sp.sin(v),0,-b*sp.sin(v)+c*sp.cos(v)))==sp.zeros(3)
    p=sp.Matrix([[1,0,0],[0,sp.cos(v),-sp.sin(v)],[0,sp.sin(v),sp.cos(v)]])
    assert sp.simplify(p*hat(0,0,-l)*p.T-hat(0,l*sp.sin(v),-l*sp.cos(v)))==sp.zeros(3)
    assert sp.simplify(p.diff(v)-p*hat(1,0,0))==sp.zeros(3)
    print("Both frame factorizations verified.")


if __name__=="__main__":
    try:
        large()
        singular()
        generators()
        print("PASS. Analytic estimates and the angle statements are in meeting.md.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
