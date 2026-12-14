"""X180 statement referee. Exact replay of the row claims in the witnesses of 27 and 28.

Run from the checkout:
SW_CORES=0-1 SW_MEM_GB=3 SW_TIMEOUT=3000 swarm/sw run X180 -u swarm/X180/review/witness_check.py

The definitions of QS/Defs/DiskPolynomial, PressureSources, PressureShape and PressureRows are transliterated
here from my blind reconstruction (review/back_translation.md, section 2), not from an earlier script.

Model of the X165 family (swarm/X165/examples.md): K = k^2 = A + sqrt(A^2-1) cos(n l),
sigma = sqrt(A^2-1) sin(n l)/K, tau = n/(2K), I2 = 3An/2, n^2 = 56/(243 A). Then
    D k = -(n/2) k sigma,   D sigma = n (A k^-2 - k^-4),   sigma^2 = -1 + 2A k^-2 - k^-4,
so every coefficient function is an element of  Lam = F[k, 1/k] + sigma F[k, 1/k]  with an exact derivation,
F = Q[n]/(n^4 - c1 c2^2), A = n^2/c2, where A^2 = c1 and c2 = 56/(243 c1). An element whose normal form is
zero is the zero function. For the two "nonzero somewhere" claims the script also evaluates at l = 0.3.

T1  first witness of 27 (A^2 = 112/85, zero pressure jets): Riccati, Q2, C32, Q3 are zero; G_c and the
    squared amplitude of the first pair are the positive constants of the source; a11(0) = 0.
T2  first witness of 28 (A^2 = 5308912/2419885, pp > 0, cubic of index one): Riccati, Q2, C32, Q3, C43 are
    zero; C42 and Q4 are not; their [k^4] coefficients are the source's -108/37 n^3 and 540/37 n^4.
T3  structure: pivot rows C m 1 vanish; the first pair changes Q2 by 2(p_d a + n b)/3; the second pair
    changes C32 by -b22/2 and Q3 by 2 p_d a22 + 3 n b22; the cubic pairs change C43 by (3 a33 - a31)/5.
T4  controls with teeth: flipping the sign of a11, doubling v, or swapping b20 and b02 breaks P4.
T5  G_c = 0 forces the conic: with p_d = Y_c = 0 the Riccati equation is 2 w w'' - w'^2 + 4 n^2 (w^2-1) = 0
    for w = k^2, solved by A + sqrt(A^2-1) cos(2 n l + phi) for every initial pair (w(0) > 0, w'(0)).
T6  second witness of 28, the parts that need no root of X164's degree-14 polynomial: on the conic
    K = A + sqrt(A^2-1) cos(2 n l), sigma = Dk/(n k), tau = I2 - n/K, Riccati holds, p_d = Y_c = 0, and
    (a22, b22) = V (K sigma, K - A) obeys D(a, b) = 2n(-b, a) with squared amplitude V^2 (A^2 - 1).
    P4 and C43 on that conic are NOT recomputed here (they are the P5 solution of swarm/X164/controls.md).
T7  second witness of 27: k = e^l, sigma = l, n = -1, I2 = 0, tau = (e^-2l + l^2 e^2l)/2 solves Riccati;
    (cos(m l), -sin(m l)) obeys D(a, b) = m n (-b, a) with squared amplitude one.
"""
import math
import sys
import time

import sympy as sp
from flint import fmpq, fmpq_poly

t0 = time.time()
passed = 0
ZP = fmpq_poly()


def ok(name, cond):
    global passed
    if not cond:
        print("FAIL", name)
        sys.exit(1)
    passed += 1
    print(f"  ok  {name}   [{time.time() - t0:.0f} s]")


# ---------------- the constant field F ----------------

class Fld:
    def __init__(self, c1):
        self.c1 = fmpq(c1)
        self.c2 = fmpq(56, 243) / self.c1
        self.M = fmpq_poly([-(self.c1 * self.c2 * self.c2), 0, 0, 0, 1])
        self.n = fmpq_poly([0, 1])
        self.A = fmpq_poly([0, 0, fmpq(1) / self.c2])
        self.ninv = fmpq_poly([0, 0, 0, fmpq(1) / (self.c1 * self.c2 * self.c2)])
        assert (self.A * self.A) % self.M == fmpq_poly([self.c1])
        assert (self.n * self.n) % self.M == (self.A * self.c2) % self.M
        assert (self.n * self.ninv) % self.M == fmpq_poly([1])
        c = self.c1 * self.c2 * self.c2
        self.nf = (int(c.p) / int(c.q)) ** 0.25
        self.Af = self.nf ** 2 / (int(self.c2.p) / int(self.c2.q))


FLD = None
CAP = 4


def fq(x):
    return fmpq_poly([fmpq(x)])


def fm(a, b):
    return (a * b) % FLD.M


# ---------------- Lam: functions of arclength ----------------

def acc(h, key, c):
    s = h.get(key)
    if s is None:
        if c != ZP:
            h[key] = c
    else:
        s = s + c
        if s == ZP:
            del h[key]
        else:
            h[key] = s


def ladd(f, g):
    h = dict(f)
    for key, c in g.items():
        acc(h, key, c)
    return h


def lneg(f):
    return {key: -c for key, c in f.items()}


def lsub(f, g):
    return ladd(f, lneg(g))


def lsc(c, f):
    h = {}
    for key, d in f.items():
        acc(h, key, fm(c, d))
    return h


def lmul(f, g):
    h = {}
    A2 = 2 * FLD.A
    for (e1, j1), c1 in f.items():
        for (e2, j2), c2 in g.items():
            c = fm(c1, c2)
            if c == ZP:
                continue
            e = e1 + e2
            if j1 + j2 < 2:
                acc(h, (e, j1 + j2), c)
            else:
                acc(h, (e, 0), -c)
                acc(h, (e - 2, 0), fm(A2, c))
                acc(h, (e - 4, 0), -c)
    return h


def lD(f):
    h = {}
    n, A = FLD.n, FLD.A
    for (e, j), c in f.items():
        cn = fm(c, n)
        if j == 0:
            acc(h, (e, 1), cn * fmpq(-e, 2))
        else:
            acc(h, (e, 0), cn * fmpq(e, 2))
            acc(h, (e - 2, 0), fm(cn, A) * fmpq(1 - e))
            acc(h, (e - 4, 0), cn * fmpq(e - 2, 2))
    return h


def lc(c):
    c = c if isinstance(c, fmpq_poly) else fq(c)
    return {(0, 0): c} if c != ZP else {}


def lmono(e, j=0, c=1):
    return {(e, j): c if isinstance(c, fmpq_poly) else fq(c)}


def lval(f, l):
    """Float value at arclength l, for the nonvanishing claims only."""
    nf, Af = FLD.nf, FLD.Af
    K = Af + math.sqrt(Af * Af - 1) * math.cos(nf * l)
    sig = math.sqrt(Af * Af - 1) * math.sin(nf * l) / K
    k = math.sqrt(K)
    tot = 0.0
    for (e, j), c in f.items():
        cv = 0.0
        for i in range(c.degree() + 1):
            ci = c[i]
            cv += (int(ci.p) / int(ci.q)) * nf ** i
        tot += cv * k ** e * sig ** j
    return tot


# ---------------- DiskPolynomial ----------------

def padd(f, g):
    h = dict(f)
    for key, c in g.items():
        s = ladd(h.get(key, {}), c)
        if s:
            h[key] = s
        else:
            h.pop(key, None)
    return h


def pneg(f):
    return {key: lneg(c) for key, c in f.items()}


def psub(f, g):
    return padd(f, pneg(g))


def pmul(f, g):
    h = {}
    for (i1, j1), c1 in f.items():
        for (i2, j2), c2 in g.items():
            if i1 + j1 + i2 + j2 > CAP:
                continue
            c = lmul(c1, c2)
            if c:
                key = (i1 + i2, j1 + j2)
                s = ladd(h.get(key, {}), c)
                if s:
                    h[key] = s
                else:
                    h.pop(key, None)
    return h


def axial(f):
    return {(0, 0): f} if f else {}


def scalar(c):
    return axial(lc(c))


def ppow(f, e):
    r = scalar(1)
    for _ in range(e):
        r = pmul(r, f)
    return r


def psum(*fs):
    r = {}
    for f in fs:
        r = padd(r, f)
    return r


def pint(c, f):
    return {key: lsc(fq(c), d) for key, d in f.items()} if c != 0 else {}


def U():
    return {(1, 0): lc(1)}


def V():
    return {(0, 1): lc(1)}


def Qd():
    return padd(pmul(U(), U()), pmul(V(), V()))


def coef(f, i, j):
    return f.get((i, j), {})


def part(f, m):
    return {key: c for key, c in f.items() if key[0] + key[1] == m}


def thru(f, m):
    return {key: c for key, c in f.items() if key[0] + key[1] <= m}


def du(f):
    return {(i - 1, j): lsc(fq(i), c) for (i, j), c in f.items() if i > 0}


def dv(f):
    return {(i, j - 1): lsc(fq(j), c) for (i, j), c in f.items() if j > 0}


def Rop(f):
    return psub(pmul(U(), dv(f)), pmul(V(), du(f)))


def Dp(f):
    h = {}
    for key, c in f.items():
        d = lD(c)
        if d:
            h[key] = d
    return h


def intV(f):
    return {(i, j + 1): lsc(fq(fmpq(1, j + 1)), c) for (i, j), c in f.items()}


# ---------------- PressureSources ----------------

def mean2(s):
    return axial(lsc(fq(fmpq(1, 2)), ladd(coef(s, 2, 0), coef(s, 0, 2))))


def mean4(s):
    t = ladd(ladd(lsc(fq(3), coef(s, 4, 0)), coef(s, 2, 2)), lsc(fq(3), coef(s, 0, 4)))
    return axial(lsc(fq(fmpq(1, 8)), t))


def harmonic(m):
    z = (scalar(1), {})
    for _ in range(m):
        z = (psub(pmul(U(), z[0]), pmul(V(), z[1])), padd(pmul(V(), z[0]), pmul(U(), z[1])))
    return z


class Model:
    """Profiles p (constants in F), functions k, tau, sigma and the pairs (elements of Lam)."""

    def __init__(self, p, k, tau, sigma, a, b):
        global CAP
        CAP = 4
        self.p, self.k, self.tau, self.sigma, self.a, self.b = p, k, tau, sigma, a, b
        u, v, q = U(), V(), Qd()
        one = scalar(1)
        strength = padd(one, u)
        for m in range(2, 6):
            for j in range(m + 1):
                c = p["b"].get((m - j, j))
                if c is not None and c != ZP:
                    strength = padd(strength, pmul(pmul(scalar(c), ppow(u, m - j)), ppow(v, j)))
        w = psub(strength, one)
        inv = {}
        for e in range(6):
            inv = padd(inv, pmul(scalar(fq((-1) ** e * (e + 1))), ppow(w, e)))
        inv = thru(inv, 5)
        q2, q3 = pmul(q, q), pmul(pmul(q, q), q)
        self.angular = psum(scalar(p["I2"]), pmul(scalar(p["I4"]), q), pmul(scalar(p["I6"]), q2))
        self.speed = psum(scalar(p["n"]), pmul(scalar(p["j2"]), q), pmul(scalar(p["j4"]), q2))
        slope = psum(scalar(p["pp"]), pmul(scalar(p["pp2"]), q), pmul(scalar(p["pp4"]), q2))
        h2 = psub(one, pmul(scalar(p["pp"] * fmpq(1, 2)), q))
        mu2 = mean2(pmul(inv, h2))
        c4 = psub(scalar(fm(2 * p["j2"], p["I2"]) - p["pp2"]), pmul(scalar(p["pp"]), mu2))
        h4 = padd(h2, pmul(pmul(scalar(fq(fmpq(1, 4))), c4), q2))
        mu4 = mean4(pmul(inv, h4))
        c6 = psub(psub(scalar(fm(2 * p["j2"], p["I4"]) + fm(4 * p["j4"], p["I2"]) - p["pp4"]),
                       pmul(scalar(p["pp"]), mu4)), pmul(scalar(p["pp2"]), mu2))
        combined = padd(h4, pmul(pmul(scalar(fq(fmpq(1, 6))), c6), q3))
        self.longitudinal = thru(psub(combined, pmul(pmul(self.speed, q), self.angular)), 6)
        self.density = thru(pmul(inv, combined), 5)
        s = self.density
        f = pmul(slope, psub(psub(psub(s, one), pmul(mean2(s), q)), pmul(mean4(s), q2)))
        f1, f2, f3, f4 = (part(f, i) for i in (1, 2, 3, 4))
        R3 = lambda g: Rop(Rop(Rop(g)))
        ang = psub(psub(psub(pneg(Rop(f1)), pint(fmpq(1, 4), Rop(f2))),
                        pint(fmpq(1, 9), padd(pint(10, Rop(f3)), R3(f3)))),
                   pint(fmpq(1, 64), padd(pint(20, Rop(f4)), R3(f4))))
        ninv = FLD.ninv
        pref = psub(scalar(ninv), pmul(scalar(fm(p["j2"], fm(ninv, ninv))), q))
        self.particular = thru(pmul(pref, ang), 4)
        self.radial = self.particular
        for j in range(1, 5):
            self.radial = padd(self.radial, self.transported(j))

    def transported(self, j):
        r = {}
        for m in range(1, j + 1):
            if j % 2 != m % 2:
                continue
            am, bm = self.a.get((j, m), {}), self.b.get((j, m), {})
            if not am and not bm:
                continue
            hr, hi = harmonic(m)
            r = padd(r, pmul(ppow(Qd(), (j - m) // 2), padd(pmul(axial(am), hr), pmul(axial(bm), hi))))
        return r

    # ---------------- PressureShape ----------------
    def Xl(self, X):
        N, L, T = X
        k, tau = axial(self.k), axial(self.tau)
        return (psub(padd(Dp(N), pmul(k, T)), pmul(tau, L)),
                padd(Dp(L), pmul(tau, N)),
                psub(padd(scalar(1), Dp(T)), pmul(k, N)))

    def W(self, X):
        F = self.Xl(X)
        return tuple(padd(F[i], pmul(self.speed, Rop(X[i]))) for i in range(3))

    @staticmethod
    def dot(a, b):
        return psum(pmul(a[0], b[0]), pmul(a[1], b[1]), pmul(a[2], b[2]))

    @staticmethod
    def det(a, b, c):
        t1 = pmul(psub(pmul(a[1], b[2]), pmul(a[2], b[1])), c[0])
        t2 = pmul(psub(pmul(a[2], b[0]), pmul(a[0], b[2])), c[1])
        t3 = pmul(psub(pmul(a[0], b[1]), pmul(a[1], b[0])), c[2])
        return psum(t1, t2, t3)

    def PuPv(self, X):
        Wv = self.W(X)
        Xu = tuple(du(c) for c in X)
        Xv = tuple(dv(c) for c in X)
        u, v = U(), V()
        Pu = psub(self.dot(Wv, Xu),
                  pmul(self.density, psub(pmul(u, self.radial), pmul(v, self.angular))))
        Pv = psub(self.dot(Wv, Xv),
                  pmul(self.density, padd(pmul(v, self.radial), pmul(u, self.angular))))
        return Pu, Pv

    def euler(self, X):
        Pu, Pv = self.PuPv(X)
        return padd(pmul(U(), Pu), pmul(V(), Pv))

    def longResidual(self, X):
        return psub(self.dot(self.W(X), self.Xl(X)), pmul(self.density, self.longitudinal))

    def jacResidual(self, X):
        Xu = tuple(du(c) for c in X)
        Xv = tuple(dv(c) for c in X)
        return psub(self.det(Xu, Xv, self.Xl(X)), self.density)

    def terminal(self, X, m):
        Pu, Pv = self.PuPv(X)
        return pint(fmpq(1, m + 1), part(psub(du(Pv), dv(Pu)), m - 1))

    def leading(self):
        kinv = lmono(-1)
        return (pmul(axial(kinv), U()),
                pmul(axial(self.k), padd(pmul(axial(self.sigma), U()), V())),
                {})

    def beforeFree(self, m, X):
        N, L, T = X
        t = pint(fmpq(1, m), part(self.euler(X), m))
        Y = (N, L, psub(T, t))
        half_kinv = lmono(-1, 0, fmpq(1, 2))
        a = pmul(axial(half_kinv), part(self.longResidual(Y), m))
        Z = (padd(Y[0], a), Y[1], Y[2])
        b = pmul(axial(self.k), intV(part(self.jacResidual(Z), m - 1)))
        return (Z[0], psub(Z[1], b), Z[2])

    def advance(self, m, X):
        Y = self.beforeFree(m, X)
        c1 = coef(self.terminal(Y, m), m - 2, 1)
        fr = lmul(c1, lmono(-1, 0, FLD.ninv * fmpq(m + 1, m * (m - 1))))
        return (Y[0], padd(Y[1], pmul(axial(fr), ppow(U(), m))), Y[2])

    def rows(self, top):
        """C m i for 2 <= m <= top, 0 <= i < m, from shape d m; the product cap is m at step m."""
        global CAP
        X = self.leading()
        out = {}
        CAP = 1
        Pu, Pv = self.PuPv(X)
        out["curl0"] = coef(psub(du(Pv), dv(Pu)), 0, 0)
        for m in range(2, top + 1):
            CAP = m
            X = self.advance(m, X)
            T = self.terminal(X, m)
            for i in range(m):
                out[(m, i)] = coef(T, m - 1 - i, i)
        CAP = 4
        return out

    def Q(self, rows, m):
        return lsc(FLD.n * fmpq(m - 1), rows[(m, 0)])


# ---------------- the X165 family ----------------

def family(c1, const, v, Va=None, flip_a=False, swap_b=False, no_first=False, a33=None, a22=None):
    """Data of swarm/X165/examples.md at A^2 = c1. `const` holds rational profile constants."""
    global FLD
    FLD = Fld(c1)
    n, A = FLD.n, FLD.A
    An = fm(A, n)
    b = {(2, 0): fq(const["b20"]), (1, 1): fq(0), (0, 2): fq(const["b02"]),
         (3, 0): fq(const["c30"]), (2, 1): fq(0), (1, 2): fq(const["c12"]), (0, 3): fq(0)}
    if swap_b:
        b[(2, 0)], b[(0, 2)] = b[(0, 2)], b[(2, 0)]
    p = {"b": b, "n": n, "I2": An * fmpq(3, 2), "I4": An * fmpq(const["I4"]), "I6": fq(0),
         "j2": fq(0), "j4": fq(0), "pp": fq(const["pp"]), "pp2": fq(0), "pp4": fq(0)}
    k = lmono(1)
    sigma = lmono(0, 1)
    tau = lmono(-2, 0, n * fmpq(1, 2))
    Ksig = lmono(2, 1)                                   # K sigma
    KmA = ladd(lmono(2), lc(-A))                         # K - A
    nv = n * fmpq(v)
    a, bb = {}, {}
    if not no_first:
        a[(1, 1)] = lsc(-nv if not flip_a else nv, Ksig)
        bb[(1, 1)] = lsc(nv, KmA)
    if Va is not None:
        a[(3, 1)] = lsc(-Va, Ksig)
        bb[(3, 1)] = lsc(Va, KmA)
    if a33 is not None:
        a[(3, 3)], bb[(3, 3)] = a33
    if a22 is not None:
        a[(2, 2)], bb[(2, 2)] = a22
    return Model(p, k, tau, sigma, a, bb)


def riccati(md):
    """2 tau + k^2 D sigma + n (k^-2 + k^2 (1 + sigma^2)) - 2 I2."""
    k2 = lmul(md.k, md.k)
    s2 = lmul(md.sigma, md.sigma)
    t = ladd(lsc(fq(2), md.tau), lmul(k2, lD(md.sigma)))
    t = ladd(t, lsc(FLD.n, ladd(lmono(-2), lmul(k2, ladd(lc(1), s2)))))
    return lsub(t, lc(md.p["I2"] * 2))


def pD(md):
    return ladd(lmul(lD(md.k), lmono(-1)), lsc(-FLD.n, md.sigma))


def Yc(md):
    return ladd(lsub(md.tau, lc(md.p["I2"])), lsc(FLD.n, lmono(-2)))


def show(name, f):
    terms = ", ".join(f"k^{e}" + ("*sigma" if j else "") + f": {c}" for (e, j), c in sorted(f.items()))
    print(f"      {name} = {terms if terms else 0}")


# ---------------- T1: first witness of 27 ----------------
print("T1  first witness of 27: X165 family at A^2 = 112/85, zero pressure jets")
C27 = {"b20": fmpq(21791, 17298), "b02": fmpq(115295, 51894), "c30": fmpq(16658873113, 10771948944),
       "c12": fmpq(1500947077, 10771948944), "I4": fmpq(18575556673, 7181299296), "pp": 0}
v27 = fmpq(1972, 8649)
md = family(fmpq(112, 85), C27, v27)
ok("Riccati residual is zero", not riccati(md))
r = md.rows(3)
ok("degree-0 curl on the leading shape is the Riccati residual (zero)", not r["curl0"])
ok("Q2 = 0", not md.Q(r, 2))
ok("C32 = 0", not r[(3, 2)])
ok("Q3 = 0", not md.Q(r, 3))
ok("pivot rows C21 = C31 = 0", not r[(2, 1)] and not r[(3, 1)])
G = ladd(lmul(pD(md), pD(md)), lmul(Yc(md), Yc(md)))
ok("G_c = 9 n^2 (A^2-1)/4, a positive constant",
   G == lc(fm(FLD.n, FLD.n) * (FLD.c1 - 1) * fmpq(9, 4)) and FLD.c1 > 1)
amp = ladd(lmul(md.a[(1, 1)], md.a[(1, 1)]), lmul(md.b[(1, 1)], md.b[(1, 1)]))
ok("a11^2 + b11^2 = n^2 v^2 (A^2-1) > 0", amp == lc(fm(FLD.n, FLD.n) * (FLD.c1 - 1) * v27 * v27))
ok("a11 = -n v K sigma (zero at l = 0, where sigma = 0) obeys D(a,b) = n(-b,a)",
   lD(md.a[(1, 1)]) == lsc(-FLD.n, md.b[(1, 1)]) and lD(md.b[(1, 1)]) == lsc(FLD.n, md.a[(1, 1)]))

# T3a: increment of Q2
md0 = family(fmpq(112, 85), C27, v27, no_first=True)
r0 = md0.rows(2)
inc = lsub(md.Q(r, 2), md0.Q(r0, 2))
want = lsc(fq(fmpq(2, 3)), ladd(lmul(pD(md), md.a[(1, 1)]), lsc(FLD.n, md.b[(1, 1)])))
ok("T3  Q2 changes by 2(p_d a11 + n b11)/3 when the first pair is added", inc == want and bool(want))

# a second pair on the same clock: a + i b = (-K sigma + i (K - A))^2, so D(a, b) = 2n(-b, a)
Ksig_, KmA_ = lmono(2, 1), ladd(lmono(2), lc(-FLD.A))
a22 = lsub(lmul(Ksig_, Ksig_), lmul(KmA_, KmA_))
b22 = lsc(fq(-2), lmul(Ksig_, KmA_))
ok("the test pair (2,2) obeys D(a, b) = 2n(-b, a)",
   lD(a22) == lsc(FLD.n * -2, b22) and lD(b22) == lsc(FLD.n * 2, a22) and bool(a22) and bool(b22))
md2 = family(fmpq(112, 85), C27, v27, a22=(a22, b22))
r2 = md2.rows(3)
ok("T3  the second pair changes C32 by -b22/2 and Q3 by 2 p_d a22 + 3 n b22, and leaves Q2 alone",
   lsub(r2[(3, 2)], r[(3, 2)]) == lsc(fq(fmpq(-1, 2)), b22)
   and lsub(md2.Q(r2, 3), md.Q(r, 3)) == ladd(lsc(fq(2), lmul(pD(md), a22)), lsc(FLD.n * 3, b22))
   and not md2.Q(r2, 2))

# T4: controls
print("T4  controls")
mdc = family(fmpq(112, 85), C27, v27, flip_a=True)
rc = mdc.rows(3)
ok("sign of a11 flipped: P4 fails", bool(mdc.Q(rc, 2)) or bool(rc[(3, 2)]) or bool(mdc.Q(rc, 3)))
mdc = family(fmpq(112, 85), C27, 2 * v27)
rc = mdc.rows(3)
ok("v doubled: Q2 or Q3 fails", bool(mdc.Q(rc, 2)) or bool(mdc.Q(rc, 3)))
mdc = family(fmpq(112, 85), C27, v27, swap_b=True)
rc = mdc.rows(3)
ok("b20 and b02 swapped: P4 fails", bool(mdc.Q(rc, 2)) or bool(rc[(3, 2)]) or bool(mdc.Q(rc, 3)))

# ---------------- T2: first witness of 28 ----------------
print("T2  first witness of 28: X165 family at A^2 = 5308912/2419885 with the cubic of index one")
c1 = fmpq(5308912, 2419885)
den = 219 * c1 + 28
C28 = {"b20": (7143267 * c1 ** 2 + 920248 * c1 + 175616) / (26244 * c1 * den),
       "b02": (10781445 * c1 ** 2 + 4118632 * c1 + 175616) / (26244 * c1 * den),
       "pp": 28 * (85 * c1 - 112) / (6561 * c1),
       "c30": (1528031445239 * c1 ** 3 - 27214160764 * c1 ** 2 + 18435678464 * c1 + 99574272)
              / (17006112 * c1 * den ** 2),
       "c12": (447387672251 * c1 ** 3 - 400512654220 * c1 ** 2 - 11627115136 * c1 + 99574272)
              / (17006112 * c1 * den ** 2),
       "I4": (100601079449 * c1 ** 3 + 153553778 * c1 ** 2 + 8909378744 * c1 - 127135008)
             / (708588 * c1 * den ** 2)}
v28 = (117181 * c1 - 136864) / (53217 * c1 + 6804)
ok("v = 36/37 and pp > 0", v28 == fmpq(36, 37) and C28["pp"] > 0)
FLD = Fld(c1)
Va = fm(fm(FLD.A, FLD.n), fm(FLD.n, FLD.n)) * fmpq(-58676507714214142240, 580772104607475459)
md = family(c1, C28, v28, Va=Va)
ok("Riccati residual is zero", not riccati(md))
r = md.rows(4)
ok("Q2 = 0", not md.Q(r, 2))
ok("C32 = 0", not r[(3, 2)])
ok("Q3 = 0", not md.Q(r, 3))
ok("C43 = 0", not r[(4, 3)])
ok("pivot rows C21 = C31 = C41 = 0", not r[(2, 1)] and not r[(3, 1)] and not r[(4, 1)])
n3 = fm(FLD.n, fm(FLD.n, FLD.n))
n4 = fm(n3, FLD.n)
C42, Q4 = r[(4, 2)], md.Q(r, 4)
show("C42", C42)
show("Q4", Q4)
ok("C42 is not zero; its [k^4] coefficient is -108/37 n^3",
   bool(C42) and C42.get((4, 0)) == n3 * fmpq(-108, 37))
ok("Q4 is not zero; its [k^4] coefficient is 540/37 n^4",
   bool(Q4) and Q4.get((4, 0)) == n4 * fmpq(540, 37))
x42, x4 = lval(C42, 0.3), lval(Q4, 0.3)
print(f"      at l = 0.3 (float): C42 = {x42:.6e}, Q4 = {x4:.6e}")
ok("C42 and Q4 are nonzero at l = 0.3 (float)", abs(x42) > 1e-6 and abs(x4) > 1e-6)
amp1 = ladd(lmul(md.a[(1, 1)], md.a[(1, 1)]), lmul(md.b[(1, 1)], md.b[(1, 1)]))
amp3 = ladd(lmul(md.a[(3, 1)], md.a[(3, 1)]), lmul(md.b[(3, 1)], md.b[(3, 1)]))
ok("pairs (1,1) and (3,1) have constant nonzero squared amplitude",
   set(amp1) == {(0, 0)} and set(amp3) == {(0, 0)})
ok("oscillator law for (3,1): D(a,b) = n(-b,a)",
   lD(md.a[(3, 1)]) == lsc(-FLD.n, md.b[(3, 1)]) and lD(md.b[(3, 1)]) == lsc(FLD.n, md.a[(3, 1)]))

# T3b: increment of C43 from the cubic pairs, with a (3,3) pair as well
a33 = lmono(6, 1)                     # this increment has no derivative of the pair: any a33, b33 will do
b33 = lmono(3, 0)
mdA = family(c1, C28, v28, Va=Va, a33=(a33, b33))
mdB = family(c1, C28, v28)
rA, rB = mdA.rows(4), mdB.rows(4)
inc = lsub(rA[(4, 3)], rB[(4, 3)])
want = lsc(fq(fmpq(1, 5)), lsub(lsc(fq(3), a33), mdA.a[(3, 1)]))
ok("T3  C43 changes by (3 a33 - a31)/5 when the cubic pairs are added", inc == want)

# ---------------- T5: G_c = 0 forces the conic ----------------
print("T5  G_c = 0")
l, nn, AA, ph = sp.symbols("l n A phi", real=True)
w = AA + sp.sqrt(AA ** 2 - 1) * sp.cos(2 * nn * l + ph)
ode = 2 * w * sp.diff(w, l, 2) - sp.diff(w, l) ** 2 + 4 * nn ** 2 * (w ** 2 - 1)
ok("w = A + sqrt(A^2-1) cos(2 n l + phi) solves 2 w w'' - w'^2 + 4 n^2 (w^2 - 1) = 0",
   sp.simplify(sp.expand(ode)) == 0)
w0, w1 = sp.symbols("w0 w1", real=True)
Aof = (w0 ** 2 + 1 + w1 ** 2 / (4 * nn ** 2)) / (2 * w0)
ok("first integral: (w0 - A)^2 + w1^2/(4 n^2) = A^2 - 1 for A = (w0^2 + 1 + w1^2/(4n^2))/(2 w0)",
   sp.simplify((w0 - Aof) ** 2 + w1 ** 2 / (4 * nn ** 2) - (Aof ** 2 - 1)) == 0)
kk = sp.Function("k")(l)
x_ = -sp.diff(kk, l) / kk                                 # p_d = 0
tau_minus_I2 = -nn / kk ** 2                              # Y_c = 0
sig = -x_ / nn
ric = 2 * tau_minus_I2 + kk ** 2 * sp.diff(sig, l) + nn * (kk ** -2 + kk ** 2 * (1 + sig ** 2))
W_ = sp.Function("w")(l)
ric_w = sp.simplify(ric.subs(kk, sp.sqrt(W_)).doit() * 4 * nn * W_)
target = 2 * W_ * sp.diff(W_, l, 2) - sp.diff(W_, l) ** 2 + 4 * nn ** 2 * (W_ ** 2 - 1)
ok("with p_d = Y_c = 0 the Riccati residual is that equation for w = k^2 (up to the unit 4 n w)",
   sp.simplify(ric_w - target) == 0)

# ---------------- T6: the conic of the second witness of 28 ----------------
print("T6  second witness of 28 (structure only)")
I2s, Vs = sp.symbols("I2 V", real=True)
Ks = AA + sp.sqrt(AA ** 2 - 1) * sp.cos(2 * nn * l)
ks = sp.sqrt(Ks)
sg = sp.diff(ks, l) / (nn * ks)
ta = I2s - nn / Ks
ric6 = 2 * ta + Ks * sp.diff(sg, l) + nn * (1 / Ks + Ks * (1 + sg ** 2)) - 2 * I2s
ok("Riccati holds on the conic", sp.simplify(ric6) == 0)
ok("p_d = Dk/k - n sigma = 0 and Y_c = tau - I2 + n/K = 0",
   sp.simplify(sp.diff(ks, l) / ks - nn * sg) == 0 and sp.simplify(ta - I2s + nn / Ks) == 0)
a22, b22 = Vs * Ks * sg, Vs * (Ks - AA)
ok("(a22, b22) = V(K sigma, K - A): D(a, b) = 2n(-b, a), a^2 + b^2 = V^2 (A^2 - 1)",
   sp.simplify(sp.diff(a22, l) + 2 * nn * b22) == 0 and sp.simplify(sp.diff(b22, l) - 2 * nn * a22) == 0
   and sp.simplify(a22 ** 2 + b22 ** 2 - Vs ** 2 * (AA ** 2 - 1)) == 0)

# ---------------- T7: second witness of 27 ----------------
print("T7  second witness of 27")
m_ = sp.symbols("m", positive=True, integer=True)
k7, s7, n7 = sp.exp(l), l, -1
t7 = (sp.exp(-2 * l) + l ** 2 * sp.exp(2 * l)) / 2
ric7 = 2 * t7 + k7 ** 2 * sp.diff(s7, l) + n7 * (k7 ** -2 + k7 ** 2 * (1 + s7 ** 2))
ok("Riccati with I2 = 0", sp.simplify(ric7) == 0)
a7, b7 = sp.cos(m_ * l), -sp.sin(m_ * l)
ok("(cos(ml), -sin(ml)): D(a, b) = m n (-b, a) at n = -1, a^2 + b^2 = 1",
   sp.simplify(sp.diff(a7, l) + m_ * n7 * b7) == 0 and sp.simplify(sp.diff(b7, l) - m_ * n7 * a7) == 0
   and sp.simplify(a7 ** 2 + b7 ** 2 - 1) == 0)
ok("x = -n sigma = l, so the three series at 0 are e^z, e^{iz}, z", sp.simplify(-n7 * s7 - l) == 0)

print(f"ALL {passed} CHECKS PASSED in {time.time() - t0:.0f} s")
