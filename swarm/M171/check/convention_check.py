"""Convention check of the Lean definitions of lane M171 (QS/Defs/FieldFunctions, Frames, Profile, AxisData)
against the frozen data QS/Data/TStar4.lean, on exact quasisymmetric vacuum fields.

For a vacuum field B = grad chi with a Killing symmetry u, and a point p0 of its axis, the script computes,
from the Taylor series of chi at p0 and from nothing else, exactly as the Lean definitions say:
  F = |B|^2, G = B(F), H = B(G), W = (grad F x grad G).B                       (FieldFunctions)
  the profile jets: H = h(F, G), W = w(F, G) solved for the Taylor coefficients of h, w at (1, 0), with the
    residual of the overdetermined linear systems checked; the 14 constants                     (Profile)
  the arc sigma' = B(sigma), a Bishop frame (e1' = -<T', e1> T, e2 = T x e1), K = <T', e1> + i <T', e2>  (Frames)
  Q = (M11 - M22)/4 + i (M12 + M21)/4, M_jk = <DB e_j, e_k>, g = K' + 2 conj(K) Q, P = (t, c, d, a, u, v, eta)
                                                                                                (AxisData)
and then checks
  (L2)  g' = h_F K - 2 conj(g) Q,  4 Im(conj(K) g) = W(p0),  h(1, 0) = 0                         (QS.Level2)
  P'(0) = D(P(0)) for the seven components and R_0 = R_1 = R_2 = R_3 = 0 at P(0)                 (QS.Bridge)
with D and the rows decoded from lean/QS/Data/TStar4.lean (the frozen file itself, base-24 codes).
For a Killing field P is constant, so P' = D(P) is checked in the form P'(0) = 0 = D(P(0)).

Fields: (A) axisymmetric, chi = phi + f(R, z), u = d/dphi, axis the unit circle, exact rational arithmetic;
        (B) helical, chi = (z + eps I_1(k r) sin(phi - k z))/b, u = b (d/dz + k d/dphi), axis a helix, mpmath.
Negative controls: the same computation with one convention changed must fail.
(C) For arbitrary (not stationary) data: the components t, c, d, a of P' = D(P) are identities in K, Kbar, g, gbar,
    Q, Qbar, Q', Qbar' given (L2) and its conjugate and delta = K gbar - Kbar g (sympy, symbolic, against the frozen
    D_t, D_c, D_d, D_a and QS.chartPoint). The components u, v, eta and the rows need levels 3-5 of the hierarchy and
    are not tested off the stationary points (no exact non-Killing field is known).

Run: swarm/sw run M171 swarm/M171/check/convention_check.py     (about a minute)
"""
import re
import sys
from fractions import Fraction
from itertools import product
from math import factorial
from pathlib import Path

import mpmath as mp

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "lean/QS/Data/TStar4.lean"
mp.mp.dps = 60

# ---------------------------------------------------------------------------------------------------------
# the frozen data
SYMBOLS = ("t c d a u v e ti ci di dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG").split()


def factors(n):
    """QS.TStar.factors: bijective base 24."""
    out = []
    while n > 0:
        out.append((n - 1) % 24)
        n = (n - 1) // 24
    return out


def load_tables():
    text = DATA.read_text()
    chunks = {}
    for m in re.finditer(r"def (\w+_terms\d+) : List \(ℤ × ℕ\) :=\s*\[(.*?)\]", text, re.S):
        chunks[m.group(1)] = [(int(a), int(b)) for a, b in re.findall(r"\((-?\d+), (\d+)\)", m.group(2))]
    tables = {}
    for m in re.finditer(r"def (\w+) : TermTable where\s*scale := (\d+) / (\d+)\s*chunks := \[(.*?)\]", text, re.S):
        names = re.findall(r"\w+", m.group(4))
        terms = [t for n in names for t in chunks[n]]
        tables[m.group(1)] = (Fraction(int(m.group(2)), int(m.group(3))), terms)
    return tables


def table_eval(table, z, conv):
    """QS.TStar.TermTable.eval: scale * sum of coefficient * product of the symbols."""
    scale, terms = table
    total = 0
    for coef, code in terms:
        prod = coef
        for i in factors(code):
            prod = prod * z[i]
        total = total + prod
    return total * conv(scale)


# ---------------------------------------------------------------------------------------------------------
# complex numbers over a real field (Fraction or mpf)
class C:
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re, self.im = re, im

    @staticmethod
    def of(x):
        return x if isinstance(x, C) else C(x, 0)

    def __add__(self, o):
        o = C.of(o)
        return C(self.re + o.re, self.im + o.im)

    __radd__ = __add__

    def __neg__(self):
        return C(-self.re, -self.im)

    def __sub__(self, o):
        return self + (-C.of(o))

    def __rsub__(self, o):
        return C.of(o) - self

    def __mul__(self, o):
        o = C.of(o)
        return C(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    __rmul__ = __mul__

    def conj(self):
        return C(self.re, -self.im)

    def inv(self):
        n = self.re * self.re + self.im * self.im
        return C(self.re / n, -self.im / n)

    def __truediv__(self, o):
        return self * C.of(o).inv()

    def __rtruediv__(self, o):
        return C.of(o) * self.inv()

    def __eq__(self, o):
        o = C.of(o)
        return self.re == o.re and self.im == o.im

    def __ne__(self, o):
        return not self == o

    def size(self):
        return max(abs(self.re), abs(self.im))

    def __repr__(self):
        def f(x):
            return str(x) if isinstance(x, (Fraction, int)) else mp.nstr(x, 12)
        return f"({f(self.re)}) + ({f(self.im)}) i"


# ---------------------------------------------------------------------------------------------------------
# truncated power series in three variables (X, Y, Z), valid through total degree N
class Ser:
    __slots__ = ("c", "N")

    def __init__(self, c, N):
        self.c = {k: v for k, v in c.items() if v != 0}
        self.N = N

    @staticmethod
    def const(v, N):
        return Ser({(0, 0, 0): v}, N)

    @staticmethod
    def var(i, N):
        e = [0, 0, 0]
        e[i] = 1
        return Ser({tuple(e): 1}, N)

    def __add__(self, o):
        if not isinstance(o, Ser):
            o = Ser.const(o, self.N)
        N = min(self.N, o.N)
        c = {k: v for k, v in self.c.items() if sum(k) <= N}
        for k, v in o.c.items():
            if sum(k) <= N:
                c[k] = c.get(k, 0) + v
        return Ser(c, N)

    __radd__ = __add__

    def __neg__(self):
        return Ser({k: -v for k, v in self.c.items()}, self.N)

    def __sub__(self, o):
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, Ser):
            return Ser({k: v * o for k, v in self.c.items()}, self.N)
        N = min(self.N, o.N)
        c = {}
        ot = [(k, sum(k), v) for k, v in o.c.items()]
        for k1, v1 in self.c.items():
            d1 = sum(k1)
            for k2, d2, v2 in ot:
                if d1 + d2 <= N:
                    k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2])
                    c[k] = c.get(k, 0) + v1 * v2
        return Ser(c, N)

    __rmul__ = __mul__

    def d(self, i):
        c = {}
        for k, v in self.c.items():
            if k[i] > 0:
                kk = list(k)
                kk[i] -= 1
                c[tuple(kk)] = v * k[i]
        return Ser(c, self.N - 1)

    def at0(self):
        return self.c.get((0, 0, 0), 0)

    def trunc(self, N):
        return Ser({k: v for k, v in self.c.items() if sum(k) <= N}, min(N, self.N))

    def pw(self, n):
        r = Ser.const(1, self.N)
        for _ in range(n):
            r = r * self
        return r


def grad(f):
    return [f.d(0), f.d(1), f.d(2)]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


# ---------------------------------------------------------------------------------------------------------
# truncated power series in s with coefficients in a ring (real field or C)
class S1:
    __slots__ = ("a",)

    def __init__(self, a):
        self.a = list(a)

    def __len__(self):
        return len(self.a)

    def __add__(self, o):
        n = min(len(self), len(o))
        return S1([self.a[i] + o.a[i] for i in range(n)])

    def __neg__(self):
        return S1([-x for x in self.a])

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        if not isinstance(o, S1):
            return S1([x * o for x in self.a])
        n = min(len(self), len(o))
        out = []
        for k in range(n):
            t = self.a[0] * o.a[k]
            for i in range(1, k + 1):
                t = t + self.a[i] * o.a[k - i]
            out.append(t)
        return S1(out)

    __rmul__ = __mul__

    def der(self):
        return S1([self.a[i] * i for i in range(1, len(self))])

    def integ(self, c0, conv):
        return S1([c0] + [self.a[i] * conv(Fraction(1, i + 1)) for i in range(len(self))])

    def conj(self):
        return S1([x.conj() for x in self.a])

    def inv(self):
        b0 = 1 / self.a[0]
        out = [b0]
        for k in range(1, len(self)):
            t = self.a[1] * out[k - 1]
            for i in range(2, k + 1):
                t = t + self.a[i] * out[k - i]
            out.append(-(t * b0))
        return S1(out)


def solve_exact_or_ls(rows, rhs, nun, is_zero):
    """Solve the overdetermined linear system rows * x = rhs (Gaussian elimination with pivoting); return x and the
    largest residual over all equations."""
    A = [list(r) + [b] for r, b in zip(rows, rhs)]
    m = len(A)
    piv = []
    r = 0
    for col in range(nun):
        best = max(range(r, m), key=lambda i: abs(A[i][col]))
        if is_zero(A[best][col]):
            raise RuntimeError(f"profile system: no pivot in column {col} (dF, dG dependent?)")
        A[r], A[best] = A[best], A[r]
        p = A[r][col]
        A[r] = [x / p for x in A[r]]
        for i in range(m):
            if i != r and A[i][col] != 0:
                f = A[i][col]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(col)
        r += 1
    x = [A[i][nun] for i in range(nun)]
    resid = max([abs(A[i][nun]) for i in range(nun, m)] + [0])
    return x, resid


# ---------------------------------------------------------------------------------------------------------
def analyse(name, chi, e1_0, conv, is_zero, tables, control=None, verbose=True):
    """chi: Ser valid through degree 7 at the axis point p0 (the origin of the series variables)."""
    out = []
    say = out.append
    ok = True

    def check(label, value):
        nonlocal ok
        good = is_zero(value)
        ok = ok and good
        size = value.size() if isinstance(value, C) else abs(value)
        shown = "0" if size == 0 else mp.nstr(mp.mpf(size.numerator) / size.denominator
                                              if isinstance(size, Fraction) else size, 5)
        say(f"    {'ok  ' if good else 'FAIL'} {label}: |value| = {shown}")

    B = grad(chi)                                    # valid through degree 6
    F = dot(B, B)                                    # QS.fieldF
    dF = grad(F)
    G = dot(B, dF)                                   # QS.fieldG = fderiv F (B)
    dG = grad(G)
    H = dot(B, dG)                                   # QS.fieldH
    W = dot(cross(dF, dG), B)                        # QS.fieldW
    if control == "W sign":
        W = -W
    along = lambda f: dot(B, grad(f))                # d/ds along sigma' = B(sigma)
    say(f"  F(p0) - 1 = {F.at0() - 1}, G(p0) = {G.at0()}, H(p0) = {H.at0()}, W(p0) = {W.at0()}")
    check("|B(p0)|^2 = 1 (normalized)", F.at0() - 1)
    f = F
    for j in range(1, 5):
        f = along(f)
        check(f"(d/ds)^{j} F = 0 at p0 (|B| = 1 along the arc, to the order used)", f.at0())

    # ---- the profile: H = h(F, G), W = w(F, G), Taylor coefficients at (1, 0)
    fm = F - 1

    def profile(target, order):
        idx = [(a, b) for a in range(order + 1) for b in range(order + 1 - a)]
        basis = [(fm.pw(a) * G.pw(b)).trunc(order) for a, b in idx]
        monos = [k for k in product(range(order + 1), repeat=3) if sum(k) <= order]
        rows = [[bs.c.get(k, 0) for bs in basis] for k in monos]
        rhs = [target.c.get(k, 0) for k in monos]
        x, resid = solve_exact_or_ls(rows, rhs, len(idx), is_zero)
        # x[(a, b)] is the coefficient of f^a G^b; the derivative is a! b! times it
        return {ab: v * factorial(ab[0]) * factorial(ab[1]) for ab, v in zip(idx, x)}, resid

    h, rh = profile(H.trunc(4), 4)
    w, rw = profile(W.trunc(3), 3)
    check("H = h(F, G) through degree 4 (residual of the linear system)", rh)
    check("W = w(F, G) through degree 3 (residual of the linear system)", rw)
    w0 = w[(0, 0)]
    # L = log(w / w0): Taylor coefficients through order 3, L = v - v^2/2 + v^3/3, v = w/w0 - 1
    def mul2(p, q, order=3):
        r = {}
        for (a, b), x in p.items():
            for (c_, d_), y in q.items():
                if a + b + c_ + d_ <= order:
                    r[(a + c_, b + d_)] = r.get((a + c_, b + d_), 0) + x * y
        return r
    v = {ab: val / w0 / (factorial(ab[0]) * factorial(ab[1])) for ab, val in w.items() if ab != (0, 0)}
    v2 = mul2(v, v)
    v3 = mul2(v2, v)
    Lc = {}
    for ab in [(a, b) for a in range(4) for b in range(4 - a)]:
        Lc[ab] = (v.get(ab, 0) - v2.get(ab, 0) * conv(Fraction(1, 2)) + v3.get(ab, 0) * conv(Fraction(1, 3))) \
            * factorial(ab[0]) * factorial(ab[1])
    consts = dict(hF=h[(1, 0)], hFF=h[(2, 0)], hFFF=h[(3, 0)], hFFFF=h[(4, 0)],
                  omF=Lc[(1, 0)], omG=Lc[(0, 1)], lFF=Lc[(2, 0)], lFG=Lc[(1, 1)], lGG=Lc[(0, 2)],
                  mFFF=Lc[(3, 0)], mFFG=Lc[(2, 1)], mFGG=Lc[(1, 2)], mGGG=Lc[(0, 3)])
    if control == "G derivatives swapped":
        consts["omF"], consts["omG"] = consts["omG"], consts["omF"]
    dl = C(0, -w0 * conv(Fraction(1, 2)))            # delta = -i w0 / 2  (QS.profileConstants.dl)
    if control == "delta sign":
        dl = -dl
    say(f"  w0 = w(1,0) = {w0}; h_F = {consts['hF']}")
    check("h(1, 0) = 0", h[(0, 0)])
    check("h_G(1, 0) = 0 (M156 Prop. 7(b))", h[(0, 1)])
    check("h_GG = omega_F (profile relation (D))", h[(0, 2)] - consts["omF"])
    check("h_FG = h_F omega_G (profile relation (D))", h[(1, 1)] - consts["hF"] * consts["omG"])
    check("w(1, 0) = W(p0)", w0 - W.at0())

    # ---- the arc, the frame, K, Q, g
    J = 5                                            # series in s through s^(J-1)
    Tj = [B]
    for _ in range(J):
        Tj.append([along(c) for c in Tj[-1]])
    T = [S1([Tj[j][i].at0() * conv(Fraction(1, factorial(j))) for j in range(J + 1)]) for i in range(3)]
    DB = [[B[b].d(a) for b in range(3)] for a in range(3)]      # DB[a][b] = d_a B_b
    Mj = [DB]
    for _ in range(J - 1):
        Mj.append([[along(c) for c in row] for row in Mj[-1]])
    M = [[S1([Mj[j][a][b].at0() * conv(Fraction(1, factorial(j))) for j in range(J)]) for b in range(3)]
         for a in range(3)]
    Tp = [c.der() for c in T]                        # T', through s^(J-1)

    def vdot(a, b):
        return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

    def vcross(a, b):
        return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]

    e1 = [S1([e1_0[i]] + [0] * (J - 1)) for i in range(3)]
    for _ in range(J):                               # Picard iteration for e1' = -<T', e1> T
        k1 = vdot(Tp, e1)
        e1 = [(-(k1 * T[i])).integ(e1_0[i], conv) for i in range(3)]
        e1 = [S1(c.a[:J]) for c in e1]
    e2 = vcross(T, e1)                               # e2 = T x e1
    if control == "frame orientation":
        e2 = [-c for c in e2]
    check("<T, e1> = 0 at p0", vdot(T, e1).a[0])
    check("|e1| = 1 at p0", vdot(e1, e1).a[0] - 1)
    k2 = vdot(Tp, e2)
    k1 = vdot(Tp, e1)
    for j in range(J - 1):                           # e2 is parallel too: e2' + <T', e2> T = 0
        d2 = [(e2[i].der() + k2 * T[i]).a[j] for i in range(3)]
        check(f"e2' = -<T', e2> T, coefficient of s^{j}", max(abs(x) for x in d2))
    n = J - 1
    K = S1([C(k1.a[j], k2.a[j]) for j in range(n)])  # QS.complexCurvature

    def Mq(a, b):                                    # <DB(sigma) a, b> = sum_{i,j} a_i d_i B_j b_j
        t = None
        for i in range(3):
            for j in range(3):
                term = a[i] * M[i][j] * b[j]
                t = term if t is None else t + term
        return t
    q_re = (Mq(e1, e1) - Mq(e2, e2)) * conv(Fraction(1, 4))
    q_im = (Mq(e1, e2) + Mq(e2, e1)) * conv(Fraction(1, 4))
    if control == "Q conjugate":
        q_im = -q_im
    Q = S1([C(q_re.a[j], q_im.a[j]) for j in range(n)])         # QS.quadrupole
    g = K.der() + (K.conj() * Q) * 2                            # QS.axisG, through s^(n-2)
    say(f"  K(0) = {K.a[0]}, Q(0) = {Q.a[0]}, g(0) = {g.a[0]}")
    say(f"  K'(0) = {K.a[1]}, Q'(0) = {Q.a[1]}")

    # ---- (L2), QS.Level2
    lhs = g.der()
    rhs = K * C(consts["hF"]) - (g.conj() * Q) * 2
    for j in range(min(len(lhs), len(rhs), 2)):
        check(f"(L2) g' = h_F K - 2 conj(g) Q, coefficient of s^{j}", lhs.a[j] - rhs.a[j])
    kg = K.conj() * g
    check("(L2) 4 Im(conj(K) g) = W(p0)", 4 * kg.a[0].im - W.at0())
    check("delta = K conj(g) - conj(K) g  (= -i w0/2)", (K * g.conj() - K.conj() * g).a[0] - dl)

    # ---- the frame quotient P, QS.frameQuotient / QS.chartPoint
    Kb, Qb = K.conj(), Q.conj()
    Q1, Q2 = Q.der(), Q.der().der()
    Qb1, Qb2 = Q1.conj(), Q2.conj()
    half = C(conv(Fraction(1, 2)))
    P = dict(t=(K * Kb).inv(), c=Q * Kb * K.inv(), d=Qb * K * Kb.inv(), a=g * K.inv(),
             u=Q1 * Q.inv(), v=Qb1 * Qb.inv(), e=(Q2 * Q.inv() - Qb2 * Qb.inv()) * half)
    if control == "u, v swapped":
        P["u"], P["v"] = P["v"], P["u"]
    P0 = {k: s.a[0] for k, s in P.items()}
    for k_ in "tcdauve":
        say(f"  P.{k_ if k_ != 'e' else 'eta'}(0) = {P0[k_]}")
    z = [P0[k_] for k_ in "tcdauve"] + [1 / P0["t"], 1 / P0["c"], 1 / P0["d"], dl] + \
        [C(consts[k_]) for k_ in SYMBOLS[11:]]
    for k_ in "tcdauve":
        Dk = table_eval(tables["D_" + k_], z, lambda q: C(conv(q)))
        if len(P[k_].a) > 1:
            check(f"P' = D(P): component {k_ if k_ != 'e' else 'eta'}: D(P(0)) - P'(0)", Dk - P[k_].a[1])
            check(f"           component {k_ if k_ != 'e' else 'eta'}: D(P(0)) alone", Dk)
        else:
            check(f"P' = D(P): component {k_ if k_ != 'e' else 'eta'}: D(P(0)) (P' not computed)", Dk)
    for r in ("R0_Xi", "R1_W12", "R2_W21", "R3_H04"):
        check(f"row {r} at P(0)", table_eval(tables[r], z, lambda q: C(conv(q))))
    if verbose:
        print(f"== {name}" + (f"   [negative control: {control}]" if control else ""))
        print("\n".join(out))
    return ok


# ---------------------------------------------------------------------------------------------------------
# (A) axisymmetric fields, exact
def axisymmetric_chi(al, nu, be, ep, N=7):
    """chi = phi + al (R^2 - 2 z^2 - 2 log R) + nu z log R + be (2 z^3 - 3 z R^2 + 3 z)
             + ep (8 z^4 - 24 z^2 R^2 + 3 R^4 - 12 log R),   expanded at (x, y, z) = (1, 0, 0).
    Every term is harmonic, and grad f = 0 at (R, z) = (1, 0)."""
    X, Y, Z = (Ser.var(i, N) for i in range(3))
    one = Ser.const(Fraction(1), N)
    # log(1 + X + iY) = sum (-1)^(n+1) (X + iY)^n / n: real part log R, imaginary part phi
    re, im = one * 0, one * 0
    pr, pi = one, one * 0                                  # (X + iY)^n
    for n in range(1, N + 1):
        pr, pi = pr * X - pi * Y, pr * Y + pi * X
        sgn = Fraction((-1) ** (n + 1), n)
        re, im = re + pr * sgn, im + pi * sgn
    logR, phi = re, im
    R2 = (one + X) * (one + X) + Y * Y
    chi = phi + (R2 - Z * Z * 2 - logR * 2) * al + Z * logR * nu \
        + (Z * Z * Z * 2 - Z * R2 * 3 + Z * 3) * be \
        + (Z.pw(4) * 8 - Z * Z * R2 * 24 + R2 * R2 * 3 - logR * 12) * ep
    return chi


# (B) the helical field of swarm/M126/lane/code/test_helical.py, mpmath
def helical_chi(eps, k, N=7):
    eps, k = mp.mpf(eps), mp.mpf(k)
    r0 = mp.findroot(lambda r: eps * mp.besseli(1, k * r) * (1 + k * k * r * r) - k * r * r, mp.mpf("0.3"))
    # I_1(k r) e^{i phi} = (k w / 2) Phi(k^2 w wbar / 4),  Phi(q) = sum_j q^j / (j! (j+1)!),  w = x + i y
    q0 = k * k * r0 * r0 / 4
    dPhi = [mp.nsum(lambda j: q0 ** j / (mp.factorial(j) * mp.factorial(j + m + 1)), [0, mp.inf]) for m in range(N + 1)]
    X, Y, Z = (Ser.var(i, N) for i in range(3))
    one = Ser.const(mp.mpf(1), N)
    dq = (X * (2 * r0) + X * X + Y * Y) * (k * k / 4)       # q - q0
    Phi = one * 0
    for m in range(N + 1):
        Phi = Phi + dq.pw(m) * (dPhi[m] / mp.factorial(m))
    # real and imaginary parts of w Phi e^{-i k Z}
    cr, ci = one, one * 0                                   # e^{-i k Z}
    tr, ti = one, one * 0
    for n in range(1, N + 1):
        tr, ti = ti * Z * (k / n), -(tr * Z) * (k / n)      # multiply by (-i k Z)/n
        cr, ci = cr + tr, ci + ti
    wr, wi = (X + r0) * Phi, Y * Phi
    im = wr * ci + wi * cr
    chi0 = Z + im * (eps * k / 2)
    Bax = [c.at0() for c in grad(chi0)]
    b = mp.sqrt(sum(x * x for x in Bax))
    chi = chi0 * (1 / b)
    Tax = [x / b for x in Bax]
    return chi, r0, b, Tax


def symbolic_L2_check(tables):
    """(C): with K' = g - 2 Kb Q, Kb' = gb - 2 K Qb, g' = hF K - 2 gb Q, gb' = hF Kb - 2 g Qb (barred symbols
    independent), the chart point of QS.chartPoint satisfies P' = D(P) in the components t, c, d, a, with
    dl = K gb - Kb g."""
    import sympy as sp
    K, Kb, g, gb, Q, Qb, Q1, Qb1, Q2, Qb2, hF = sp.symbols("K Kb g gb Q Qb Q1 Qb1 Q2 Qb2 hF")
    rule = {K: g - 2 * Kb * Q, Kb: gb - 2 * K * Qb, g: hF * K - 2 * gb * Q, gb: hF * Kb - 2 * g * Qb,
            Q: Q1, Qb: Qb1, Q1: Q2, Qb1: Qb2}
    dds = lambda f: sum(sp.diff(f, x) * r for x, r in rule.items())
    P = dict(t=1 / (K * Kb), c=Q * Kb / K, d=Qb * K / Kb, a=g / K, u=Q1 / Q, v=Qb1 / Qb,
             e=(Q2 / Q - Qb2 / Qb) / 2)
    z = [P[k_] for k_ in "tcdauve"] + [1 / P["t"], 1 / P["c"], 1 / P["d"], K * gb - Kb * g, hF] + [0] * 12
    good = True
    for k_ in "tcda":
        scale, terms = tables["D_" + k_]
        val = 0
        for coef, code in terms:
            prod = sp.Integer(coef)
            for i in factors(code):
                prod = prod * z[i]
            val += prod
        diff = sp.simplify(val * sp.Rational(scale.numerator, scale.denominator) - dds(P[k_]))
        print(f"    {'ok  ' if diff == 0 else 'FAIL'} component {k_}: D(P) - P' = {diff} identically, given (L2)")
        good = good and diff == 0
    return good


def main():
    tables = load_tables()
    print("frozen data:", DATA.relative_to(ROOT), {k: len(v[1]) for k, v in tables.items()})
    # the decoder against a row written out in swarm/M146/attach/rows/field.txt: D_t = -2at + 2ct + 2dt - dl t^2
    z = [Fraction(n) for n in (2, 3, 5, 7, 11, 13, 17)] + [Fraction(1, 2), Fraction(1, 3), Fraction(1, 5)] \
        + [Fraction(19)] + [Fraction(0)] * 13
    assert table_eval(tables["D_t"], z, lambda q: q) == -2 * 7 * 2 + 2 * 3 * 2 + 2 * 5 * 2 - 19 * 4
    results = []
    ex = dict(conv=lambda q: q, is_zero=lambda v: (v.size() if isinstance(v, C) else v) == 0, tables=tables)
    F_ = Fraction
    cases = [("A0 axisymmetric, chi = phi + z log R (al=0, nu=1, be=0, ep=0), the field of the Lean witnesses; "
              "e1(0) = (-1,0,0)", (F_(0), F_(1), 0, 0), [F_(-1), F_(0), F_(0)]),
             ("A1 axisymmetric, al=1/3, nu=1/2, be=0, ep=0; e1(0) = (-1,0,0)",
              (F_(1, 3), F_(1, 2), 0, 0), [F_(-1), F_(0), F_(0)]),
             ("A2 axisymmetric, al=1/3, nu=1/2, be=1/5, ep=-1/7; e1(0) = (3/5,0,4/5)",
              (F_(1, 3), F_(1, 2), F_(1, 5), F_(-1, 7)), [F_(3, 5), F_(0), F_(4, 5)]),
             ("A3 axisymmetric, al=-2, nu=-3/4, be=1/2, ep=1/9; e1(0) = (5/13,0,-12/13)",
              (F_(-2), F_(-3, 4), F_(1, 2), F_(1, 9)), [F_(5, 13), F_(0), F_(-12, 13)])]
    for name, par, e1 in cases:
        results.append(analyse(name, axisymmetric_chi(*par), e1, **ex))
    tol = mp.mpf(10) ** (-30)
    nm = dict(conv=lambda q: mp.mpf(q.numerator) / q.denominator,
              is_zero=lambda v: (v.size() if isinstance(v, C) else abs(v)) < tol, tables=tables)
    for eps, k in (("0.6", "1"), ("0.35", "1.7")):
        chi, r0, b, Tax = helical_chi(eps, k)
        # a unit vector orthogonal to T at p0 = (r0, 0, 0): mix of the radial direction and T x radial
        rad = [mp.mpf(1), mp.mpf(0), mp.mpf(0)]
        oth = [Tax[1] * rad[2] - Tax[2] * rad[1], Tax[2] * rad[0] - Tax[0] * rad[2], Tax[0] * rad[1] - Tax[1] * rad[0]]
        ca, sa = mp.cos(mp.mpf("0.7")), mp.sin(mp.mpf("0.7"))
        e1 = [ca * rad[i] + sa * oth[i] for i in range(3)]
        results.append(analyse(f"B helical, eps={eps}, k={k}: r0 = {mp.nstr(r0, 15)}, b = {mp.nstr(b, 15)}; "
                               f"mpmath {mp.mp.dps} digits, zero means < 1e-30", chi, e1, **nm))
    print("== C symbolic: P' = D(P) in the components t, c, d, a for arbitrary data satisfying (L2)")
    results.append(symbolic_L2_check(tables))
    print()
    print("negative controls (each must FAIL):")
    neg = []
    for control in ("frame orientation", "Q conjugate", "delta sign", "W sign", "G derivatives swapped",
                    "u, v swapped"):
        a = analyse("A2", axisymmetric_chi(*cases[2][1]), cases[2][2], control=control, verbose=False, **ex)
        chi, r0, b, Tax = helical_chi("0.6", "1")
        bneg = analyse("B", chi, [mp.mpf(1), mp.mpf(0), mp.mpf(0)], control=control, verbose=False, **nm)
        print(f"  control '{control}': axisymmetric A2 {'passes (!)' if a else 'fails'}, "
              f"helical B {'passes (!)' if bneg else 'fails'}")
        neg.append(a and bneg)
    print()
    if all(results) and not any(neg):
        print("ALL CHECKS PASS; every negative control fails on at least one field")
        return 0
    print("CHECK FAILED" if not all(results) else "A NEGATIVE CONTROL PASSES ON BOTH FIELDS")
    return 1


if __name__ == "__main__":
    sys.exit(main())
