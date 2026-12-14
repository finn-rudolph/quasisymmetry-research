"""Reconstruct positive pairs from curvature, determinant, force. No lane imports."""
import sympy as s

I = s.I
J = s.Matrix([[0, -1], [1, 0]])
x, lam = s.symbols("x la")
d, W, e, V = s.symbols("d W e V")
X, Xr, L, Y, Yr = s.symbols("X Xr L Y Yr")
rad = s.Matrix([1, 0])


def mode(k, n, h, l, hr, lr):
    # Coefficients after removal of r^-2 (Jacobian) or r^-1 (acceleration).
    u = s.Matrix([h, -I*l])
    grad = s.Matrix.hstack(s.Matrix([hr, -I*lr]) - u, (J-I*k*s.eye(2))*u)
    return grad, (J+I*n*s.eye(2))**2*u


def first(p, D, Z):
    H = (Z-D)/(p*(p+3))
    Hp = D+p*H
    Hpp = p**2*H-lam*Z
    A, b = mode(p, 1, H, Hp/p, Hp, Hpp/p)
    force = b-A.T*rad+s.Matrix([(Hpp+p*(p+2)*Hp+lam*Z)/p**2, -I*Z/p])
    assert all(u.expand()==0 for u in force) and A.trace().expand()==0
    return A, b


def sources(p, q):
    A, a = first(p, d, W)
    B, b = first(q, e, V)
    k = p+q
    C, c = mode(k, 2, X, L, Xr, 0)
    # Free L' drops out when transposed against the radial seed.
    vol = (s.eye(2)+x*A+x*B+x**2*C).det().expand().coeff(x, 2)
    for G in (A, B):
        vol -= G.det()
    force = c-C.T*rad+A.T*b+B.T*a + 4*s.Matrix([Yr+lam*Y, -I*k*Y])/k**2
    v = s.solve([vol, *force], [Xr, Yr, L])
    gamma = k*(k+4)/s.Integer(4)
    T = s.expand(v[Xr]+gamma*X-Y)
    U = s.expand(v[Yr]+(gamma*gamma-k*k)*X-(gamma-lam)*Y)
    assert not (T.free_symbols | U.free_symbols) & {X, Y}
    return T, U


def square(p, T, U):
    C = p*(p+2)
    t, u = [s.expand(f.subs({e:d,V:W})/2) for f in (T, U)]
    # Find a quadratic gauge, preserving zero trace at W=0, that
    # puts all forcing in the first equation, as in wide (2).
    def deriv(f):
        return (-p*d-lam*W)*f.diff(d)+((C-p)*d+(p-lam)*W)*f.diff(W)-2*f
    a,b,c,h,j = v = s.symbols("a b c h j")
    P, Q = a*d*d+b*d*W+c*W*W, h*d*W+j*W*W
    rhs = deriv(Q)-(C-lam)*Q+(C*C-4*p*p)*P-u
    ans, = s.solve(s.Poly(rhs, d,W,lam).coeffs()+[c], v, dict=True)
    # The added term in X must be regular at the centre.
    assert ans[c] == 0
    test = (t-deriv(P)-C*P+Q).subs(ans).expand()
    desired = {1:(12*d*d+9*lam*d*W)/5, 2:(93*d*d+(53*lam+12)*d*W+2*lam*W**2)/120,
               3:(88*d*d+(39*lam+16)*d*W+2*lam*W**2)/189}
    assert (test-desired[p]).expand()==0
    print("gauge", s.factor(P.subs(ans)), s.factor(Q.subs(ans)), "form", s.factor(test))


for p,q in ((1,1),(2,2),(3,3),(1,2),(1,3),(2,3)):
    T,U = sources(p,q)
    print(p,q,s.factor(T),s.factor(U))
    if p==q:
        square(p,T,U)
print("PASS")
