"""M295: exact checks for result.md.

(1) Theorem K1 (one line-time harmonic).  X = x0(y) + a(y) cos(tau) + b(y) sin(tau), B o X = X_tau/|X_tau|^2,
    class K: X_i.X_tau = beta_i |X_tau|^2 and det(X_1, X_2, X_tau) = mu |X_tau|^2.  We check the Fourier
    coefficients in tau that the proof uses, with all vectors generic symbols at one point.
(2) The sphere-tangent profile family B = grad psi x x, psi = Re(exp(-i Theta(rho)) G(xi))/rho,
    xi = (x + i y)/(rho + z): div B = 0 and curl B = lambda B with lambda = +-Theta'(rho), for
    G in {xi^2, log(xi) + xi/3, 1/(xi - 2)} and Theta an undetermined function (checked on its jets).
(3) Conformal Killing fields: for xi_c = 2 (a.x) x - |x|^2 a + s x + w cross x + t, B = xi_c/|xi_c|^2 has
    curl B x B = 0, and div B = (div xi_c / 3)/|xi_c|^2 (so div-free iff xi_c is Killing).
Exit status 0 iff every check passes.
"""
import sys
import sympy as sp

ok = True


def check(name, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + name)
    ok = ok and bool(cond)


# ---------------------------------------------------------------- (1)
tau = sp.symbols("tau", real=True)


def vec(n):
    return sp.Matrix(sp.symbols(f"{n}1:4", real=True))


a, b, ai, bi, x0i = vec("a"), vec("b"), vec("ai"), vec("bi"), vec("x0i")
beta = sp.symbols("beta", real=True)
Xt = -a * sp.sin(tau) + b * sp.cos(tau)
Xi = x0i + ai * sp.cos(tau) + bi * sp.sin(tau)
h = (Xt.T * Xt)[0]
E = sp.expand((Xi.T * Xt)[0] - beta * h)


def four(e, n, kind):
    f = sp.cos(n * tau) if kind == "c" else sp.sin(n * tau)
    norm = 2 * sp.pi if n == 0 else sp.pi
    return sp.simplify(sp.integrate(sp.expand(e * f), (tau, 0, 2 * sp.pi)) / norm)


A = (a.dot(a) + b.dot(b)) / 2
C = (b.dot(b) - a.dot(a)) / 2
S = -a.dot(b)
dC = b.dot(bi) - a.dot(ai)          # d_i C
dS = -(ai.dot(b) + a.dot(bi))       # d_i S
check("K1: |X_tau|^2 = A + C cos 2tau + S sin 2tau", sp.simplify(h - (A + C * sp.cos(2 * tau) + S * sp.sin(2 * tau))) == 0)
check("K1: first harmonics of X_i.X_tau are b.x0_i and -a.x0_i",
      sp.simplify(four(E, 1, "c") - b.dot(x0i)) == 0 and sp.simplify(four(E, 1, "s") + a.dot(x0i)) == 0)
check("K1: mean gives beta_i = (b.a_i - a.b_i)/(2A)",
      sp.simplify(four(E, 0, "c") - ((b.dot(ai) - a.dot(bi)) / 2 - beta * A)) == 0)
check("K1: cos 2tau coefficient is -d_i S/2 - beta_i C", sp.simplify(four(E, 2, "c") - (-dS / 2 - beta * C)) == 0)
check("K1: sin 2tau coefficient is  d_i C/2 - beta_i S", sp.simplify(four(E, 2, "s") - (dC / 2 - beta * S)) == 0)
check("K1: no third harmonic in X_i.X_tau", four(E, 3, "c") == 0 and four(E, 3, "s") == 0)
# consequence: d_i(C^2 + S^2) = 2 C d_i C + 2 S d_i S = 4 beta_i C S - 4 beta_i S C = 0 (by the last two lines)
bC, bS = sp.symbols("bC bS")
check("K1: d_i(C^2+S^2) = 0 when d_i S = -2 beta_i C and d_i C = 2 beta_i S",
      sp.simplify(2 * bC * (2 * beta * bS) + 2 * bS * (-2 * beta * bC)) == 0)

# volume condition with centre curve of curvature kappa (Bishop frame): det = (1 - kappa.w) det2(w_u, w_tau)
ka, kb, D0, Dc, Ds, mu = sp.symbols("kappa_a kappa_b D0 Dc Ds mu", real=True)
lhs = sp.expand((1 - ka * sp.cos(tau) - kb * sp.sin(tau)) * (D0 + Dc * sp.cos(2 * tau) + Ds * sp.sin(2 * tau)))
c3, s3 = four(lhs, 3, "c"), four(lhs, 3, "s")
check("K1: third harmonics of the volume are -(ka Dc - kb Ds)/2 and -(ka Ds + kb Dc)/2",
      sp.simplify(c3 + (ka * Dc - kb * Ds) / 2) == 0 and sp.simplify(s3 + (ka * Ds + kb * Dc) / 2) == 0)
check("K1: they vanish together iff (ka^2 + kb^2)(Dc^2 + Ds^2) = 0",
      sp.simplify(4 * (c3**2 + s3**2) - (ka**2 + kb**2) * (Dc**2 + Ds**2)) == 0)
c1 = four(lhs.subs({Dc: 0, Ds: 0}), 1, "c")
s1 = four(lhs.subs({Dc: 0, Ds: 0}), 1, "s")
check("K1: with Dc = Ds = 0 the first harmonics are -ka D0, -kb D0", sp.simplify(c1 + ka * D0) == 0 and sp.simplify(s1 + kb * D0) == 0)
# in-plane 2x2 determinant of w = a cos + b sin (planar)
a1, a2, b1, b2, au1, au2, bu1, bu2 = sp.symbols("a1 a2 b1 b2 au1 au2 bu1 bu2", real=True)
w_u = sp.Matrix([au1 * sp.cos(tau) + bu1 * sp.sin(tau), au2 * sp.cos(tau) + bu2 * sp.sin(tau)])
w_t = sp.Matrix([-a1 * sp.sin(tau) + b1 * sp.cos(tau), -a2 * sp.sin(tau) + b2 * sp.cos(tau)])
det2 = sp.expand(w_u[0] * w_t[1] - w_u[1] * w_t[0])
check("K1: det2(w_u, w_tau) has harmonics 0 and 2 only",
      all(four(det2, n, kd) == 0 for n in (1, 3) for kd in ("c", "s")))

# ---------------------------------------------------------------- (2)
x, y, z = sp.symbols("x y z", real=True)
rho = sp.sqrt(x**2 + y**2 + z**2)
xi = (x + sp.I * y) / (rho + z)
pos = sp.Matrix([x, y, z])
t0, t1, t2, t3 = sp.symbols("t0 t1 t2 t3", real=True)


def curl(Bv):
    return sp.Matrix([sp.diff(Bv[2], y) - sp.diff(Bv[1], z), sp.diff(Bv[0], z) - sp.diff(Bv[2], x),
                      sp.diff(Bv[1], x) - sp.diff(Bv[0], y)])


# test points with rational rho; Theta is a generic 3-jet at rho0 (curl B sees Theta up to second order)
points = [({x: sp.Rational(2, 7), y: sp.Rational(3, 7), z: sp.Rational(6, 7)}, 1),
          ({x: sp.Rational(-4, 3), y: sp.Rational(4, 3), z: sp.Rational(2, 3)}, 2)]
pt = points[0][0]
pp, qq = x / (rho + z), y / (rho + z)          # xi = pp + i qq (stereographic coordinate), written in real form
den = (pp - 2) ** 2 + qq**2
families = [("xi^2", pp**2 - qq**2, 2 * pp * qq),
            ("log xi + xi/3", sp.log(x**2 + y**2) / 2 - sp.log(rho + z) + pp / 3, sp.atan(y / x) + qq / 3),
            ("1/(xi-2)", (pp - 2) / den, -qq / den)]
for name, u, v in families:
    for P, r0 in points:
        Theta = t0 + t1 * (rho - r0) + t2 * (rho - r0) ** 2 / 2 + t3 * (rho - r0) ** 3 / 6
        psi = (sp.cos(Theta) * u + sp.sin(Theta) * v) / rho
        grad = sp.Matrix([sp.diff(psi, sv) for sv in (x, y, z)])
        Bv = grad.cross(pos)
        divB = sum(sp.diff(Bv[i], sv) for i, sv in enumerate((x, y, z)))
        J = curl(Bv)
        dv = sp.simplify(divB.subs(P))
        JxB = [sp.simplify(c.subs(P)) for c in J.cross(Bv)]
        lam2 = sp.simplify((J.dot(J) / Bv.dot(Bv)).subs(P))
        check(f"sphere family, G = {name}, rho0 = {r0}: div B = 0 for all jets of Theta", dv == 0)
        check(f"sphere family, G = {name}, rho0 = {r0}: curl B x B = 0 for all jets of Theta",
              all(c == 0 for c in JxB))
        check(f"sphere family, G = {name}, rho0 = {r0}: |curl B|^2/|B|^2 = Theta'(rho0)^2",
              sp.simplify(lam2 - t1**2) == 0)

# ---------------------------------------------------------------- (3)
av, wv, tv = vec("A"), vec("W"), vec("T")
s = sp.symbols("s", real=True)
xc = 2 * av.dot(pos) * pos - pos.dot(pos) * av + s * pos + wv.cross(pos) + tv
n2 = xc.dot(xc)
Bc = xc / n2
num = {sy: sp.Rational(v) for sy, v in zip(list(av) + list(wv) + list(tv) + [s],
                                           ["2/3", "-1/2", "1/5", "1/4", "3/2", "-2/3", "1/7", "-3/4", "5/6", "2/5"])}
JxB = sp.simplify((curl(Bc).cross(Bc)).subs(num).subs(pt))
check("conformal Killing field: (curl B) x B = 0 for B = xi_c/|xi_c|^2 (rational test point, all 10 parameters)",
      JxB == sp.zeros(3, 1))
divxc = sum(sp.diff(xc[i], sv) for i, sv in enumerate((x, y, z)))
divB = sum(sp.diff(Bc[i], sv) for i, sv in enumerate((x, y, z)))
check("conformal Killing field: div B = (div xi_c/3)/|xi_c|^2 identically", sp.simplify(divB - divxc / (3 * n2)) == 0)

print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
