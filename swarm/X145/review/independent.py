"""Exact cross-checks from the published maps and implicit root, independent of check.py."""
import sympy as s


def zero(expr):
    if s.cancel(expr) != 0:
        raise AssertionError(s.factor(expr))


def periodic():
    # Pull back the determinant directly. A and C are the cosine and sine
    # coefficients divided by 2, t is magnetic time, l is the pressure contour.
    a, b, d, e, E, N, t, l = s.symbols("a b d e E N t l", real=True)
    x, y = s.symbols("x y", real=True)
    planar = (d + (a-b)*x)**2 + (e - (a+b)*y)**2
    speed2 = planar + 4*a*b*x*x
    f = s.rem(s.expand(speed2), x*x+y*y-1, x)
    A, C = (a-b)*d, -(a+b)*e
    zero(f - ((a+b)**2+d**2+e**2+2*A*x+2*C*y))
    zero((A**2+C**2).expand().subs(e**2, E-(a+b)**2-d**2)
         - ((a+b)**2*(E-(a+b)**2)-4*a*b*d**2))
    u, v = (s.Function(name)(l) for name in ("u", "v"))
    F = E + 2*(u*s.cos(N*t)+v*s.sin(N*t))
    det = s.Matrix([F, F.diff(t)]).jacobian([l, t]).det()
    zero(s.trigsimp(det + 2*N**2*(u*u+v*v).diff(l)))
    print("Periodic pressure: pullback of dF wedge dG = -2N^2 times power derivative")


def shear():
    # No surface inversion. Use coordinates (sigma,tau,zeta) in ambient space.
    # p,q = cos,sin of sigma-S, A,n = cosh,sinh of phase,
    # L,y = cos,sin of tau. w,v are eps times cos,sin of 2 zeta.
    sig, h, w, v, p, q, A, n, L, y, lam = s.symbols(
        "sigma h w v p q A n L y lambda", real=True)
    D = (h+w)/2
    derivs = [{sig: 1, h: 4*sig/h, p: -q, q: p},
              {L: -y, y: L},
              {w: -2*v, v: 2*w, A: w*n, n: w*A}]

    def grad(f):
        return s.Matrix([sum(dx*s.diff(f, x) for x, dx in op.items())
                         for op in derivs])

    # K times each horizontal basis tangent is D/h or iD.
    Xi_cos = -(q*A+s.I*p*n)
    Xi_sin = p*A-s.I*q*n
    K_horizontal = s.I*(L+s.I*y)*Xi_sin/2
    X = s.re((L+s.I*y)*Xi_cos)
    B = s.Matrix([h*s.re(K_horizontal)/D, -X, s.im(K_horizontal)/D])
    level = (X**2+y**2)/2
    zero(B.dot(grad(X)) - (p*p+q*q)*(A*A-n*n)*y*L)
    F = s.expand(K_horizontal*s.conjugate(K_horizontal))/D + X**2/lam**2
    G = B.dot(grad(F))
    point = {A: 1, n: 0, L: 1, y: 0}
    # Tangent vectors are the last two ambient coordinate vectors at this point.
    dlevel = grad(level).xreplace(point)
    for entry in dlevel - s.Matrix([p*q, 0, 0]):
        zero(entry)
    dF, dG = grad(F).xreplace(point), grad(G).xreplace(point)
    zero(dF[1])
    zero(dF[2]-p**2*v/(4*D**2))
    # Only impose cos^2(xi)+sin^2(xi)=1 after both differentiations.
    G_tau = s.cancel(dG[1]).subs(p**2, 1-q**2)
    G_tau = s.rem(s.expand(G_tau), p**2+q**2-1, p)
    zero(G_tau-(q*(1-q**2)*h/(4*D**2)+p*(1-q**2)*sig/(4*D**3)-2*q/lam**2))
    zero(s.limit(G_tau, w, s.oo)+2*q/lam**2)
    # Signed Jacobian in (level,tau,zeta). tau = -lambda z.
    jac = D/(lam*h*dlevel[0])
    b_tau = -X.xreplace(point)/lam**2
    c_tau = -jac*B[2].xreplace(point)
    zero(b_tau/c_tau+2*h*q**2/lam)
    print("Shear: ambient tangents, G_tau limit -2 sin(xi)/lambda^2 and C both signs")


def root():
    # Use z*D with D the root equation derivative, without differentiating X(t).
    # W=x+iy=exp(i d t)*(P+i V), z^d=R*exp(i d t).
    R, U, V, xi, phase, d, j, Pj, c, f = s.symbols("R U V xi phase d j Pj c f")
    den = 1+R**2
    a, b = (1-R**2)/den, 2*R/den
    P, Z = a*U+b*xi, b*U-a*xi
    W, Wbar, rootpow = phase*(P+s.I*V), (P-s.I*V)/phase, R*phase
    zero(W+2*Z*rootpow-Wbar*rootpow**2 - phase*den*(U+s.I*V))
    Nprime_X = 2*Z-2*rootpow*Wbar
    zero(Nprime_X - 2*R*(U+s.I*V)+2*xi)
    # Mode k of z*g' contributes (d+k)K_k. Remove N' and then
    # insert xi = beta - d*b sum Re(K_k exp(i k t))/k.
    K, Q = c*R*Pj/den, f*R/(Pj*den)
    u = d**2*b**2/(2*j)
    plus = (d+j-2*d*R**2/den)*K-u*(K-Q)
    minus_bar = (d-j-2*d*R**2/den)*Q-u*(K-Q)

    def sparse(k):
        return k*(k+d)+(2*k*k-4*d*d)*R**2+k*(k-d)*R**4

    zero(j*den**3*Pj/R*(plus+minus_bar)-c*Pj**2*sparse(j)+f*sparse(-j))
    # For largest absolute active j the coefficient of |zD|^2/den^2 at 2j
    # is the product of the end coefficients, independent of beta.
    top = s.Poly(plus*minus_bar, c, f)
    for powers, scale, expected in [
        ((2, 0), R**4*Pj**2, -2*d**2*(j+d)/j),
        ((0, 2), R**4/Pj**2, 2*d**2*(d-j)/j),
        ((1, 1), R**2, d**2-j**2),
    ]:
        zero(s.cancel(top.coeff_monomial(powers)/scale).subs(R, 0)-expected)
    zero((plus*minus_bar).subs({j: d, Pj: R, f: 0})+4*d**2*c**2*R**6/den**6)
    print("Vacuum: implicit derivative, six monomials and factored top harmonic for all d")


if __name__ == "__main__":
    periodic()
    shear()
    root()
    print("PASS")
