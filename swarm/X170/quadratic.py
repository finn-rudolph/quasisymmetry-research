"""Symbolic checks for the quadratic drift identities in vacuum.md.

Run with SW_MEM_GB=1 swarm/sw run X170 swarm/X170/quadratic.py.
All coordinates below are dimensionless.
"""
import sympy as s

def meridional_checks():
    R,Z,n = s.symbols("R Z n",positive=True)
    p=n**2
    f,g = [s.Function(h)(R,Z) for h in ("f","g")]
    def grad(h):
        return s.Matrix([h.diff(R),h.diff(Z)])
    def velocity(h):
        return R**2*grad(h)
    def replace_zz(y):
        return y.subs({h.diff(Z,2):-h.diff(R,2)-h.diff(R)/R+p*h/R**2 for h in (f,g)}).applyfunc(s.simplify)
    a,b = velocity(f),velocity(g)
    commutator=b.jacobian([R,Z])*a-a.jacobian([R,Z])*b
    J=s.det(s.Matrix.hstack(grad(f),grad(g)))
    H=-R**3*J/(2*n)
    Y=n*(f*b-g*a)/2+commutator/(2*n)
    check=replace_zz(s.Matrix([-Y[1],Y[0]])/R-grad(H))
    print("i_return omega - dH =",check.T)
    assert check.is_zero_matrix
    def L(h):
        return h.diff(R,2)+h.diff(Z,2)+h.diff(R)/R-p*h/R**2
    W=R*f.diff(R)+p*f
    check=(L(W)-R*L(f).diff(R)-(p+2)*L(f)+2*f.diff(Z,2)).expand().simplify()
    print("commuting L past W, residual =",check)
    assert check==0

def thin_circle_check():
    # Restrict to v=1, x=w+1, T=x**(1-2*p). y=a+b*T in the (a,b) basis.
    x,p,T,c1,c2=s.symbols('x p T c1 c2',positive=True)
    y=s.Matrix([1,T])
    A=4*p*(p+2)/3
    B=10*p/(4*p+1)
    def D(V):
        return V.diff(x)+(1-2*p)/x*T*V.diff(T)
    yw=D(y)
    yv=-2*p/x*y-yw
    yww=D(yw)
    ywv=D(yv)
    yvv=s.Matrix([A,B*T])/x**2+s.Matrix([c1,c2])/s.sqrt(x)
    ywvv=D(yvv)
    assert (ywv-2*p/x**2*y).applyfunc(s.simplify).is_zero_matrix
    assert (ywvv+yvv/(2*x)-p*yv/x**2+4*p*y/x**3).applyfunc(s.simplify).is_zero_matrix
    def det(Y,Z):
        return Y[0]*Z[1]-Y[1]*Z[0]
    J=det(yw,yv)
    H=x**3*J
    Hv=3*x**2*J+x**3*(det(ywv,yv)+det(yw,yvv))
    # Delta_* = 4 partial_w partial_v - (2/x)(partial_w+partial_v)
    dH=4*D(Hv)-2/x*(D(H)+Hv)
    assert s.factor(H+2*T*p*x*(2*p-1))==0
    target=-16*p*(p-1)*(2*p-1)*(2*p+1)*T/(3*x)-8*c1*(p-1)*(2*p-1)*T*s.sqrt(x)
    assert s.factor(dH-target)==0
    print("thin H, normalized by omitting -2i/8 =",s.factor(H))
    print("thin Delta_* H, leading coefficient of T/x =",s.factor(dH.subs({c1:0,c2:0})*x/T))
    print("thin Delta_* H, rest =",s.factor(dH-dH.subs({c1:0,c2:0})))

if __name__=="__main__":
    meridional_checks()
    thin_circle_check()
    print("ALL OK")
