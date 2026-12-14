"""X178 statement referee. Exact checks of what statements 20-23 say, from the Lean definitions.

Run from the checkout:
SW_CORES=0-3 SW_MEM_GB=4 SW_TIMEOUT=3000 swarm/sw run X178 -u swarm/X178/review/rows_check.py

The definitions of QS/Defs/DiskPolynomial, PressureSources, PressureShape, PressureRows, PressureProfiles
and PressureArc are transliterated here from my blind reconstruction (review/back_translation.md, section 1),
not from an earlier referee's script. A coefficient function of arclength is an exact rational power series
in l with tracked precision (flint.fmpq_series), so `D` is the true derivative.

T1  X87's helix (k = tau = n = pp = 1, sigma = 0, I2 = 2, its ten nonzero profile constants read with
    b i j = coefficient of u^i v^j): Riccati and all ten rows of P6 vanish; j2 j4 != 0.
T2  Structure on random data: the degree-0 curl is the Riccati expression, the pivot rows C m 1 vanish,
    RatesOn is Riccati, the increment of C 4 3 is (3 a33 - a31)/5, and the grading: P4 does not see
    levels 3, 4; the rows of step 4 (with or without level 3) do not see level 4.
T3  The conic family: Riccati for a = 1, 2, 3; p_d and Y; G = (a-1)^2 (A^2-1) omega^2.
T4  On a conic, Q 2 is affine in (b20, b11, b02, pp). Its zero set forces b11 = 0 and
    b02 - b20 = 1/2 - 1/a: -1/2 (a = 1) or 0 (a = 2), the selector E of `BoundedInfinity` in the Lean
    indexing (a = 3 as a control: 1/6).
T5  The pole and zero clauses of statement 21 on the conics, in the field C(k)[w]/(w^2 + K^2 - 2AK + 1),
    as Laurent expansions at k = infinity and k = 0 on both sheets (sympy).
"""
import random
import sys
import time
from flint import fmpq, fmpq_series, ctx

CAP = 26
CUT = 6
ctx.cap = CAP
random.seed(178)
passed = 0
t0 = time.time()


def ok(name, cond):
    global passed
    if not cond:
        print("FAIL", name)
        sys.exit(1)
    passed += 1
    print(f"  ok  {name}")


def cs(c):
    return fmpq_series([fmpq(c)])


ZERO, ONE = cs(0), cs(1)


def is_zero(f, need=3):
    assert f.prec >= need, ("precision lost", f.prec)
    return all(c == 0 for c in f.coeffs())


# ---------------- DiskPolynomial ----------------

def padd(f, g):
    h = dict(f)
    for e, c in g.items():
        h[e] = h[e] + c if e in h else c
    return h


def pneg(f):
    return {e: -c for e, c in f.items()}


def psub(f, g):
    return padd(f, pneg(g))


def pmul(f, g):
    h = {}
    for (a, b), c in f.items():
        for (i, j), d in g.items():
            if a + b + i + j <= CUT:
                e = (a + i, b + j)
                h[e] = h[e] + c * d if e in h else c * d
    return h


def axial(f):
    return {(0, 0): f}


def scalar(r):
    return axial(cs(r))


def ppow(f, a):
    h = scalar(1)
    for _ in range(a):
        h = pmul(h, f)
    return h


U, V = {(1, 0): ONE}, {(0, 1): ONE}
Q = padd(pmul(U, U), pmul(V, V))


def coeff(f, i, j):
    return f.get((i, j), ZERO)


def part(f, m):
    return {e: c for e, c in f.items() if e[0] + e[1] == m}


def through(f, m):
    return {e: c for e, c in f.items() if e[0] + e[1] <= m}


def du(f):
    return {(i - 1, j): cs(i) * c for (i, j), c in f.items() if i > 0}


def dv(f):
    return {(i, j - 1): cs(j) * c for (i, j), c in f.items() if j > 0}


def Rop(f):
    return psub(pmul(U, dv(f)), pmul(V, du(f)))


def Dl(f):
    return {e: c.derivative() for e, c in f.items()}


def integral_v(f):
    return {(i, j + 1): c / cs(j + 1) for (i, j), c in f.items()}


# ---------------- data ----------------

class Data:
    def __init__(self, b, n, I2, I4, I6, j2, j4, pp, pp2, pp4, k, tau, sigma, modes):
        self.b, self.n, self.I2, self.I4, self.I6 = b, fmpq(n), fmpq(I2), fmpq(I4), fmpq(I6)
        self.j2, self.j4, self.pp, self.pp2, self.pp4 = fmpq(j2), fmpq(j4), fmpq(pp), fmpq(pp2), fmpq(pp4)
        self.k, self.tau, self.sigma, self.modes = k, tau, sigma, modes
        self.memo = {}

    def copy(self):
        return Data(self.b, self.n, self.I2, self.I4, self.I6, self.j2, self.j4, self.pp, self.pp2,
                    self.pp4, self.k, self.tau, self.sigma, self.modes)

    def without(self, j):
        d = self.copy()
        d.modes = {e: (ZERO, ZERO) if e[0] == j else ab for e, ab in self.modes.items()}
        return d

    def change(self, **kw):
        d = self.copy()
        for key, val in kw.items():
            setattr(d, key, val)
        return d

    # PressureProfiles
    def x(self):
        return cs(-self.n) * self.sigma

    def pD(self):
        return self.k.derivative() / self.k + self.x()

    def Yc(self):
        return self.tau - cs(self.I2) + cs(self.n) / (self.k * self.k)

    def Gc(self):
        return self.pD() * self.pD() + self.Yc() * self.Yc()

    def riccati(self):
        K = self.k * self.k
        return (cs(2) * self.tau + K * self.sigma.derivative()
                + cs(self.n) * (ONE / K + K * (ONE + self.sigma * self.sigma)) - cs(2 * self.I2))


SLOTS = [(1, 1), (2, 2), (3, 1), (3, 3), (4, 2), (4, 4)]


# ---------------- PressureSources ----------------

def strength(d):
    f = padd(scalar(1), U)
    for m in range(2, 6):
        for j in range(m + 1):
            c = d.b.get((m - j, j), fmpq(0))
            if c != 0:
                f = padd(f, pmul(scalar(c), pmul(ppow(U, m - j), ppow(V, j))))
    return f


def inv_strength_sq(d):
    e = psub(strength(d), scalar(1))
    f = {}
    for a in range(6):
        f = padd(f, pmul(scalar(fmpq((-1) ** a * (a + 1))), ppow(e, a)))
    return through(f, 5)


def angular(d):
    return padd(padd(scalar(d.I2), pmul(scalar(d.I4), Q)), pmul(scalar(d.I6), ppow(Q, 2)))


def speed(d):
    return padd(padd(scalar(d.n), pmul(scalar(d.j2), Q)), pmul(scalar(d.j4), ppow(Q, 2)))


def pressure_slope(d):
    return padd(padd(scalar(d.pp), pmul(scalar(d.pp2), Q)), pmul(scalar(d.pp4), ppow(Q, 2)))


def mean2(s):
    return pmul(scalar(fmpq(1, 2)), axial(coeff(s, 2, 0) + coeff(s, 0, 2)))


def mean4(s):
    return pmul(scalar(fmpq(1, 8)),
                axial(cs(3) * coeff(s, 4, 0) + coeff(s, 2, 2) + cs(3) * coeff(s, 0, 4)))


def combined(d):
    inv = inv_strength_sq(d)
    h2 = psub(scalar(1), pmul(scalar(d.pp / 2), Q))
    mu2 = mean2(pmul(inv, h2))
    h4 = padd(h2, pmul(pmul(scalar(fmpq(1, 4)),
                            psub(scalar(2 * d.j2 * d.I2 - d.pp2), pmul(scalar(d.pp), mu2))), ppow(Q, 2)))
    mu4 = mean4(pmul(inv, h4))
    last = psub(psub(scalar(2 * d.j2 * d.I4 + 4 * d.j4 * d.I2 - d.pp4), pmul(scalar(d.pp), mu4)),
                pmul(scalar(d.pp2), mu2))
    return padd(h4, pmul(pmul(scalar(fmpq(1, 6)), last), ppow(Q, 3)))


def longitudinal(d):
    return through(psub(combined(d), pmul(pmul(speed(d), Q), angular(d))), 6)


def density(d):
    if "density" not in d.memo:
        d.memo["density"] = through(pmul(inv_strength_sq(d), combined(d)), 5)
    return d.memo["density"]


def angular_inverse(f):
    f1, f2, f3, f4 = (part(f, i) for i in (1, 2, 3, 4))
    r3 = lambda g: Rop(Rop(Rop(g)))
    out = pneg(Rop(f1))
    out = psub(out, pmul(scalar(fmpq(1, 4)), Rop(f2)))
    out = psub(out, pmul(scalar(fmpq(1, 9)), padd(pmul(scalar(10), Rop(f3)), r3(f3))))
    out = psub(out, pmul(scalar(fmpq(1, 64)), padd(pmul(scalar(20), Rop(f4)), r3(f4))))
    return out


def particular(d):
    s = density(d)
    inner = psub(psub(psub(s, scalar(1)), pmul(mean2(s), Q)), pmul(mean4(s), ppow(Q, 2)))
    f = pmul(pressure_slope(d), inner)
    pre = psub(scalar(1 / d.n), pmul(scalar(d.j2 / (d.n * d.n)), Q))
    return through(pmul(pre, angular_inverse(f)), 4)


def harmonic(m):
    z = (scalar(1), {})
    for _ in range(m):
        z = (psub(pmul(U, z[0]), pmul(V, z[1])), padd(pmul(V, z[0]), pmul(U, z[1])))
    return z


def transported(d, j):
    f = {}
    for m in range(1, j + 1):
        if j % 2 == m % 2:
            a, b = d.modes.get((j, m), (ZERO, ZERO))
            re, im = harmonic(m)
            f = padd(f, pmul(ppow(Q, (j - m) // 2), padd(pmul(axial(a), re), pmul(axial(b), im))))
    return f


def radial(d):
    if "radial" not in d.memo:
        f = particular(d)
        for j in range(1, 5):
            f = padd(f, transported(d, j))
        d.memo["radial"] = f
    return d.memo["radial"]


# ---------------- PressureShape ----------------

def dot(a, b):
    return padd(padd(pmul(a[0], b[0]), pmul(a[1], b[1])), pmul(a[2], b[2]))


def det(a, b, c):
    return padd(padd(pmul(psub(pmul(a[1], b[2]), pmul(a[2], b[1])), c[0]),
                     pmul(psub(pmul(a[2], b[0]), pmul(a[0], b[2])), c[1])),
                pmul(psub(pmul(a[0], b[1]), pmul(a[1], b[0])), c[2]))


def Xu(X):
    return tuple(du(c) for c in X)


def Xv(X):
    return tuple(dv(c) for c in X)


def Xl(d, X):
    k, tau = axial(d.k), axial(d.tau)
    N, L, T = X
    return (psub(padd(Dl(N), pmul(k, T)), pmul(tau, L)),
            padd(Dl(L), pmul(tau, N)),
            psub(padd(scalar(1), Dl(T)), pmul(k, N)))


def W(d, X):
    F, s = Xl(d, X), speed(d)
    return tuple(padd(F[i], pmul(s, Rop(X[i]))) for i in range(3))


def Pu(d, X):
    return psub(dot(W(d, X), Xu(X)),
                pmul(density(d), psub(pmul(U, radial(d)), pmul(V, angular(d)))))


def Pv(d, X):
    return psub(dot(W(d, X), Xv(X)),
                pmul(density(d), padd(pmul(V, radial(d)), pmul(U, angular(d)))))


def euler(d, X):
    return padd(pmul(U, Pu(d, X)), pmul(V, Pv(d, X)))


def long_residual(d, X):
    return psub(dot(W(d, X), Xl(d, X)), pmul(density(d), longitudinal(d)))


def jac_residual(d, X):
    return psub(det(Xu(X), Xv(X), Xl(d, X)), density(d))


def curl(d, X):
    return psub(du(Pv(d, X)), dv(Pu(d, X)))


def terminal(d, X, m):
    return pmul(scalar(fmpq(1, m + 1)), part(curl(d, X), m - 1))


def column(d, X, m, i):
    return coeff(terminal(d, X, m), m - 1 - i, i)


def leading(d):
    return (pmul(axial(ONE / d.k), U), pmul(axial(d.k), padd(pmul(axial(d.sigma), U), V)), {})


def before_free(d, m, X):
    N, L, T = X
    t = pmul(scalar(fmpq(1, m)), part(euler(d, X), m))
    Y = (N, L, psub(T, t))
    a = pmul(axial(ONE / (cs(2) * d.k)), part(long_residual(d, Y), m))
    Z = (padd(Y[0], a), Y[1], Y[2])
    b = pmul(axial(d.k), integral_v(part(jac_residual(d, Z), m - 1)))
    return (Z[0], psub(Z[1], b), Z[2])


def free(d, m, X):
    return cs(m + 1) * column(d, X, m, 1) / (cs(fmpq(m * (m - 1)) * d.n) * d.k)


def advance(d, m, X):
    Y = before_free(d, m, X)
    return (Y[0], padd(Y[1], pmul(axial(free(d, m, Y)), ppow(U, m))), Y[2])


def shape(d, m):
    key = ("shape", m)
    if key not in d.memo:
        d.memo[key] = leading(d) if m == 1 else advance(d, m, shape(d, m - 1))
    return d.memo[key]


# ---------------- PressureRows ----------------

def C(d, m, i):
    return column(d, shape(d, m), m, i)


def Qrow(d, m):
    return cs(fmpq(m - 1) * d.n) * C(d, m, 0)


ROWS = [("Q", 2), ("C", 3, 2), ("Q", 3), ("C", 4, 2), ("C", 4, 3), ("Q", 4),
        ("C", 5, 2), ("C", 5, 3), ("C", 5, 4), ("Q", 5)]


def row(d, r):
    return Qrow(d, r[1]) if r[0] == "Q" else C(d, r[1], r[2])


def rat(lo=1, hi=9, den=7):
    return fmpq(random.choice([-1, 1]) * random.randint(lo, hi), random.randint(1, den))


def rseries(lead=None, terms=CAP):
    c = [rat() for _ in range(terms)]
    if lead is not None:
        c[0] = fmpq(lead)
    return fmpq_series(c)


def oscillator(m, n, a0, b0):
    """a + i b = (a0 + i b0) exp(i m n l)."""
    th = fmpq_series([fmpq(0), fmpq(m) * n])
    c, s = th.cos(), th.sin()
    return (cs(a0) * c - cs(b0) * s, cs(a0) * s + cs(b0) * c)


# =============== T1: the helix of X87 ===============
print("T1  X87 helix against P6 of the Lean definitions", flush=True)
bh = {(2, 0): fmpq(-3, 2), (3, 0): fmpq(-13, 3), (4, 0): fmpq(-2311, 72), (2, 2): fmpq(829, 6),
      (5, 0): fmpq(-28607, 120), (3, 2): fmpq(45181, 24)}
helix = Data(bh, 1, 2, 0, 0, fmpq(1, 4), fmpq(-4235, 32), 1, 0, 0, cs(1), cs(1), cs(0), {})
ok("helix: Riccati", is_zero(helix.riccati(), 1))
for r in ROWS:
    ok("helix: row %s = 0" % (r,), is_zero(row(helix, r), 1))
ok("helix: j2 j4 != 0", helix.j2 * helix.j4 != 0)
bad = helix.change(j4=fmpq(1))
ok("helix with j4 = 1: P5 still holds, some P6 row fails",
   all(is_zero(row(bad, r), 1) for r in ROWS[:6]) and not all(is_zero(row(bad, r), 1) for r in ROWS[6:]))
bad = helix.change(b={**bh, (2, 0): fmpq(-1)})
ok("helix with b20 = -1: Q 2 fails", not is_zero(Qrow(bad, 2), 1))

# =============== T2: structure on random data ===============
print("T2  structure on random data (free shear, pressure jets, c03, all six pairs)", flush=True)
n0 = rat()
modes = {}
for (j, m) in SLOTS:
    modes[(j, m)] = oscillator(m, n0, rat(), rat())
brand = {(i, j): rat() for i in range(6) for j in range(6) if 2 <= i + j <= 5}
rnd = Data(brand, n0, rat(), rat(), rat(), rat(), rat(), rat(), rat(), rat(),
           rseries(lead=fmpq(3, 2)), rseries(), rseries(), modes)
X1 = shape(rnd, 1)
c0 = part(curl(rnd, X1), 0).get((0, 0), ZERO)
ok("degree-0 curl of the leading shape is the Riccati expression", is_zero(c0 - rnd.riccati()))
for m in (2, 3, 4, 5):
    ok("pivot C %d 1 = 0" % m, is_zero(C(rnd, m, 1)))
K = rnd.k * rnd.k
rates = (rnd.x().derivative() - rnd.x() * rnd.x() - cs(rnd.n * rnd.n) * (ONE - ONE / (K * K))
         - cs(2 * rnd.n) * rnd.Yc() / K)
ok("RatesOn second line = -(n/k^2) * Riccati", is_zero(rates + cs(rnd.n) / K * rnd.riccati()))
a31, a33 = modes[(3, 1)][0], modes[(3, 3)][0]
ok("C 4 3 - C (without 3) 4 3 = (3 a33 - a31)/5",
   is_zero(C(rnd, 4, 3) - C(rnd.without(3), 4, 3) - (cs(3) * a33 - a31) / cs(5)))
no34 = rnd.without(3).without(4)
ok("P4 rows do not see levels 3 and 4",
   all(is_zero(row(rnd, r) - row(no34, r)) for r in ROWS[:3]))
ok("rows of step 4 do not see level 4",
   all(is_zero(row(rnd, r) - row(rnd.without(4), r)) for r in ROWS[3:6]))
ok("C (without 3) 4 3 does not see level 4",
   is_zero(C(rnd.without(3), 4, 3) - C(rnd.without(3).without(4), 4, 3)))
ok("P4 rows do see levels 1, 2 (test not empty)",
   not is_zero(Qrow(rnd, 2) - Qrow(rnd.without(1), 2)) and not is_zero(Qrow(rnd, 3) - Qrow(rnd.without(2), 3)))
ok("step-5 rows do see level 4 (test not empty)", not is_zero(C(rnd, 5, 4) - C(rnd.without(4), 5, 4)))
b42, b44 = modes[(4, 2)][1], modes[(4, 4)][1]
ok("C 5 4 - C (without 4) 5 4 = (-b42 + 2 b44)/3",
   is_zero(C(rnd, 5, 4) - C(rnd.without(4), 5, 4) - (cs(2) * b44 - b42) / cs(3)))


# =============== T3, T4: the conics ===============
def conic(a, om, I2, A=fmpq(41, 9), S=fmpq(-40, 9), c0=fmpq(4, 5), s0=fmpq(3, 5), b=None, pp=0):
    """K = A + S cos(2 om (l - l0)), cos(2 om l0) = c0, sin(2 om l0) = s0; K(0) = 1, K'(0) != 0.
    S < 0 is the positive root with the phase shifted by pi."""
    assert A * A - 1 == S * S and c0 * c0 + s0 * s0 == 1 and A > 1
    th = fmpq_series([fmpq(0), 2 * om])
    Ks = cs(A) + cs(S) * (cs(c0) * th.cos() + cs(s0) * th.sin())
    assert Ks.coeffs()[0] == 1
    k = Ks.sqrt()
    sigma = k.derivative() / k / cs(om)
    tau = cs(I2 + (1 - a) * A * om) - cs(om) / Ks
    return Data(b or {}, a * om, I2, 0, 0, 0, 0, pp, 0, 0, k, tau, sigma, {}), Ks


print("T3  the conic family of HasConicOn", flush=True)
om, I2c, Ac = fmpq(1, 3), fmpq(2, 7), fmpq(41, 9)
for a in (1, 2, 3):
    d, Ks = conic(a, om, I2c)
    ok("a = %d: Riccati" % a, is_zero(d.riccati()))
    ok("a = %d: p_d = (1-a) om sigma, Y = (a-1) om (1/K - A)" % a,
       is_zero(d.pD() - cs((1 - a) * om) * d.sigma)
       and is_zero(d.Yc() - cs((a - 1) * om) * (ONE / Ks - cs(Ac))))
    ok("a = %d: G = (a-1)^2 (A^2-1) om^2" % a,
       is_zero(d.Gc() - cs((a - 1) ** 2 * (Ac * Ac - 1) * om * om)))
    kk = d.k * d.k.derivative() / cs(om)
    ok("a = %d: (k k'/om)^2 = -(K^2 - 2AK + 1)" % a, is_zero(kk * kk + Ks * Ks - cs(2 * Ac) * Ks + ONE))

print("T4  Q 2 on a conic, as an affine function of (b20, b11, b02, pp)", flush=True)
import sympy as sp

NAMES = ["b20", "b11", "b02", "pp"]


def q2_at(a, theta):
    b = {(2, 0): theta[0], (1, 1): theta[1], (0, 2): theta[2]}
    d, _ = conic(a, om, I2c, b=b, pp=theta[3])
    return Qrow(d, 2)


def coeff_list(f, n):
    c = list(f.coeffs())
    return (c + [fmpq(0)] * n)[:n]


def to_sp(c):
    return sp.Rational(int(c.p), int(c.q))


for a in (1, 2, 3):
    zero = [fmpq(0)] * 4
    base = q2_at(a, zero)
    cols = []
    for i in range(4):
        e = list(zero)
        e[i] = fmpq(1)
        cols.append(q2_at(a, e) - base)
    th = [rat() for _ in range(4)]
    lin = base
    for i in range(4):
        lin = lin + cs(th[i]) * cols[i]
    ok("a = %d: Q 2 is affine in (b20, b11, b02, pp)" % a, is_zero(q2_at(a, th) - lin))
    nco = min(base.prec, 16)
    M = sp.Matrix(nco, 4, lambda r, c: to_sp(coeff_list(cols[c], nco)[r]))
    rhs = sp.Matrix(nco, 1, lambda r, c: -to_sp(coeff_list(base, nco)[r]))
    syms = sp.symbols(NAMES)
    sol = sp.linsolve((M, rhs), syms)
    print("     a = %d: zero set of Q 2 in (b20, b11, b02, pp): %s" % (a, sol), flush=True)
    ok("a = %d: the zero set is nonempty" % a, sol != sp.EmptySet)
    (s,) = tuple(sol)
    ok("a = %d: b11 = 0 on the zero set" % a, sp.simplify(s[1]) == 0)
    E = sp.simplify(s[2] - s[0])
    # X151 (P1): E = 1/2 + r with r = lim L/(J n) = -1/a on the conic; a = 3 is a control of the
    # indexing only (the a = 3 conic passes Q 2 for suitable constants; the later rows exclude it)
    ok("a = %d: b02 - b20 = 1/2 - 1/a = %s on the zero set" % (a, sp.Rational(1, 2) - sp.Rational(1, a)),
       E == sp.Rational(1, 2) - sp.Rational(1, a))

# =============== T5: the clauses of statement 21 on the conics ===============
print("T5  places of C(k, w), w = k k'/omega, w^2 = -(K^2 - 2AK + 1), on the conics", flush=True)
A, w_, t = sp.symbols("A omega t", positive=True)


def lim0(f):
    return sp.simplify(sp.series(f, t, 0, 4).removeO().subs(t, 0))


for a in (1, 2):
    for sheet in (sp.I, -sp.I):
        nn = a * w_
        # pole of k: k = 1/t, K = 1/t^2, w = sheet K sqrt(1 - 2A t^2 + t^4)
        root = sp.sqrt(1 - 2 * A * t ** 2 + t ** 4)
        sig = sheet * root                       # sigma = w / K
        x = -nn * sig
        p = (1 - a) * w_ * sig
        Y = (a - 1) * w_ * (t ** 2 - A)
        L = p - x
        J = sp.simplify(lim0(x) / nn)
        ok("a=%d pole, sheet %s: x -> J n with J^2 = -1" % (a, sheet), sp.simplify(J ** 2 + 1) == 0)
        want = -J * nn if a == 1 else -J * nn / 2
        ok("a=%d pole: L -> %s" % (a, "-J n" if a == 1 else "-J n/2"), sp.simplify(lim0(L) - want) == 0)
        ok("a=%d pole: Y -> %s" % (a, "0" if a == 1 else "-A omega (regular)"),
           sp.simplify(lim0(Y) - (0 if a == 1 else -A * w_)) == 0)
        ok("a=%d pole: (p^2 + Y^2)/K -> 0" % a, lim0((p ** 2 + Y ** 2) * t ** 2) == 0)
        # zero of k: k = t, K = t^2, w = sheet sqrt(1 - 2A t^2 + t^4)
        Kz = t ** 2
        sig = sheet * root / Kz
        x = -nn * sig
        p = (1 - a) * w_ * sig
        Y = (a - 1) * w_ * (1 / Kz - A)
        Jz = sp.simplify(lim0(Kz * x) / nn)
        ok("a=%d zero, sheet %s: K x -> J n, J = %s" % (a, sheet, Jz), sp.simplify(Jz ** 2 + 1) == 0)
        ok("a=%d zero: x - J n/K is regular" % a, lim0(x - Jz * nn / Kz).is_finite)
        b = sp.simplify(lim0(Kz * Y) / nn)
        ok("a=%d zero: K Y -> b n with b = %s" % (a, b), b == (0 if a == 1 else sp.Rational(1, 2)))
        qq = sp.simplify(p - Jz * Y)
        ok("a=%d zero: (p - J Y)/K is regular" % a, lim0(qq / Kz).is_finite)
        ok("a=%d zero: G = p^2 + Y^2 is regular" % a, lim0(p ** 2 + Y ** 2).is_finite)


# =============== T6: P4 on the conics, by triangular affine solves ===============
print("T6  P4 on the two conics with rational parameters: constants solved from the Lean rows", flush=True)
CUB = ["c30", "c21", "c12", "c03", "I4", "j2"]
CUBKEY = [(3, 0), (2, 1), (1, 2), (0, 3)]


def p4_rows(a, b2, pp, th):
    b = dict(b2)
    for key, val in zip(CUBKEY, th[:4]):
        b[key] = val
    d, _ = conic(a, om, I2c, b=b, pp=pp)
    d = d.change(I4=th[4], j2=th[5])
    return [C(d, 3, 2), Qrow(d, 3)]


def solve_p4(a, b2, pp):
    zero = [fmpq(0)] * 6
    base = p4_rows(a, b2, pp, zero)
    cols = []
    for i in range(6):
        e = list(zero)
        e[i] = fmpq(1)
        r = p4_rows(a, b2, pp, e)
        cols.append([r[0] - base[0], r[1] - base[1]])
    th = [rat() for _ in range(6)]
    chk = p4_rows(a, b2, pp, th)
    for j in (0, 1):
        lin = base[j]
        for i in range(6):
            lin = lin + cs(th[i]) * cols[i][j]
        assert is_zero(chk[j] - lin), "not affine"
    nco = 14
    rowsM, rhs = [], []
    for j in (0, 1):
        assert base[j].prec >= nco
        for r in range(nco):
            rowsM.append([to_sp(coeff_list(cols[i][j], nco)[r]) for i in range(6)])
            rhs.append(-to_sp(coeff_list(base[j], nco)[r]))
    return sp.linsolve((sp.Matrix(rowsM), sp.Matrix(rhs)), sp.symbols(CUB))


rr, xx = I2c / om, om * om            # a = 1: n = om, r = I2/n, x = n^2
pp_star = xx * ((Ac * Ac - 1) * rr * rr * xx + 2 * rr - Ac / 2)        # X164 controls, lower solution
b20_1 = fmpq(2729, 4018) - fmpq(61, 41) * pp_star                      # zero set of Q 2 from T4
b2_1 = {(2, 0): b20_1, (1, 1): fmpq(0), (0, 2): b20_1 - fmpq(1, 2)}
d1, _ = conic(1, om, I2c, b=b2_1, pp=pp_star)
ok("a = 1: Q 2 = 0 at pp = n^2((A^2-1) r^2 n^2 + 2r - A/2)", is_zero(Qrow(d1, 2)))
sol1 = solve_p4(1, b2_1, pp_star)
print("     a = 1: zero set of (C 3 2, Q 3) in", CUB, ":", sol1, flush=True)
ok("a = 1: C 3 2 = Q 3 = 0 is solvable: the full-speed conic passes P4", sol1 != sp.EmptySet)
(s1,) = tuple(sol1)
ok("a = 1: c21 = c03 on the solution set", sp.simplify(s1[1] - s1[3]) == 0)
j2_m23 = to_sp(om * (1 - 2 * Ac * I2c * I2c) / 4)
ok("a = 1: j2 = n (1 - 2 A I2^2)/4 on the solution set", sp.simplify(s1[5] - j2_m23) == 0)
b2_bad = {(2, 0): fmpq(2729, 4018) - fmpq(61, 41) * (pp_star + 1), (1, 1): fmpq(0)}
b2_bad[(0, 2)] = b2_bad[(2, 0)] - fmpq(1, 2)
dbad, _ = conic(1, om, I2c, b=b2_bad, pp=pp_star + 1)
ok("a = 1: at pp* + 1, Q 2 = 0 still holds but C 3 2 = Q 3 = 0 has no solution (pp is determined)",
   is_zero(Qrow(dbad, 2)) and solve_p4(1, b2_bad, pp_star + 1) == sp.EmptySet)

b20_2 = fmpq(-56894854, 3720087)
pp_2 = fmpq(676536338, 26040609)
b2_2 = {(2, 0): b20_2, (1, 1): fmpq(0), (0, 2): b20_2}
d2, _ = conic(2, om, I2c, b=b2_2, pp=pp_2)
ok("a = 2: Q 2 = 0 at the point found in T4", is_zero(Qrow(d2, 2)))
sol2 = solve_p4(2, b2_2, pp_2)
print("     a = 2: zero set of (C 3 2, Q 3) in", CUB, ":", sol2, flush=True)
print("     (X151 5: on the half-speed conic one scalar condition, Q 3[0,0], survives at P4;",
      "generic (A, omega, I2) need not pass)", flush=True)

print("PASS: %d exact checks in %.0f s" % (passed, time.time() - t0))
