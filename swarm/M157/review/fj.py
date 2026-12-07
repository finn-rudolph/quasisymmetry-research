#!/usr/bin/env python3
"""M157 referee: own formal-jet engine at a type-(iii) pole, directly from the frame rows.

Independent of swarm/M155/review/engine.py and of X88's raw.py (own parser, own section, own series).
Chart (M155's type (iii), in other coordinates): t = p^2, x = X/p, c = G/p, d = H/p, where X, G, H are FORMAL
functions of p (Puiseux series with finite limits): their Euler derivatives theta^j X = X_j (theta = p d/dp) are
independent symbols which tend to 0 for j >= 1.  Then l = 2(X - G - H)/p (from c + d = x - l/2), w = (G - H)/p,
a = x - dl*t/2, and D(p) = -l p/2 (from D t = -l t).  So D(p^-s F) = p^-(s+1) * (-(X-G-H)) * (theta F - s F):
every quantity is EXACTLY p^-s * (polynomial in p, jets, constants); no truncation.
Section K = 1 of X73's frame rows (derived by hand from export_L5.py's rule; see REVIEW.md):
  K0 = u0 = 1, Kb0 = 1/t, ub0 = t, g0 = a, gb0 = (a + dl t)/t, Q_j = t c_[j], Qb_j = d_[j]/t, I = 1,
  c_[j+1] = D c_[j] - sigma c_[j], d_[j+1] = D d_[j] + sigma d_[j], sigma = dl t + 2(c - d).
Inverses 1/G, 1/H (only for M146's cleared residuals) are symbols iG, iH with theta(iG) = -iG^2 G_1; G0 iG = 1 is
normalised at the end.
"""
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
NJ = 9
CONSTS = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
NAMES = ["p"] + [f"{k}{j}" for k in "XGH" for j in range(NJ + 1)] + ["iG", "iH"] + CONSTS
ctx = fmpq_mpoly_ctx.get(tuple(NAMES), "lex")
g = dict(zip(NAMES, ctx.gens()))
IDX = {n: i for i, n in enumerate(NAMES)}
ZERO, ONE = ctx.constant(0), ctx.constant(1)


def theta(F):
    out = g["p"] * F.derivative("p")
    for k in "XGH":
        for j in range(NJ + 1):
            v = f"{k}{j}"
            if F.degrees()[IDX[v]] > 0:
                assert j < NJ, "jet order exceeded"
                out += F.derivative(v) * g[f"{k}{j+1}"]
    if F.degrees()[IDX["iG"]] > 0:
        out += F.derivative("iG") * (-g["iG"] ** 2 * g["G1"])
    if F.degrees()[IDX["iH"]] > 0:
        out += F.derivative("iH") * (-g["iH"] ** 2 * g["H1"])
    return out


class S:
    """p^-s * F"""
    __slots__ = ("F", "s")

    def __init__(self, F, s=0):
        self.F, self.s = F, s

    def _al(self, o):
        if not isinstance(o, S):
            o = S(ctx.constant(fmpq(o)) if isinstance(o, (int, Fraction)) else o, 0)
        s = max(self.s, o.s)
        return self.F * g["p"] ** (s - self.s), o.F * g["p"] ** (s - o.s), s

    def __add__(self, o):
        a, b, s = self._al(o)
        return S(a + b, s)

    def __sub__(self, o):
        a, b, s = self._al(o)
        return S(a - b, s)

    def __mul__(self, o):
        if not isinstance(o, S):
            if isinstance(o, Fraction):
                o = fmpq(o.numerator, o.denominator)
            return S(self.F * o, self.s)
        return S(self.F * o.F, self.s + o.s)

    def __neg__(self):
        return S(-self.F, self.s)


def D(q):
    return S(-(g["X0"] - g["G0"] - g["H0"]) * (theta(q.F) - q.s * q.F), q.s + 1)


dl = g["dl"]
t = S(g["p"] ** 2)
x = S(g["X0"], 1)
c = S(g["G0"], 1)
d = S(g["H0"], 1)
a = x - S(dl * g["p"] ** 3, 1) * Fraction(1, 2)
ell = S(2 * (g["X0"] - g["G0"] - g["H0"]), 1)
sigma = S(dl * g["p"] ** 2) + (c - d) * 2
tinv = S(ONE, 2)
ci = S(g["p"] * g["iG"], 0)          # 1/c = p/G
di = S(g["p"] * g["iH"], 0)

# twisted jets
CJ, EJ = [c], [d]
for j in range(1, 7):
    CJ.append(D(CJ[-1]) - sigma * CJ[-1])
    EJ.append(D(EJ[-1]) + sigma * EJ[-1])

# check D t = -l t, and D c = c (u + sigma) holds by definition of u = c_[1]/c
assert ((D(t) + ell * t).F) == 0

FRAME = {"K0": S(ONE), "u0": S(ONE), "Kb0": tinv, "ub0": t, "g0": a, "gb0": (a + t * dl) * tinv, "I": S(ONE)}
for j in range(7):
    FRAME[f"Q{j}"] = t * CJ[j]
    FRAME[f"Qb{j}"] = EJ[j] * tinv


def power(base, e, cache={}):
    key = (id(base), e)
    if key not in cache:
        r = S(ONE)
        for _ in range(e):
            r = r * base
        cache[key] = (base, r)
    return cache[key][1]


def eval_frame(terms, env):
    """terms: [(Fraction, {var: exp})] in frame or chart variables -> S"""
    tot = S(ZERO)
    for co, mono in terms:
        part = S(ctx.constant(fmpq(co.numerator, co.denominator)))
        cst = ONE
        for v, e in mono.items():
            if v in CONSTS:
                cst = cst * g[v] ** e
            else:
                part = part * power(env[v], e)
        tot = tot + part * cst
    return tot


def res_row(name):
    rows = json.loads((ROOT / "swarm/X73/brief/res_L45.json").read_text())
    out = []
    for n, den, fac in rows[name]:
        out.append((Fraction(n, den), {k: e for k, e in fac}))
    return out


_TERM = re.compile(r"([+-]?)([^+-]+)")


def parse_sing(s):
    s = s.replace(" ", "").replace("\n", "")
    out = []
    for sign, body in _TERM.findall(s):
        co = Fraction(-1 if sign == "-" else 1)
        mono = {}
        for f in body.split("*"):
            if re.fullmatch(r"\d+(/\d+)?", f):
                co *= Fraction(f)
            else:
                m = re.fullmatch(r"([A-Za-z][A-Za-z0-9_]*)(\^(\d+))?", f)
                assert m, f
                mono[m.group(1)] = mono.get(m.group(1), 0) + int(m.group(3) or 1)
        out.append((co, mono))
    return out


def c3_row():
    return parse_sing((ROOT / "swarm/X64/lane/polys/C3.txt").read_text().strip().rstrip(";"))


def normal_inv(F):
    """G0^a iG^b -> G0^(a-b) or iG^(b-a); same for H"""
    out = {}
    iG0, iGi, iH0, iHi = IDX["G0"], IDX["iG"], IDX["H0"], IDX["iH"]
    for exps, co in zip(F.monoms(), F.coeffs()):
        e = list(exps)
        for i, j in ((iG0, iGi), (iH0, iHi)):
            n = min(e[i], e[j])
            e[i] -= n
            e[j] -= n
        out[tuple(e)] = out.get(tuple(e), fmpq(0)) + co
    return ctx.from_dict({k: v for k, v in out.items() if v != 0})


def by_p(q):
    """{order: coefficient polynomial (p-free)}"""
    out = {}
    ip = IDX["p"]
    for exps, co in zip(q.F.monoms(), q.F.coeffs()):
        k = exps[ip] - q.s
        e = list(exps)
        e[ip] = 0
        out.setdefault(k, {})[tuple(e)] = co
    return {k: ctx.from_dict(v) for k, v in sorted(out.items())}


def jets_free(f):
    deg = f.degrees()
    return all(deg[IDX[f"{k}{j}"]] == 0 for k in "XGH" for j in range(1, NJ + 1))


def at_leading(f):
    """jets -> 0 (limits of Euler derivatives)"""
    sub = [ZERO if (n[0] in "XGH" and n[1:].isdigit() and int(n[1:]) >= 1) else g[n] for n in NAMES]
    return f.compose(*sub)
