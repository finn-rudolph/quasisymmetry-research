"""X175 statement referee. Exact checks of what statement 19 and the witness of 17 say.

Run from the checkout:
SW_CORES=0-3 SW_MEM_GB=4 SW_TIMEOUT=3000 swarm/sw run X175 -u swarm/X175/review/rows_check.py

A. The definitions of QS/Defs/DiskPolynomial, PressureSources, PressureShape and PressureRows,
   transliterated from the Lean text. A coefficient function of arclength is an exact rational
   power series in l with tracked precision (flint.fmpq_series), so `D` is the true derivative.
   Checked on random rational data with free shear, pressure jets, c03 and all six pairs:
   the solved shape kills the three residuals, the degree-zero curl is Riccati, RatesOn is
   Riccati, and every clause of `HasIncrementsOn` (direct, pivot, eleven increments).
B. The ten rows `Q`, `C` of the Lean at l = 0 against the rows of swarm/X162/cartesian.py
   (`raw(top=5)`, both regimes of level6.py), evaluated at the same random rational jets.
C. The fields of `DefiniteBoozerDisk_witness` for both signs, in Cartesian coordinates (sympy).

Products of disk polynomials are cut above total degree 6. Only parts of degree at most 5 are
read (6 for `longitudinal`), and a part of a product depends only on parts of no higher degree.
"""
import random
import sys
import time
import traceback
from flint import fmpq, fmpq_series, ctx

CAP = 24
CUT = 6
ctx.cap = CAP
random.seed(175)
passed = 0


def const(c):
    return fmpq_series([fmpq(c)])


ZERO, ONE = const(0), const(1)


def rat(lo=1, hi=9, den=7):
    return fmpq(random.choice([-1, 1])*random.randint(lo, hi), random.randint(1, den))


def series(lead=None, terms=16):
    c = [rat() for _ in range(terms)]
    if lead is not None:
        c[0] = lead
    return fmpq_series(c)


def vanishes(f, need=1):
    assert f.prec >= need, f.prec
    return all(c == 0 for c in f.coeffs())


# ---- QS/Defs/DiskPolynomial.lean -------------------------------------------------------

def add(f, g):
    h = dict(f)
    for e, c in g.items():
        h[e] = h[e] + c if e in h else c
    return h


def neg(f):
    return {e: -c for e, c in f.items()}


def sub(f, g):
    return add(f, neg(g))


def mul(f, g):
    h = {}
    for (a, b), c in f.items():
        for (i, j), d in g.items():
            if a + b + i + j <= CUT:
                e = (a + i, b + j)
                h[e] = h[e] + c*d if e in h else c*d
    return h


def axial(f):
    return {(0, 0): f}


def scalar(r):
    return axial(const(r))


def power(f, a):
    h = scalar(1)
    for _ in range(a):
        h = mul(h, f)
    return h


u, v = {(1, 0): ONE}, {(0, 1): ONE}
q = add(mul(u, u), mul(v, v))


def coeff(f, i, j):
    return f.get((i, j), ZERO)


def degree_part(f, m):
    return {e: c for e, c in f.items() if e[0] + e[1] == m}


def through(f, m):
    return {e: c for e, c in f.items() if e[0] + e[1] <= m}


def du(f):
    return {(i - 1, j): const(i)*c for (i, j), c in f.items() if i}


def dv(f):
    return {(i, j - 1): const(j)*c for (i, j), c in f.items() if j}


def R(f):
    return sub(mul(u, dv(f)), mul(v, du(f)))


def D(f):
    return {e: c.derivative() for e, c in f.items()}


def integral_v(f):
    return {(i, j + 1): c/const(j + 1) for (i, j), c in f.items()}


# ---- QS/Defs/PressureProfiles.lean and TransportPairs.lean -----------------------------

class Data:
    """PressureData: b, n, I2, I4, I6, j2, j4, pp, pp2, pp4, k, tau, sigma, modes[(j, m)] = (a, b)."""

    def __init__(self, **kw):
        self.__dict__.update(kw)
        self.memo = {}

    def without(self, r):
        d = Data(**{s: w for s, w in self.__dict__.items() if s != "memo"})
        d.modes = {e: w for e, w in self.modes.items() if e[0] != r}
        return d

    def x(self):
        return -const(self.n)*self.sigma

    def pD(self):
        return self.k.derivative()/self.k + self.x()

    def Yc(self):
        return self.tau - const(self.I2) + const(self.n)/(self.k*self.k)

    def riccati(self):
        """Left side minus right side of RiccatiOn."""
        ksq = self.k*self.k
        return (const(2)*self.tau + ksq*self.sigma.derivative()
                + const(self.n)*(ONE/ksq + ksq*(ONE + self.sigma*self.sigma)) - const(2*self.I2))

    def rate(self):
        """Second equation of RatesOn, left minus right."""
        ksq, x, n = self.k*self.k, self.x(), const(self.n)
        return x.derivative() - (x*x + n*n*(ONE - ONE/(ksq*ksq)) + const(2)*n*self.Yc()/ksq)


def slot(j, m):
    return 1 <= m <= j and j % 2 == m % 2


def memo(f):
    def g(d, *a):
        key = (f.__name__,) + a
        if key not in d.memo:
            d.memo[key] = f(d, *a)
        return d.memo[key]
    return g


# ---- QS/Defs/PressureSources.lean ------------------------------------------------------

@memo
def strength(r):
    f = add(scalar(1), u)
    for m in range(2, 6):
        for j in range(m + 1):
            f = add(f, mul(mul(scalar(r.b[(m - j, j)]), power(u, m - j)), power(v, j)))
    return f


@memo
def inv_strength_sq(r):
    f = {}
    for a in range(6):
        f = add(f, mul(scalar((-1)**a*(a + 1)), power(sub(strength(r), scalar(1)), a)))
    return through(f, 5)


def angular(r):
    return add(add(scalar(r.I2), mul(scalar(r.I4), q)), mul(scalar(r.I6), power(q, 2)))


def speed(r):
    return add(add(scalar(r.n), mul(scalar(r.j2), q)), mul(scalar(r.j4), power(q, 2)))


def pressure_slope(r):
    return add(add(scalar(r.pp), mul(scalar(r.pp2), q)), mul(scalar(r.pp4), power(q, 2)))


def mean2(s):
    return mul(scalar(fmpq(1, 2)), axial(coeff(s, 2, 0) + coeff(s, 0, 2)))


def mean4(s):
    return mul(scalar(fmpq(1, 8)), add(add(mul(scalar(3), axial(coeff(s, 4, 0))), axial(coeff(s, 2, 2))),
                                       mul(scalar(3), axial(coeff(s, 0, 4)))))


@memo
def combined(r):
    inv = inv_strength_sq(r)
    h2 = sub(scalar(1), mul(scalar(r.pp/2), q))
    mu2 = mean2(mul(inv, h2))
    h4 = add(h2, mul(mul(scalar(fmpq(1, 4)),
                         sub(scalar(2*r.j2*r.I2 - r.pp2), mul(scalar(r.pp), mu2))), power(q, 2)))
    mu4 = mean4(mul(inv, h4))
    return add(h4, mul(mul(scalar(fmpq(1, 6)),
                           sub(sub(scalar(2*r.j2*r.I4 + 4*r.j4*r.I2 - r.pp4), mul(scalar(r.pp), mu4)),
                               mul(scalar(r.pp2), mu2))), power(q, 3)))


@memo
def longitudinal(r):
    return through(sub(combined(r), mul(mul(speed(r), q), angular(r))), 6)


@memo
def density(r):
    return through(mul(inv_strength_sq(r), combined(r)), 5)


def angular_inverse(f):
    f1, f2, f3, f4 = (degree_part(f, i) for i in (1, 2, 3, 4))
    g = sub(neg(R(f1)), mul(scalar(fmpq(1, 4)), R(f2)))
    g = sub(g, mul(scalar(fmpq(1, 9)), add(mul(scalar(10), R(f3)), R(R(R(f3))))))
    return sub(g, mul(scalar(fmpq(1, 64)), add(mul(scalar(20), R(f4)), R(R(R(f4))))))


@memo
def particular(r):
    s = density(r)
    f = mul(pressure_slope(r), sub(sub(sub(s, scalar(1)), mul(mean2(s), q)), mul(mean4(s), power(q, 2))))
    return through(mul(sub(scalar(fmpq(1)/r.n), mul(scalar(r.j2/(r.n*r.n)), q)), angular_inverse(f)), 4)


def harmonic(m):
    z = (scalar(1), {})
    for _ in range(m):
        z = (sub(mul(u, z[0]), mul(v, z[1])), add(mul(v, z[0]), mul(u, z[1])))
    return z


def transported(d, j):
    f = {}
    for m in range(1, j + 1):
        if j % 2 == m % 2:
            a, b = d.modes.get((j, m), (ZERO, ZERO))
            h = harmonic(m)
            f = add(f, mul(power(q, (j - m)//2), add(mul(axial(a), h[0]), mul(axial(b), h[1]))))
    return f


@memo
def radial(d):
    f = particular(d)
    for j in range(1, 5):
        f = add(f, transported(d, j))
    return f


# ---- QS/Defs/PressureShape.lean --------------------------------------------------------

def dot(a, b):
    return add(add(mul(a[0], b[0]), mul(a[1], b[1])), mul(a[2], b[2]))


def det(a, b, c):
    """Triples are (N, L, T)."""
    return add(add(mul(sub(mul(a[1], b[2]), mul(a[2], b[1])), c[0]),
                   mul(sub(mul(a[2], b[0]), mul(a[0], b[2])), c[1])),
               mul(sub(mul(a[0], b[1]), mul(a[1], b[0])), c[2]))


def Xu(X):
    return tuple(du(f) for f in X)


def Xv(X):
    return tuple(dv(f) for f in X)


def Xl(d, X):
    N, L, T = X
    k, tau = axial(d.k), axial(d.tau)
    return (sub(add(D(N), mul(k, T)), mul(tau, L)), add(D(L), mul(tau, N)),
            sub(add(scalar(1), D(T)), mul(k, N)))


def W(d, X):
    F, s = Xl(d, X), speed(d)
    return tuple(add(F[i], mul(s, R(X[i]))) for i in range(3))


def Pu(d, X):
    return sub(dot(W(d, X), Xu(X)), mul(density(d), sub(mul(u, radial(d)), mul(v, angular(d)))))


def Pv(d, X):
    return sub(dot(W(d, X), Xv(X)), mul(density(d), add(mul(v, radial(d)), mul(u, angular(d)))))


def euler(d, X):
    return add(mul(u, Pu(d, X)), mul(v, Pv(d, X)))


def long_residual(d, X):
    return sub(dot(W(d, X), Xl(d, X)), mul(density(d), longitudinal(d)))


def jac_residual(d, X):
    return sub(det(Xu(X), Xv(X), Xl(d, X)), density(d))


def terminal(d, X, m):
    return mul(scalar(fmpq(1, m + 1)), degree_part(sub(du(Pv(d, X)), dv(Pu(d, X))), m - 1))


def column(d, X, m, i):
    return coeff(terminal(d, X, m), m - 1 - i, i)


def leading(d):
    return (mul(axial(ONE/d.k), u), mul(axial(d.k), add(mul(axial(d.sigma), u), v)), {})


def before_free(d, m, X):
    t = mul(scalar(fmpq(1, m)), degree_part(euler(d, X), m))
    Y = (X[0], X[1], sub(X[2], t))
    a = mul(axial(ONE/(const(2)*d.k)), degree_part(long_residual(d, Y), m))
    Z = (add(Y[0], a), Y[1], Y[2])
    b = mul(axial(d.k), integral_v(degree_part(jac_residual(d, Z), m - 1)))
    return (Z[0], sub(Z[1], b), Z[2])


def free(d, m, X):
    return const(m + 1)*column(d, X, m, 1)/(const(m*(m - 1)*d.n)*d.k)


def advance(d, m, X):
    Y = before_free(d, m, X)
    return (Y[0], add(Y[1], mul(axial(free(d, m, Y)), power(u, m))), Y[2])


@memo
def shape(d, m):
    if m == 0:
        return ({}, {}, {})
    if m == 1:
        return leading(d)
    return advance(d, m, shape(d, m - 1))


# ---- QS/Defs/PressureRows.lean ---------------------------------------------------------

@memo
def C(d, m, i):
    return column(d, shape(d, m), m, i)


def Q(d, m):
    return const((m - 1)*d.n)*C(d, m, 0)


@memo
def initial_terminal(d, m):
    return terminal(d, before_free(d, m, shape(d, m - 1)), m)


def delta_Q(d, m):
    return Q(d, m) - Q(d.without(m - 1), m)


def delta_C(d, m, i):
    return C(d, m, i) - C(d.without(m - 1), m, i)


# ---- data ------------------------------------------------------------------------------

def pairs(n, on=True):
    modes = {}
    l = fmpq_series([0, 1])
    for j in range(1, 5):
        for m in range(1, j + 1):
            if slot(j, m) and on:
                al, be = const(rat()), const(rat())
                arg = const(m*n)*l
                modes[(j, m)] = (al*arg.cos() - be*arg.sin(), al*arg.sin() + be*arg.cos())
    return modes


def constants(plateau=False):
    b = {(m - j, j): rat() for m in range(2, 6) for j in range(m + 1)}
    out = dict(b=b, n=rat(), I2=rat(), I4=rat(), I6=rat(), j2=rat(), j4=rat(),
               pp=rat(), pp2=rat(), pp4=rat())
    if plateau:
        out["b"][(0, 3)] = fmpq(0)
        out["j2"] = out["j4"] = fmpq(0)
    return out


def ok(name, cond):
    global passed
    if not cond:
        raise AssertionError(name)
    passed += 1


def part_a(trial):
    c = constants()
    d = Data(k=series(lead=fmpq(random.randint(2, 5), 3)), tau=series(), sigma=series(),
             modes=pairs(c["n"]), **c)
    # oscillator laws of RegularOn
    for (j, m), (a, b) in d.modes.items():
        ok("oscillator", vanishes(a.derivative() + const(m*d.n)*b, 20)
           and vanishes(b.derivative() - const(m*d.n)*a, 20))
    # leading term and Riccati; RatesOn against Riccati
    X1 = shape(d, 1)
    ok("leading", all(vanishes(w, 20) for f in (degree_part(euler(d, X1), 1),
                                                 through(long_residual(d, X1), 1),
                                                 degree_part(jac_residual(d, X1), 0))
                      for w in f.values()))
    ok("Riccati is the degree-zero curl", vanishes(const(2)*column(d, X1, 1, 0) - d.riccati(), 20))
    ok("RatesOn is Riccati", vanishes(d.rate() + const(d.n)/(d.k*d.k)*d.riccati(), 20))
    ok("first rate", vanishes(d.k.derivative() - d.k*(d.pD() - d.x()), 20))
    least = CAP
    for m in range(2, 6):
        X = shape(d, m)
        res = [through(euler(d, X), m), through(long_residual(d, X), m), through(jac_residual(d, X), m - 1)]
        ok(f"residuals through {m}", all(vanishes(w) for f in res for w in f.values()))
        ok(f"pivot C{m}1", vanishes(C(d, m, 1)))
        least = min(least, C(d, m, 1).prec)
        e = d.without(m - 1)
        ok(f"earlier shape unchanged {m}", all(vanishes(w) for i in range(3)
                                               for w in sub(shape(d, m - 1)[i], shape(e, m - 1)[i]).values()))
        gap = sub(initial_terminal(d, m), initial_terminal(e, m))
        turn = R(transported(d, m - 1))
        for i in range(m):
            ok(f"direct {m} {i}", vanishes(coeff(gap, m - 1 - i, i) - coeff(turn, m - 1 - i, i)/const(m + 1)))
        # the general form behind the table: rho_i / (m+1), and the Q increment
        rho = [coeff(turn, m - 1 - i, i) for i in range(m)]
        for i in range(2, m):
            ok(f"column {m} {i}", vanishes(delta_C(d, m, i) - rho[i]/const(m + 1)))
        ok(f"Q {m}", vanishes(delta_Q(d, m) - (const((m - 1)*d.n)*rho[0] + rho[1].derivative()
                                               - const(2)*d.pD()*rho[1])/const(m + 1)))
    p, n = d.pD(), const(d.n)
    A = lambda j, m: d.modes[(j, m)][0]
    B = lambda j, m: d.modes[(j, m)][1]
    table = {
        "linear Q2": delta_Q(d, 2) - const(2)*(p*A(1, 1) + n*B(1, 1))/const(3),
        "quadratic Q3": delta_Q(d, 3) - (const(2)*p*A(2, 2) + const(3)*n*B(2, 2)),
        "quadratic C32": delta_C(d, 3, 2) + B(2, 2)/const(2),
        "cubic Q4": delta_Q(d, 4) - (const(2)*p*(A(3, 1) + const(9)*A(3, 3))
                                     + const(4)*n*(B(3, 1) + const(9)*B(3, 3)))/const(5),
        "cubic C42": delta_C(d, 4, 2) - (B(3, 1) - const(9)*B(3, 3))/const(5),
        "cubic C43": delta_C(d, 4, 3) - (const(3)*A(3, 3) - A(3, 1))/const(5),
        "quartic Q5": delta_Q(d, 5) - (const(4)*p*(A(4, 2) + const(4)*A(4, 4))
                                       + const(8)*n*(B(4, 2) + const(5)*B(4, 4)))/const(3),
        "quartic C52": delta_C(d, 5, 2) + const(4)*B(4, 4),
        "quartic C53": delta_C(d, 5, 3) - (-const(2)*A(4, 2) + const(8)*A(4, 4))/const(3),
        "quartic C54": delta_C(d, 5, 4) - (-B(4, 2) + const(2)*B(4, 4))/const(3),
    }
    for name, f in table.items():
        ok(name, vanishes(f))
        least = min(least, f.prec)
    live = sum(not vanishes(C(d, m, i)) for m in range(2, 6) for i in [0] + list(range(2, m)))
    print(f"A trial {trial}: every clause of HasIncrementsOn holds as a series in l to order at least {least};"
          f" {live} of 10 rows are nonzero on this unconstrained input", flush=True)


def solve_rates(n, P, T, k0, x0):
    """Series k, x with Dk = k(P - x), Dx = x^2 + n^2(1 - k^-4) + 2 n T / k^2."""
    k, x = const(k0), const(x0)
    for _ in range(CAP + 2):
        k2 = k*k
        k, x = (const(k0) + (k*(P - x)).integral(),
                const(x0) + (x*x + const(n*n)*(ONE - ONE/(k2*k2)) + const(2*n)*T/k2).integral())
    return k, x


def part_b(plateau):
    sys.path.insert(0, "swarm/X162")
    import cartesian as src
    start = time.time()
    regime = "plateau" if plateau else "variable"
    rows = src.raw(top=5, plateau=plateau)
    assert len(rows) == 10
    print(f"B {regime}: X162 rows derived, {sum(len(f) for f in rows.values())} terms"
          f" ({time.time() - start:.0f} s)", flush=True)
    names = {(1, 1): ("a", "b"), (2, 2): ("c", "d"), (3, 1): ("a3", "b3"), (3, 3): ("c3", "d3"),
             (4, 2): ("a4", "b4"), (4, 4): ("c4", "d4")}
    for trial in range(2):
        c = constants(plateau=plateau)
        n, I2 = c["n"], c["I2"]
        P, T = series(terms=13), series(terms=13)
        k, x = solve_rates(n, P, T, fmpq(random.randint(2, 5), 3), rat())
        d = Data(k=k, tau=T + const(I2) - const(n)/(k*k), sigma=-x/const(n),
                 modes=pairs(n, on=plateau), **c)
        ok("Riccati holds for the jets", vanishes(d.riccati(), 16) and vanishes(d.pD() - P, 16)
           and vanishes(d.Yc() - T, 16))
        val = {s: fmpq(0) for s in src.names}
        val.update(k=k[0], ki=fmpq(1)/k[0], nu=n, ni=fmpq(1)/n, x=x[0])
        fact = 1
        for i in range(13):
            val[f"P{i}"], val[f"T{i}"] = fact*P[i], fact*T[i]
            fact *= i + 1
        for e, (a, b) in d.modes.items():
            val[names[e][0]], val[names[e][1]] = a[0], b[0]
        for (i, j), w in c["b"].items():
            val["bceg"[i + j - 2] + f"{i}{j}"] = w
        for s in "I2 I4 I6 pp pp2 pp4 j2 j4".split():
            val[s] = c[s]
        assert set(val) == set(src.names)
        point = [val[s] for s in src.names]
        for name, f in rows.items():
            m = int(name[1])
            mine = Q(d, m) if name[0] == "Q" else C(d, m, int(name[2]))
            assert mine.prec >= 1
            ok(f"row {name}", f(*point) == mine[0])
        ok("pivots", all(vanishes(C(d, m, 1)) for m in range(2, 6)))
        print(f"B {regime} trial {trial}: the ten Lean rows equal the X162 rows at random rational jets"
              f" ({time.time() - start:.0f} s)", flush=True)


def part_c():
    import sympy as sp
    x0, x1, x2, p0, t = sp.symbols("x0 x1 x2 p0 t", real=True)
    X = sp.Matrix([x0, x1, x2])
    qq = x0**2 + x1**2
    s = (qq - 1)**2 + qq*x2**2
    resonant = sp.Matrix([-x1/qq, x0/qq, 0])
    varying = sp.Matrix([-2*x0*x2 - x1/qq, -2*x1*x2 + x0/qq, 4*(qq - 1) + 2*x2**2])
    north = sp.Matrix([0, 0, 1])
    K = north.cross(X)
    grad = lambda f: sp.Matrix([sp.diff(f, w) for w in X])
    jac = lambda F: F.jacobian(X)
    curl = lambda F: sp.Matrix([sp.diff(F[2], x1) - sp.diff(F[1], x2), sp.diff(F[0], x2) - sp.diff(F[2], x0),
                                sp.diff(F[1], x0) - sp.diff(F[0], x1)])
    core = {x0: sp.cos(t), x1: sp.sin(t), x2: 0}
    e_r = sp.Matrix([sp.cos(t), sp.sin(t), 0])

    def zero(name, expr, on=None):
        m = expr if isinstance(expr, sp.MatrixBase) else sp.Matrix([expr])
        if on:
            m = m.subs(on)
        ok(name, all(sp.simplify(w) == 0 for w in m))

    for eps in (1, -1):
        B = varying if eps == -1 else 2*resonant - varying
        Psi, p = eps*s, p0 - 10*s
        F = B.dot(B)
        zero("divergence", sum(sp.diff(B[i], X[i]) for i in range(3)))
        zero("force", curl(B).cross(B) - grad(p))
        zero("tangent label", B.dot(grad(s)))
        zero("primitive", grad(Psi) - B.cross(K))
        zero("pairing A = 1", B.dot(K) - 1)
        zero("speed a = eps", grad(Psi) - eps*grad(s))
        zero("decomposition", F*K - (B + eps*grad(s).cross(B)))
        zero("K s, K F", sp.Matrix([grad(s).dot(K), grad(F).dot(K)]))
        zero("bracket", jac(B)*K - jac(K)*B)
        zero("div K", sum(sp.diff(K[i], X[i]) for i in range(3)))
        zero("F0 = 1", F - 1, core)
        zero("dp = 0", grad(p), core)
        zero("K = B", K - B, core)
        zero("Psi0 = 0, dPsi = 0", sp.Matrix([Psi]).col_join(grad(Psi)), core)
        tangent = B/sp.sqrt(F)
        curvature = (jac(tangent)*tangent).subs(core)
        zero("grad F = 2 F0 curvature", grad(F).subs(core) - 2*curvature)
        zero("curvature vector", curvature + e_r)
        H = jac(grad(Psi)).subs(core)
        zero("Hessian", H - eps*(8*e_r*e_r.T + 2*north*north.T))
        zero("Hessian kills K", H*K.subs(core))
        # strength is not constant on a leaf: the two points of x2 = 0 on s = 1/16
        two = [F.subs({x0: sp.sqrt(1 + w*sp.Rational(1, 4)), x1: 0, x2: 0}) for w in (1, -1)]
        ok("strength varies", sp.simplify(two[0] - two[1]) != 0)
        print(f"C sign {eps:+d}: equilibrium, action identities, axial data and the Hessian"
              f" eps (8 e_R e_R^T + 2 e_z e_z^T) on the core hold exactly", flush=True)


if __name__ == "__main__":
    try:
        which = sys.argv[1:] or ["C", "A", "B"]
        if "C" in which:
            part_c()
        if "A" in which:
            for trial in range(2):
                part_a(trial)
        if "B" in which:
            part_b(True)
            part_b(False)
        print(f"PASS. {passed} exact checks.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
