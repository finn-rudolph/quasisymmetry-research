"""Exact internal coefficient checks for the affine motion proofs."""
import sys
import sympy as sp


def zero(expr):
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    for entry in entries:
        reduced = sp.cancel(sp.expand(entry))
        if reduced != 0:
            raise ValueError(f"nonzero expression {reduced}")


def vec(prefix):
    return sp.Matrix(sp.symbols(f"{prefix}0:3"))


def symmetric(prefix):
    a, b, c, d, e, f = sp.symbols(f"{prefix}0:6")
    return sp.Matrix([[a, d, e], [d, b, f], [e, f, c]])


def frobenius():
    g = vec("g")
    n = sp.Matrix.hstack(vec("a"), vec("b"), vec("c"))
    h = symmetric("h")
    identity = sp.eye(3)
    lhs = sum((h*g).cross(h*n[:,j])[j] for j in range(3))
    coef = sp.Matrix.hstack(*(g.cross(n[:,j]) for j in range(3)))
    zero(lhs - (h.adjugate()*coef).trace())
    v, w, vx, vy, vz, wx, wy, wz = sp.symbols("v w vx vy vz wx wy wz")
    for direction, jac, expected in [
        (sp.Matrix([v,w,1]), sp.Matrix([[vx,vy,vz],[wx,wy,wz],[0,0,0]]),
         [-wx,vy,v*wz-w*vz,vx-wy,v*wx-w*vx-wz,v*wy-w*vy+vz]),
        (sp.Matrix([v,1,w]), sp.Matrix([[vx,vy,vz],[0,0,0],[wx,wy,wz]]),
         [wx,w*vy-v*wy,-vz,wy+w*vx-v*wx,wz-vx,w*vz-v*wz-vy])
    ]:
        coef = sp.Matrix.hstack(*(direction.cross(jac[:,j]) for j in range(3)))
        actual = [coef[j,j] for j in range(3)]
        actual += [coef[j,k]+coef[k,j] for j,k in ((0,1),(0,2),(1,2))]
        zero(sp.Matrix(actual)-sp.Matrix(expected))
    l = sp.Matrix([[vx,vy],[wx,wy]])
    zero((l-sp.trace(l)*identity[:2,:2])*sp.Matrix([v,w])-
         sp.Matrix([w*vy-v*wy,v*wx-w*vx]))
    print("ok  inverse-metric Frobenius coefficients and both normalizations")


def metric_expansion():
    s = symmetric("s")
    x, y, z = vec("u")
    w = sp.Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
    m = s+w
    zero((m.T)**2 + 2*m.T*m + m**2 - 4*s**2 - 2*(s*w-w*s))
    a,b,c,d,e,f = sp.symbols("a b c d e f")
    s = sp.diag(a,b,c)
    h = sp.diag(d,e,f)
    proj = sp.eye(3)-sp.ones(3)/3
    comm = proj*(s*proj*h-h*proj*s)*proj
    det = sp.Matrix([[1,1,1],[a,b,c],[d,e,f]]).det()
    zero(comm[0,1] + det/9)
    t = sp.symbols("t")
    n = sp.Matrix([[0,1,0],[0,0,1],[0,0,0]])
    g = symmetric("G")
    r = sp.eye(3)-t*n+t**2*n**2/2
    p = sp.expand(r*g*r.T)
    for (i,j),degree,multiple in zip(((2,2),(1,2),(0,2),(0,1),(0,0)),
                                     range(5), (1,-1,sp.Rational(1,2),
                                                -sp.Rational(1,2),sp.Rational(1,4))):
        assert sp.degree(p[i,j],t) == degree
        zero(p[i,j].coeff(t,degree)-multiple*g[2,2])
    print("ok  symmetric/skew split, restriction to a tilted plane, length-three Jordan span")


def uniaxial():
    lam,delta,y,u,a,b,c,rho,H = sp.symbols("lambda delta y u a b c rho H")
    factor = lam/(2*delta*(1+lam*y))
    zero(2*delta*(1+lam)*sp.diff(factor,lam) - (1+lam)/(1+lam*y)**2)
    d = c+delta
    K_u = 2*delta*(u-a)*(a+b-u)/b
    defect = sp.expand(2*(rho*u-c)*(d-rho*u)-rho*K_u)
    zero(defect.coeff(u,1)-4*rho*(c-delta*a/b))
    zero(defect.coeff(u,0).subs(c,delta*a/b)+
         2*delta*a*(a+b)*(delta/b-rho)/b)
    zero(((1+lam)*y/(1+lam*y)).diff(y) - (1+lam)/(1+lam*y)**2)
    r, x, f2 = sp.symbols("r x f2")
    quad = (1-r)**2 + 2*x*r*(1-r)+f2*r**2
    zero(
         sp.expand(quad).coeff(r,1)+sp.expand(quad).coeff(r,2)-(f2-1))
    print("ok  two rates, period comparison coefficients and squared-amplitude midpoint")


def oblique():
    b = sp.symbols("b")
    x,y,z = sp.symbols("x y z")
    q = sp.Matrix([x,y,z])
    g_inv = sp.Matrix([[1,0,b],[0,1,0],[b,0,1]])
    u = sp.Function("U")(x,y)
    v = sp.Matrix([u.diff(x),u.diff(y),z])
    tau = 1/(1-b*b)
    alpha = g_inv.inv()*v
    zero(alpha-sp.Matrix([u.diff(x),u.diff(y),0])-tau*(z-b*v[0])*sp.Matrix([-b,0,1]))
    jac = alpha.jacobian(q)
    r = sp.Matrix([v[0]-x]).jacobian(q)
    d = sp.Matrix([[-b,0,1]])
    zero(jac.T-jac+tau*b*(r.T*d-d.T*r))
    zero(q.dot(g_inv.inv()*q) - x*x-y*y-tau*(z-b*x)**2)
    print("ok  oblique gradient one-form and its exterior derivative")


def cubic_coordinate():
    a,b,c,d,Y,Z,J,r,s,t,u = sp.symbols("a b c d y z j R Rp Rpp Rppp")
    expr = (s*J+3*t*Y*Z+u*Y**3-a*(s*Z+t*Y**2)-b*s*Y-c*r-d)
    result = a*Z+b*Y+(c*r+d)/s+t/s*(a*Y**2-3*Y*Z)-u/s*Y**3
    zero(expr.subs(J,result))
    print("ok  change of scalar coordinate in the third derivative equation")


if __name__ == "__main__":
    try:
        frobenius()
        metric_expansion()
        uniaxial()
        oblique()
        cubic_coordinate()
        print("all exact internal coefficient checks passed")
    except Exception as exc:
        print(f"stopped before completion: {exc!r}", flush=True)
        sys.exit(3)
