"""Late X78 referee (5 Dec): own core for the recomputations of verdicts 1 and 4.

Shares only the raw rows with the lane: swarm/X64/lane/polys/C3.txt and swarm/X73/brief/res_L45.json.
No lane code (X73 pole_symbols, X75 alt1_faces, X78 irregular_*/proj6_*) is imported here.

Dictionary, re-derived from swarm/X64/lane/polys/README.md (level 2: K' = g - 2 Kb Q, g' = hF K - 2 gb Q and conjugates):
  a = g/K, b = gb/Kb, c = Q Kb/K, d = Qb K/Kb, k = K Kb = 1/t.
  Dt/t = 2(c+d) - a - b, Da = hF - a^2 - 2c(b-a), Db = hF - b^2 - 2d(a-b), w0 = 2i k (b-a).
  Rows are invariant under K -> lam K, Kb -> Kb/lam, g -> lam g, gb -> gb/lam, Q -> lam^2 Q, Qb -> Qb/lam^2,
  u -> u/lam, ub -> lam ub (constant lam), so they may be evaluated on a gauge section:
  * Bishop section K = 1, Kb = 1/t: Q_j = P_j, P_0 = t c, P_{j+1} = (D + 2(a - 2c)) P_j;
    Qb_j = Pb_j, Pb_0 = d/t, Pb_{j+1} = (D - 2(a - 2c)) Pb_j; g0 = a, gb0 = b/t, u0 = 1, ub0 = t; b = a + delta t.
  * Frenet section K = Kb = 1/T (T^2 = t): Q_j = P_j, P_0 = c, P_{j+1} = (D + 2 sp) P_j; Pb_0 = d,
    Pb_{j+1} = (D - 2 sp) Pb_j, sp = beta t - (c - d); g0 = a/T, gb0 = b/T, u0 = ub0 = T; a = x + beta t,
    b = x - beta t; DT/T = c + d - x, Dx = hF - x^2 + 2 beta t (c-d) - beta^2 t^2.
W rows carry exactly one factor I; it is stripped (W/i).
"""
import json
from fractions import Fraction
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[4]
PARAMS = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()


def raw_rows():
    """name -> list of (Fraction, {var: exp}); W rows divided by i."""
    rows = {}
    poly = sp.Poly(sp.sympify((ROOT / "swarm/X64/lane/polys/C3.txt").read_text().replace("^", "**")))
    gens = [str(g) for g in poly.gens]
    rows["C3"] = [(Fraction(int(sp.Rational(c).p), int(sp.Rational(c).q)), {gens[i]: e for i, e in enumerate(m) if e})
                  for m, c in poly.terms()]
    for name, tl in json.loads((ROOT / "swarm/X73/brief/res_L45.json").read_text()).items():
        out = []
        for n, d, f in tl:
            fac = dict(f)
            if "_W" in name:
                assert fac.pop("I") == 1, name
            else:
                assert "I" not in fac, name
            out.append((Fraction(n, d), fac))
        rows[name] = out
    return rows


class PR:
    """Polynomial ring with formal inverse generators v_i = 1/v (reduced on demand) and a derivation."""

    def __init__(self, names, inverses=()):
        self.names = list(names) + [v + "_i" for v in inverses]
        self.inv = list(inverses)
        self.ctx = fmpq_mpoly_ctx.get(tuple(self.names))
        self.g = dict(zip(self.names, self.ctx.gens()))
        self.zero, self.one = self.ctx.constant(0), self.ctx.constant(1)
        self.pairs = [(self.names.index(v), self.names.index(v + "_i")) for v in inverses]
        self.field = {}

    def __getitem__(self, k):
        return self.g[k]

    def c(self, q):
        q = Fraction(q)
        return self.ctx.constant(fmpq(q.numerator, q.denominator))

    def inv_of(self, v):
        return self.g[v + "_i"]

    def reduce(self, f):
        if f == 0:
            return f
        out = {}
        for e, co in f.to_dict().items():
            e = list(e)
            for i, j in self.pairs:
                k = min(e[i], e[j])
                e[i] -= k
                e[j] -= k
            e = tuple(e)
            out[e] = out.get(e, 0) + co
        return self.ctx.from_dict({e: co for e, co in out.items() if co != 0})

    def set_log(self, v, dlog):
        """D v = v * dlog, D v_i = -v_i * dlog."""
        self.field[v] = self.g[v] * dlog
        if v in self.inv:
            self.field[v + "_i"] = -self.g[v + "_i"] * dlog

    def D(self, f, red=True):
        out = self.zero
        for k, img in self.field.items():
            i = self.names.index(k)
            df = f.derivative(i)
            if df != 0:
                out += df * img
        return self.reduce(out) if red else out


def laurent_terms(R, f):
    """list of (exponents dict over base names, Laurent: v -> e_v - e_{v_i}), coefficient)."""
    nb = len(R.names) - len(R.inv)
    out = {}
    for e, co in R.reduce(f).to_dict().items():
        ee = list(e[:nb])
        for (i, j) in R.pairs:
            ee[i] = e[i] - e[j]
        key = tuple(ee)
        out[key] = out.get(key, 0) + co
    return {k: v for k, v in out.items() if v != 0}


def to_sympy(R, f, base=None):
    nb = len(R.names) - len(R.inv)
    syms = [sp.Symbol(n) for n in R.names[:nb]]
    expr = 0
    for e, co in laurent_terms(R, f).items():
        term = sp.Rational(int(co.p), int(co.q))
        for s_, k in zip(syms, e):
            if k:
                term *= s_**k
        expr += term
    return expr


def evaluate_row(R, terms, env, red_every=50):
    """Sum of coefficient * prod env[var]^exp; env maps raw symbols and profile names to ring elements."""
    out = R.zero
    cache = {}
    n = 0
    for co, fac in terms:
        m = R.c(co)
        for v, e in fac.items():
            key = (v, e)
            if key not in cache:
                cache[key] = R.reduce(env[v] ** e)
            m *= cache[key]
        out += m
        n += 1
        if n % red_every == 0:
            out = R.reduce(out)
    return R.reduce(out)
