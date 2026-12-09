"""M176: second engine for Lemma I (the first coefficients at a type-(ii) germ), in JET form with TRUE jets.

Independent of the brief's check (which uses M152's series engine on the chart-form rows with s_2 = A - eta): here
the rows are the jet-form polynomials of `rows_jet.txt`, evaluated at the true jets r_1 = u, r_{j+1} = D r_j + u r_j,
s_1 = v, s_{j+1} = D s_j + v s_j, with my own truncated-Laurent class (relative precision N for every series;
python-flint coefficients).  Canonical chart (M152 REVIEW verdict 1): t = -p^2/4, D = V d/dp, V = 1 + v1 p + ...,
x = x0 + x1 p + ..., w = c - d = w0 + w1 p + ..., c + d = V/p + x, a = x - dl t/2, sigma = dl t + 2 w,
u = Dc/c - sigma, v = Dd/d + sigma.  Residuals: Da = D(a) - (hF - a^2 - 2 dl t c) and the level-3 residual
C = r_2 + s_2 - 2A (= M152's D(v) - D_v when eta := Du + u^2 - A).  Output: [p^-5..-3] R1_W12, [p^-2..0] C, [p^-1..0] Da,
and the linear combination of C[0], R1[-3], Da[0] (at v1 = 0) equal to 2 x0^2 - hF, solved for, not assumed.
Run: swarm/sw run M176 swarm/M176/scripts/type_ii_jetform.py [N]
"""
import sys
import time
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
ROWS = ROOT / "swarm" / "M146" / "attach" / "rows"
sys.path.insert(0, str(ROWS))
import laurent  # noqa: E402  (parser only)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4
unk = [f"v{i}" for i in range(1, N + 1)] + [f"x{i}" for i in range(N + 1)] + [f"w{i}" for i in range(N + 1)]
names = unk + list(laurent.CONST)
ctx = fmpq_mpoly_ctx.get(tuple(names), "lex")
G = dict(zip(names, ctx.gens()))
ZERO = ctx.constant(fmpq(0))


def K(q):
    return ctx.constant(fmpq(q.numerator, q.denominator) if hasattr(q, "numerator") else fmpq(q))


class Ser:
    """p^val * (co[0] + co[1] p + ... + co[N] p^N); coefficients beyond N unknown."""
    def __init__(self, val, co):
        self.val = val
        self.co = (list(co) + [ZERO] * (N + 1))[: N + 1]

    def __add__(self, o):
        if not isinstance(o, Ser):
            o = Ser(0, [o if not isinstance(o, int) else K(o)])
        m = min(self.val, o.val)
        top = min(self.val, o.val) + N          # absolute precision: min of both
        top = min(self.val + N, o.val + N)
        co = [ZERO] * (top - m + 1)
        for s in (self, o):
            for j, c in enumerate(s.co):
                k = s.val + j - m
                if k < len(co):
                    co[k] += c
        # renormalize to relative precision N from m (pad: unknown beyond top is an error, so check)
        assert top - m >= N, "precision loss in addition"
        return Ser(m, co)

    __radd__ = __add__

    def __neg__(self):
        return Ser(self.val, [-c for c in self.co])

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        if not isinstance(o, Ser):
            o = o if not isinstance(o, int) else K(o)
            return Ser(self.val, [c * o for c in self.co])
        co = [ZERO] * (N + 1)
        for i, a in enumerate(self.co):
            if a == 0:
                continue
            for j in range(N + 1 - i):
                if o.co[j] != 0:
                    co[i + j] += a * o.co[j]
        return Ser(self.val + o.val, co)

    __rmul__ = __mul__

    def inv(self):
        a0 = self.co[0]
        assert a0.is_constant() and a0 != 0, "inverse needs a nonzero numerical leading coefficient"
        a0i = fmpq(1) / a0.leading_coefficient()
        out = [K(1) * a0i]
        for k in range(1, N + 1):
            s = ZERO
            for j in range(1, k + 1):
                s += self.co[j] * out[k - j]
            out.append(-s * a0i)
        return Ser(-self.val, out)

    def dp(self):
        return Ser(self.val - 1, [c * (self.val + j) for j, c in enumerate(self.co)])


t0 = time.time()
V = Ser(0, [K(1)] + [G[f"v{i}"] for i in range(1, N + 1)])
x = Ser(0, [G[f"x{i}"] for i in range(N + 1)])
w = Ser(0, [G[f"w{i}"] for i in range(N + 1)])
dl = G["dl"]


def D(f):
    return V * f.dp()


t = Ser(2, [K(fmpq(-1, 4))])
ti = Ser(-2, [K(-4)])
cpd = V * Ser(-1, [K(1)]) + x
c = (cpd + w) * K(fmpq(1, 2))
d = (cpd - w) * K(fmpq(1, 2))
ci, di = c.inv(), d.inv()
a = x - t * (dl * K(fmpq(1, 2)))
sig = t * dl + w * K(2)
u = D(c) * ci - sig
vv = D(d) * di + sig
r = {1: u}
s = {1: vv}
for j in range(1, 6):
    r[j + 1] = D(r[j]) + u * r[j]
    s[j + 1] = D(s[j]) + vv * s[j]
VAL = {"t": t, "c": c, "d": d, "a": a, "u": u, "v": vv}
for j in range(2, 7):
    VAL[f"r{j}"] = r[j]
    VAL[f"s{j}"] = s[j]
INV = {"t": ti, "c": ci, "d": di}
ALLJ = laurent.ALL + laurent.JETS
cache = {}


def power(n, e):
    key = (n, e)
    if key not in cache:
        if e == 0:
            cache[key] = Ser(0, [K(1)])
        elif e > 0:
            cache[key] = power(n, e - 1) * VAL[n]
        else:
            cache[key] = power(n, e + 1) * INV[n]
    return cache[key]


def evaluate(poly, varnames):
    tot = None
    for ex, co in poly.items():
        cst = K(fmpq(co.numerator, co.denominator))
        term = None
        for n, e in zip(varnames, ex):
            if not e:
                continue
            if n in G:
                cst = cst * G[n] ** e
            else:
                term = power(n, e) if term is None else term * power(n, e)
        term = Ser(0, [cst]) if term is None else term * cst
        tot = term if tot is None else tot + term
    return tot


field = laurent._read(ROWS / "field.txt", laurent.ALL)
A = evaluate(field["A"], laurent.ALL)            # A is free of eta (checked in chart_kovalevskaya.py)
rows = laurent._read(ROWS / "rows_jet.txt", ALLJ)
R1 = evaluate(rows["R1_W12"], ALLJ)
Cres = r[2] + s[2] - A * K(2)
Da = D(a) - (Ser(0, [G["hF"]]) - a * a - t * c * (dl * K(2)))
eta = r[2] - A                                   # eta := Du + u^2 - A (true jet r_2 = Du + u^2)
VAL["e"] = eta
Eres = D(eta) - evaluate(field["D_e"], laurent.ALL)   # the W11 residual D(eta) - D_e
print(f"series done in {time.time() - t0:.1f} s; nominal valuations R1 {R1.val}, C {Cres.val}, Da {Da.val}, "
      f"E {Eres.val}")

S = {n: sp.Symbol(n) for n in names}


def tosp(f):
    out = 0
    for ex, cf in f.to_dict().items():
        term = sp.Rational(int(cf.p), int(cf.q))
        for n, e in zip(names, ex):
            if e:
                term *= S[n] ** e
        out += term
    return sp.expand(out)


def coef(ser, e):
    return tosp(ser.co[e - ser.val])


for nm, ser, rng in (("R1_W12", R1, range(-5, -2)), ("C", Cres, range(-2, 1)), ("Da", Da, range(-1, 1)),
                     ("E", Eres, range(Eres.val, Eres.val + 4))):
    for e in rng:
        print(f"[p^{e}] {nm} = {sp.factor(coef(ser, e))}")
r1m4 = coef(R1, -4)
v1 = S["v1"]
assert sp.expand(r1m4 - r1m4.subs(v1, 0)) == r1m4 and r1m4.subs(v1, 0) == 0, "R1[-4] not a multiple of v1"
print("R1[-4] / v1 =", sp.factor(r1m4 / v1))
cands = {"C[0]": coef(Cres, 0), "R1[-3]": coef(R1, -3), "Da[0]": coef(Da, 0)}
for e in range(Eres.val, Eres.val + 4):
    cands[f"E[{e}]"] = coef(Eres, e)
lam = {k: sp.Symbol("lam_" + k.replace("[", "_").replace("]", "").replace("-", "m")) for k in cands}
comb = sp.expand(sum(lam[k] * cands[k].subs(v1, 0) for k in cands))
target = 2 * S["x0"] ** 2 - S["hF"]
eqs = sp.Poly(sp.expand(comb - target), *[S[n] for n in names]).coeffs()
sol = sp.solve(eqs, list(lam.values()), dict=True)
print("linear combinations (at v1 = 0) of", list(cands), "equal to 2 x0^2 - hF:", sol)
ok = len(sol) >= 1
if ok:
    # verify one particular solution exactly, free parameters set to 0
    part = {k: sp.nsimplify(sol[0].get(lam[k], 0)).subs({l: 0 for l in lam.values()}) for k in cands}
    chk = sp.expand(sum(part[k] * cands[k].subs(v1, 0) for k in cands) - target)
    print("particular combination:", {k: v for k, v in part.items() if v != 0}, " residue:", chk)
    ok = chk == 0
print("identity 2 x0^2 = h_F from the jet-form rows at true jets:", "HOLDS" if ok else "FAILS")
sys.exit(0 if ok else 1)
