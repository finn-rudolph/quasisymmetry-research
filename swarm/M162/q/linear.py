"""M162: "linear response" test at q.  Fix g, k to rational numbers; keep the other 11 profile constants symbolic.
Claim tested: every coefficient (in z, h) of the intrinsic quantities N_1 and D_1j, through the given weight, lies in
the Q-span of {1} U {h_ab : 1 <= a+b <= 4} U {w_ab/w0 : 1 <= a+b <= 3} (Taylor coefficients of h and w/w0 at (1,0),
as polynomials in the constants via (D)).  Control: the same test with a nonlinear target (hF^2) must fail.
Usage: swarm/sw run M162 swarm/M162/q/linear.py [kzero] [G K]
"""
import os
import sys
import time
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
import indep_face as IF  # noqa: E402
from indep_rows import rows as export  # noqa: E402

args = sys.argv[1:]
kzero = "kzero" in args
nums = [Fraction(a) for a in args if a.replace("/", "").lstrip("-").isdigit()]
gv, kv = (nums + [Fraction(-5, 3), Fraction(-38, 297)])[:2]
if kzero:
    kv = Fraction(0)
wz, wh, fw, dw = (2, 3, 24, 21) if kzero else (4, 5, 40, 35)
EXTRA = int(os.environ.get("EXTRA", 6 if kzero else 4))
TOP = fw + wh + EXTRA
NUIS = ("b", "hF", "hFF", "hFFF", "hFFFF", "omG", "lFF", "lGG", "mFFF", "mFFG", "mGGG")
t0 = time.time()
R = export(None, log=lambda s: None)
# rows with g, k numeric: build symbolic then substitute
rows = IF.line_rows_symbolic(R, 3, 5, kzero)
CT = IF.CTX
names = CT.names()
img = []
for n, x in zip(names, CT.gens()):
    if n == "g":
        img.append(CT.constant(fmpq(gv.numerator, gv.denominator)))
    elif n == "k":
        img.append(CT.constant(fmpq(kv.numerator, kv.denominator)))
    else:
        img.append(x)
rows = [{m: p.compose(*img) for m, p in r.items()} for r in rows]
rows = [{m: p for m, p in r.items() if p != 0} for r in rows]
s = IF.Solver(rows, wz, wh, TOP)
vals, AB = s.solve((0, 3, 6))
(v0, v1), (e0, e1), (s0, s1) = vals
print(f"g = {gv}, k = {kv}; weights ({wz},{wh}); through weight {TOP - wh} [{time.time()-t0:.0f}s]", flush=True)

# Taylor coefficients of h and w/w0 as polynomials in the constants (same ring CT; g, k numeric)
P = dict(zip(names, CT.gens()))
num = lambda q: CT.constant(fmpq(q.numerator, q.denominator))
omF = num(gv + 4)
omG, lFF, lGG, mFFF, mFFG, mGGG = (P[n] for n in ("omG", "lFF", "lGG", "mFFF", "mFFG", "mGGG"))
lFG = (num(kv) - omF * omG) * fmpq(1, 2)
mFGG = P["b"] - omF * lGG
Lc = {(1, 0): omF, (0, 1): omG, (2, 0): lFF, (1, 1): lFG, (0, 2): lGG, (3, 0): mFFF, (2, 1): mFFG, (1, 2): mFGG,
      (0, 3): mGGG}
Hc = {(0, 0): CT.constant(0), (1, 0): P["hF"], (2, 0): P["hFF"], (3, 0): P["hFFF"], (4, 0): P["hFFFF"]}
for d in range(1, 5):
    for bb in range(0, d):
        aa = d - 1 - bb
        val = bb * Lc.get((aa + 1, bb - 1), CT.constant(0)) if bb >= 1 else CT.constant(0)
        for a1 in range(aa + 1):
            for b1 in range(bb + 1):
                if (aa - a1, bb - b1 + 1) in Lc and Hc[(a1, b1)] != 0:
                    val += comb(aa, a1) * comb(bb, b1) * Hc[(a1, b1)] * Lc[(aa - a1, bb - b1 + 1)]
        Hc[(aa, bb + 1)] = val
# w/w0 = exp(L): Taylor coefficients through order 3 by the multivariate Faa di Bruno (series multiplication)
ser = {(0, 0): CT.constant(1)}


def smul(A, B):
    out = {}
    for (a1, b1), x in A.items():
        for (a2, b2), y in B.items():
            if a1 + a2 + b1 + b2 <= 3:
                out[(a1 + a2, b1 + b2)] = out.get((a1 + a2, b1 + b2), CT.constant(0)) + x * y
    return out


Ls = {k: v * fmpq(1, factorial(k[0]) * factorial(k[1])) for k, v in Lc.items()}
term, expL = {(0, 0): CT.constant(1)}, {(0, 0): CT.constant(1)}
for n in range(1, 4):
    term = {k: v * fmpq(1, n) for k, v in smul(term, Ls).items()}
    for k, v in term.items():
        expL[k] = expL.get(k, CT.constant(0)) + v
W = {k: v * (factorial(k[0]) * factorial(k[1])) for k, v in expL.items() if sum(k) >= 1}
H = {k: v for k, v in Hc.items() if sum(k) >= 1}
basis = [("1", CT.constant(1))] + [(f"h{k}", v) for k, v in sorted(H.items())] + \
        [(f"w{k}", v) for k, v in sorted(W.items())]
print("basis:", [n for n, _ in basis], flush=True)
pidx = [names.index(n) for n in NUIS]


def pvec(p, keys):
    d = {}
    for m, c in zip(p.monoms(), p.coeffs()):
        km = tuple(m[j] for j in pidx)
        d[km] = d.get(km, fmpq(0)) + c
    return [d.get(k, fmpq(0)) for k in keys]


def coeff_polys(p):
    """{(i,j): polynomial in the constants} for p in CT"""
    out = {}
    for m, c in zip(p.monoms(), p.coeffs()):
        e = [0] * len(m)
        for j in pidx:
            e[j] = m[j]
        out.setdefault((int(m[0]), int(m[1])), {})
        out[(int(m[0]), int(m[1]))][tuple(e)] = c
    return {k: CT.from_dict(v) for k, v in out.items()}


def in_span(targets, label):
    keys = set()
    for _, v in basis:
        keys |= {tuple(m[j] for j in pidx) for m in v.monoms()}
    for t in targets.values():
        keys |= {tuple(m[j] for j in pidx) for m in t.monoms()}
    keys = sorted(keys)
    Bm = fmpq_mat([pvec(v, keys) for _, v in basis])
    rb = Bm.rank()
    bad = []
    for ij, t in sorted(targets.items()):
        M = fmpq_mat([pvec(v, keys) for _, v in basis] + [pvec(t, keys)])
        if M.rank() != rb:
            bad.append(ij)
    print(f"{label}: {len(targets)} coefficients; outside span(1, h_ab, w_ab/w0): {bad if bad else 'none'}",
          flush=True)
    return not bad


ORDER = ["1", "h(1, 0)", "w(0, 1)", "h(1, 1)", "w(0, 2)", "h(2, 0)", "h(1, 2)", "w(0, 3)", "h(0, 4)", "w(2, 0)",
         "h(2, 1)", "w(1, 2)", "h(3, 0)", "h(1, 3)", "w(2, 1)", "h(2, 2)", "w(3, 0)", "h(3, 1)", "h(4, 0)"]
bd = dict(basis)


def coords(targets, label):
    """express each coefficient in a greedy independent sub-basis (ORDER); report the lowest weight of each element"""
    keys = set()
    for v in bd.values():
        keys |= {tuple(m[j] for j in pidx) for m in v.monoms()}
    for t in targets.values():
        keys |= {tuple(m[j] for j in pidx) for m in t.monoms()}
    keys = sorted(keys)
    chosen = []
    for n in ORDER:
        M = fmpq_mat([pvec(bd[c], keys) for c in chosen + [n]])
        if M.rank() == len(chosen) + 1:
            chosen.append(n)
    Bm = fmpq_mat([pvec(bd[c], keys) for c in chosen])          # rows = basis vectors
    first = {}
    for (i, j), t in targets.items():
        tv = fmpq_mat([pvec(t, keys)])
        # solve x Bm = tv  (least squares not needed: exact membership assumed, checked by rank)
        X = Bm.transpose().solve(tv.transpose()) if Bm.nrows() == Bm.ncols() else None
        if X is None:
            # non-square: use normal equations
            G = Bm * Bm.transpose()
            X = G.solve(Bm * tv.transpose())
        assert all(x == 0 for x in (X.transpose() * Bm - tv).entries()), "not in span"
        w = wz * i + wh * j
        for r, c in enumerate(chosen):
            if X[r, 0] != 0 and (c not in first or w < first[c]):
                first[c] = w
    print(f"{label}: first weight of each Taylor coefficient: " +
          ", ".join(f"{c}:{w}" for c, w in sorted(first.items(), key=lambda kv: kv[1])), flush=True)


A1, B1 = AB[1]
N1 = s.cut(A1 * A1 + s1 * A1 * B1 - s0 * B1 * B1, TOP - wh)
if in_span(coeff_polys(N1), f"N1 through weight {TOP - wh}"):
    coords(coeff_polys(N1), "N1")
for j in (2, 4, 7):
    A, B = AB[j]
    D = s.cut(A1 * B - A * B1, TOP - wh)
    if in_span(coeff_polys(D), f"D1{j} through weight {TOP - wh}"):
        coords(coeff_polys(D), f"D1{j}")
disc = s.cut(s1 * s1 + 4 * s0, TOP - wh)
in_span(coeff_polys(disc), f"disc through weight {TOP - wh}")
in_span(coeff_polys(B1), f"B1 (not intrinsic) through weight {TOP - wh}")
# negative control: a target with hF^2 must be outside
ctl = {(0, 0): P["hF"] ** 2}
ok = not in_span(ctl, "control hF^2 (must be outside)")
print("control OK" if ok else "CONTROL FAILED", f"[{time.time()-t0:.0f}s]")
