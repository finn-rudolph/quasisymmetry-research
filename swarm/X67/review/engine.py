"""Referee's own level-<=4 engine for X67 (independent of r4_exact.json and of the lane's code).

Input: only the unreduced Bishop polynomials C3, w11, e03, e12 of swarm/X64/lane/polys (confirmed term by term by
the M126 referee's independent hierarchy, swarm/M126/review/A_hierarchy) and (L2) of M126 Thm 3(a):
    K' = g - 2 conj(K) Q,   g' = hF K - 2 conj(g) Q,   Q_j' = Q_{j+1}.
Own steps: the derivation D, the elimination of Q2 (from C3 = 0 and J = Im(conj(Q) Q2)), Q3 (from D C3 = 0 and
w11 = 0), Q4 (from D^2 C3 = 0 and D w11 = 0), Xi4 = 6 e03|_{hFFF=0}/K^3, and the reduced field in the coordinates
(k, p, c, d, m, n, J): K = k e^{i Theta}, g/K = p + i w/k^2, Q e^{-2i Theta} = c + i d, Q' e^{-2i Theta} = m + i n.
All conjugates are formal (independent variables), so the field is evaluated on complexified states too.

Scalars: anything with + - * / (exact complex rationals CQ below, or flint.acb balls). Jets: truncated Taylor
series in one variable (for first and second directional derivatives).
"""
import re
from fractions import Fraction
from pathlib import Path

import sympy as sp

POLYS = Path(__file__).resolve().parents[2] / "X64/lane/polys"
CONSTS = ["hF", "hFF", "hFFF", "omF", "omG", "lFF", "lFG", "lGG"]


# ---------------------------------------------------------------- exact complex rationals
class CQ:
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = Fraction(re)
        self.im = Fraction(im)

    def __add__(self, o):
        o = cq(o)
        return CQ(self.re + o.re, self.im + o.im)

    __radd__ = __add__

    def __sub__(self, o):
        o = cq(o)
        return CQ(self.re - o.re, self.im - o.im)

    def __rsub__(self, o):
        return cq(o) - self

    def __neg__(self):
        return CQ(-self.re, -self.im)

    def __mul__(self, o):
        o = cq(o)
        return CQ(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = cq(o)
        n = o.re * o.re + o.im * o.im
        if n == 0:
            raise ZeroDivisionError("CQ division by zero")
        return CQ((self.re * o.re + self.im * o.im) / n, (self.im * o.re - self.re * o.im) / n)

    def __rtruediv__(self, o):
        return cq(o) / self

    def __pow__(self, e):
        r = CQ(1)
        for _ in range(e):
            r = r * self
        return r

    def __eq__(self, o):
        o = cq(o)
        return self.re == o.re and self.im == o.im

    def __repr__(self):
        return f"({self.re}{'+' if self.im >= 0 else '-'}{abs(self.im)}i)"

    def is_zero(self):
        return self.re == 0 and self.im == 0


def cq(x):
    if isinstance(x, CQ):
        return x
    if isinstance(x, complex):
        raise TypeError
    return CQ(x, 0)


# ---------------------------------------------------------------- truncated Taylor jets in one variable
class Jet:
    """a_0 + a_1 e + ... + a_n e^n, truncated at order n."""
    __slots__ = ("c",)

    def __init__(self, c):
        self.c = list(c)

    @property
    def n(self):
        return len(self.c) - 1

    def _lift(self, o):
        if isinstance(o, Jet):
            return o
        return Jet([o] + [self.c[0] * 0 for _ in range(self.n)])

    def __add__(self, o):
        o = self._lift(o)
        return Jet([a + b for a, b in zip(self.c, o.c)])

    __radd__ = __add__

    def __sub__(self, o):
        o = self._lift(o)
        return Jet([a - b for a, b in zip(self.c, o.c)])

    def __rsub__(self, o):
        return self._lift(o) - self

    def __neg__(self):
        return Jet([-a for a in self.c])

    def __mul__(self, o):
        if not isinstance(o, Jet):
            return Jet([a * o for a in self.c])
        n = self.n
        out = []
        for k in range(n + 1):
            s = self.c[0] * o.c[k]
            for j in range(1, k + 1):
                s = s + self.c[j] * o.c[k - j]
            out.append(s)
        return Jet(out)

    __rmul__ = __mul__

    def inv(self):
        a0 = self.c[0]
        b = [1 / a0]
        for k in range(1, self.n + 1):
            s = self.c[1] * b[k - 1]
            for j in range(2, k + 1):
                s = s + self.c[j] * b[k - j]
            b.append(-s / a0)
        return Jet(b)

    def __truediv__(self, o):
        if not isinstance(o, Jet):
            return Jet([a / o for a in self.c])
        return self * o.inv()

    def __rtruediv__(self, o):
        return self._lift(o) * self.inv()

    def __pow__(self, e):
        r = self._lift(self.c[0] * 0 + 1)
        for _ in range(e):
            r = r * self
        return r


# ---------------------------------------------------------------- the polynomials and the derivation
_VARS = ["K0", "Kb0", "g0", "gb0", "u0", "ub0"] + CONSTS
_VARS += [f"Q{j}" for j in range(7)] + [f"Qb{j}" for j in range(7)]
S = {n: sp.Symbol(n) for n in _VARS}


def load(name):
    loc = dict(S)
    loc["I"] = sp.I
    return sp.expand(sp.sympify((POLYS / f"{name}.txt").read_text().strip(), locals=loc))


def D(e):
    """Derivation along the axis: (L2) and Q_j' = Q_{j+1}; u = 1/K."""
    K, Kb, g, gb, u, ub = (S[n] for n in ("K0", "Kb0", "g0", "gb0", "u0", "ub0"))
    hF = S["hF"]
    rule = {K: g - 2 * Kb * S["Q0"], Kb: gb - 2 * K * S["Qb0"],
            g: hF * K - 2 * gb * S["Q0"], gb: hF * Kb - 2 * g * S["Qb0"]}
    rule[u] = -u ** 2 * rule[K]
    rule[ub] = -ub ** 2 * rule[Kb]
    for j in range(6):
        rule[S[f"Q{j}"]] = S[f"Q{j + 1}"]
        rule[S[f"Qb{j}"]] = S[f"Qb{j + 1}"]
    return sp.expand(sum(sp.diff(e, v) * r for v, r in rule.items()))


def linear_split(e, x, xb):
    """e = a x + b xb + c with a, b, c free of x, xb (asserted)."""
    a, b = sp.diff(e, x), sp.diff(e, xb)
    assert sp.diff(a, x) == 0 and sp.diff(a, xb) == 0 and sp.diff(b, x) == 0 and sp.diff(b, xb) == 0
    c = sp.expand(e - a * x - b * xb)
    assert not c.has(x) and not c.has(xb)
    return sp.expand(a), sp.expand(b), c


def terms(e):
    """[(coef CQ, [(var, exp)])] with exact complex rational coefficients."""
    out = []
    for mon in sp.Add.make_args(sp.expand(e)):
        coef, rest = mon.as_coeff_Mul()
        fac = []
        im = 0
        for f in sp.Mul.make_args(rest):
            if f == sp.I:
                im += 1
                continue
            base, ex = f.as_base_exp()
            assert base.is_Symbol, f
            fac.append((base.name, int(ex)))
        c = sp.nsimplify(coef) * sp.I ** im
        re_, im_ = sp.Rational(sp.re(c)), sp.Rational(sp.im(c))
        out.append((CQ(Fraction(re_.p, re_.q), Fraction(im_.p, im_.q)), fac))
    return out


class Hierarchy:
    def __init__(self):
        C3, w11, e03, e12 = (load(n) for n in ("C3", "w11", "e03", "e12"))
        self.raw = dict(C3=C3, w11=w11, e03=e03, e12=e12)
        DC3 = D(C3)
        D2C3 = D(DC3)
        Dw11 = D(w11)
        assert not C3.has(S["Q3"]) and not w11.has(S["Q4"])
        lin = {}
        lin["C3"] = linear_split(C3, S["Q2"], S["Qb2"])
        lin["DC3"] = linear_split(DC3, S["Q3"], S["Qb3"])
        lin["w11"] = linear_split(w11, S["Q3"], S["Qb3"])
        lin["D2C3"] = linear_split(D2C3, S["Q4"], S["Qb4"])
        lin["Dw11"] = linear_split(Dw11, S["Q4"], S["Qb4"])
        self.lin = {k: tuple(terms(x) for x in v) for k, v in lin.items()}
        self.e03 = terms(e03)
        self.e12 = terms(e12)
        self.sizes = {k: [len(t) for t in v] for k, v in self.lin.items()}
        self.sizes.update(e03=len(self.e03), e12=len(self.e12))

    @staticmethod
    def ev(tl, vals, one):
        tot = one * 0
        cache = {}
        for c, fac in tl:
            t = one * c if not isinstance(one, Jet) else one * c
            for v, e in fac:
                key = (v, e)
                if key not in cache:
                    cache[key] = vals[v] ** e
                t = t * cache[key]
            tot = tot + t
        return tot

    def solve2(self, name1, name2, vals, one):
        a1, b1, c1 = (self.ev(t, vals, one) for t in self.lin[name1])
        a2, b2, c2 = (self.ev(t, vals, one) for t in self.lin[name2])
        det = a1 * b2 - a2 * b1
        x = (b1 * c2 - b2 * c1) / det
        xb = (a2 * c1 - a1 * c2) / det
        return x, xb

    def full(self, K, Kb, g, gb, Q0, Qb0, Q1, Qb1, J, consts, one, I):
        """All derived quantities at a (complexified) Bishop state."""
        vals = dict(K0=K, Kb0=Kb, g0=g, gb0=gb, u0=one / K, ub0=one / Kb,
                    Q0=Q0, Qb0=Qb0, Q1=Q1, Qb1=Qb1)
        for n in CONSTS:
            vals[n] = one * consts[n]
        # Q2 from C3 = 0 and J = Im(Qb0 Q2) = (Qb0 Q2 - Q0 Qb2)/(2i)
        a, b, c = (self.ev(t, vals, one) for t in self.lin["C3"])
        # a Q2 + b Qb2 = -c ;  Qb0 Q2 - Q0 Qb2 = 2 i J
        det = a * (-Q0) - b * Qb0
        rhs2 = J * 2 * I
        Q2 = ((-c) * (-Q0) - b * rhs2) / det
        Qb2 = (a * rhs2 - Qb0 * (-c)) / det
        vals.update(Q2=Q2, Qb2=Qb2)
        Q3, Qb3 = self.solve2("DC3", "w11", vals, one)
        vals.update(Q3=Q3, Qb3=Qb3)
        Q4, Qb4 = self.solve2("D2C3", "Dw11", vals, one)
        vals.update(Q4=Q4, Qb4=Qb4)
        e03 = self.ev(self.e03, vals, one)
        e12 = self.ev(self.e12, vals, one)
        vals0 = dict(vals)
        vals0["hFFF"] = one * 0
        e03_0 = self.ev(self.e03, vals0, one)
        return vals, e03, e12, e03_0


def reduced_field(H, x, w, consts, one, I):
    """Reduced field on (k,p,c,d,m,n,J) at fixed w = W0/4, lifted with Theta = 0 (K real).

    Returns (field list of 7, Xi4, extra dict)."""
    k, p, c, d, m, n, J = x
    a = p + I * w / (k * k)
    ab = p - I * w / (k * k)
    K = Kb = k
    g, gb = k * a, k * ab
    Q0, Qb0 = c + I * d, c - I * d
    Q1, Qb1 = m + I * n, m - I * n
    vals, e03, e12, e03_0 = H.full(K, Kb, g, gb, Q0, Qb0, Q1, Qb1, J, consts, one, I)
    hF = consts["hF"]
    Kp = g - 2 * Kb * Q0
    Kbp = gb - 2 * K * Qb0
    gp = K * hF - 2 * gb * Q0
    gbp = Kb * hF - 2 * g * Qb0
    kp = (Kp + Kbp) / 2
    tau = (Kp - Kbp) / (2 * I * k)
    ap = (gp - a * Kp) / k
    abp = (gbp - ab * Kbp) / k
    pp = (ap + abp) / 2
    qp = Q1 - 2 * I * tau * Q0
    qbp = Qb1 + 2 * I * tau * Qb0
    q1p = vals["Q2"] - 2 * I * tau * Q1
    qb1p = vals["Qb2"] + 2 * I * tau * Qb1
    Jp = (Qb1 * vals["Q2"] - Q1 * vals["Qb2"]) / (2 * I) + (Qb0 * vals["Q3"] - Q0 * vals["Qb3"]) / (2 * I)
    field = [kp, pp, (qp + qbp) / 2, (qp - qbp) / (2 * I), (q1p + qb1p) / 2, (q1p - qb1p) / (2 * I), Jp]
    Xi = 6 * e03_0 / (k * k * k)
    extra = dict(tau=tau, e03=e03, e12=e12, rel=e12 - 3 * e03, Q2=vals["Q2"], Q3=vals["Q3"],
                 imagW=(ap - abp) / (2 * I) + 2 * w * kp / (k * k * k))
    return field, Xi, extra


def directional(H, x0, v, w, consts, zero_scalar, one_scalar, I, order=1):
    """Taylor coefficients of field and Xi along x0 + e v (order 1 or 2)."""
    def jet(a, b):
        return Jet([a, b] + [zero_scalar] * (order - 1))
    one = Jet([one_scalar] + [zero_scalar] * order)
    xs = [jet(a, b) for a, b in zip(x0, v)]
    Ij = one * I
    f, Xi, extra = reduced_field(H, xs, one * w, consts, one, Ij)
    return f, Xi, extra


def numeric_hierarchy(H, conv):
    """A copy of H whose term coefficients are converted by conv (CQ -> scalar)."""
    import copy
    N = copy.copy(H)
    N.lin = {k: tuple([(conv(c), f) for c, f in t] for t in v) for k, v in H.lin.items()}
    N.e03 = [(conv(c), f) for c, f in H.e03]
    N.e12 = [(conv(c), f) for c, f in H.e12]
    return N
