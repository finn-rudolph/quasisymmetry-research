"""Referee's independent engine: raw rows on truncated Laurent series in the Bishop gauge.

Written for the X75 review from the conventions of swarm/X64/lane/polys/README.md only (not from the lane's
intrinsic substitutions). Kinematics (level 2): K' = g - 2 Kb Q, g' = hF K - 2 gb Q, and the barred copies.
Rows: C3 (X64 polys/C3.txt), the level-4 and level-5 rows of swarm/X73/brief/res_L45.json. The factor I of the W
rows is stripped (every W term has I^1, checked).

A series is (val, coeffs): sum coeffs[i] sigma^(val+i), known through relative order len(coeffs)-1.
"""
import json
from fractions import Fraction
from pathlib import Path

import sympy as sp
from flint import fmpq

ROOT = Path(__file__).resolve().parents[3]
CONSTS = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()


def load_rows():
    rows = {}
    src = (ROOT / "swarm/X64/lane/polys/C3.txt").read_text().replace("^", "**")
    poly = sp.Poly(sp.sympify(src))
    gens = [str(g) for g in poly.gens]
    terms = []
    for mon, c in poly.terms():
        c = sp.Rational(c)
        terms.append((Fraction(int(c.p), int(c.q)), [(gens[i], e) for i, e in enumerate(mon) if e]))
    rows["C3"] = terms
    raw = json.loads((ROOT / "swarm/X73/brief/res_L45.json").read_text())
    for name, tl in raw.items():
        out = []
        for n, d, f in tl:
            fac = dict((v, e) for v, e in f)
            if name.startswith(("L4_W", "L5_W")):
                assert fac.pop("I") == 1
            else:
                assert "I" not in fac
            out.append((Fraction(n, d), sorted(fac.items())))
        rows[name] = out
    return rows


class Series:
    """Truncated Laurent series with coefficients in a flint mpoly ring (or numbers)."""

    def __init__(self, val, coeffs):
        self.val = val
        self.c = list(coeffs)

    @property
    def prec(self):  # absolute order through which known
        return self.val + len(self.c) - 1

    def trunc_to(self, prec):
        n = prec - self.val + 1
        return Series(self.val, self.c[:max(n, 0)])

    def __add__(self, o):
        val = min(self.val, o.val)
        prec = min(self.prec, o.prec)
        c = []
        for k in range(val, prec + 1):
            a = self.c[k - self.val] if 0 <= k - self.val < len(self.c) else 0
            b = o.c[k - o.val] if 0 <= k - o.val < len(o.c) else 0
            c.append(a + b)
        return Series(val, c)

    def __neg__(self):
        return Series(self.val, [-x for x in self.c])

    def __sub__(self, o):
        return self + (-o)

    def scale(self, s):
        return Series(self.val, [s * x for x in self.c])

    def __mul__(self, o):
        if not isinstance(o, Series):
            return self.scale(o)
        n = min(len(self.c), len(o.c))
        c = []
        for k in range(n):
            acc = 0
            for i in range(k + 1):
                acc = acc + self.c[i] * o.c[k - i]
            c.append(acc)
        return Series(self.val + o.val, c)

    __rmul__ = scale

    def deriv(self):
        return Series(self.val - 1, [(self.val + i) * x for i, x in enumerate(self.c)])

    def inv(self):
        """1/self; the leading coefficient must be a nonzero rational constant of the ring."""
        a0 = self.c[0]
        assert a0 != 0 and a0.is_constant(), "leading coefficient not a nonzero constant"
        il = a0.context().constant(1 / a0.leading_coefficient())
        n = len(self.c)
        out = [il]
        for k in range(1, n):
            acc = 0
            for i in range(1, k + 1):
                acc = acc + self.c[i] * out[k - i]
            out.append(-acc * il)
        return Series(-self.val, out)

    def coeff(self, k):
        if not self.val <= k <= self.prec:
            raise IndexError(f"order {k} outside [{self.val}, {self.prec}]")
        return self.c[k - self.val]


def evaluate(terms, base, cache=None, conv=None):
    """Sum of c * prod base[v]^e over terms; base maps variable name -> Series or scalar (constants)."""
    if cache is None:
        cache = {}

    def power(v, e):
        key = (v, e)
        if key not in cache:
            if e == 1:
                cache[key] = base[v]
            else:
                h = e // 2
                p = power(v, h) * power(v, h)
                if e % 2:
                    p = p * base[v]
                cache[key] = p
        return cache[key]

    total = None
    for c, fac in terms:
        scal = fmpq(c.numerator, c.denominator) if conv is None else conv(c)
        ser = None
        for v, e in fac:
            b = base[v]
            if isinstance(b, Series):
                p = power(v, e)
                ser = p if ser is None else ser * p
            else:
                scal = scal * (b ** e)
        if ser is None:
            raise ValueError("constant term")
        t = ser.scale(scal)
        total = t if total is None else total + t
    return total
