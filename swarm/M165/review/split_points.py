"""M165 referee: an independent check of the boundary factorization at q (n0.tex Lemma 12, claim box, V).

Method (mine, not X89's quadratic algebra or Newton series): on the radial line (C0,D0), chart a = 1, at each of the
two isolated boundary points P_0 = (u,v,eta) = (0,U,-U/2) and P_U = (U,0,U/2), U = g z^3/(12 C0 D0), compute the
first-order h-deformation of the solution of rows 0, 3, 6 by one 3x3 linear solve, and the derivative of row 1 along
it:  r_P = d/dh row1(branch_P(h))|_{h=0} = d_h f1 - grad f1 . J^{-1} d_h (f0,f3,f6), all at P, h = 0.
This is the value of row 1's first layer A_1 + B_1 x at the point (no series in h, no weights). Exact over
Q(g,k)((z)); all profiles except g, k are random rationals (two seeds), omF = 4 + g, lFG = (k - omF omG)/2.
Also checks that rows 0-8 vanish at both points (h = 0) on the line.
Rows: X89's generators.py export (gz files; pass the directory). Normalization: X89's (rows times C0 D0).
Usage: swarm/sw run M165 swarm/M165/review/split_points.py <rows_dir> C0 D0 seed
"""
import gzip
import random
import sys
import time
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

PROF = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
DEG = (4, 5, 6, 5, 6, 7, 5, 6, 7)           # nominal velocity degree d_i, rows 0-8
STATE = (8, 9, 10, 8, 9, 10, 7, 8, 9)       # state degree sigma_i = d_i + nu_i + 2

rows_dir = Path(sys.argv[1])
C0, D0 = int(sys.argv[2]), int(sys.argv[3])
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
rng = random.Random(seed)
T0 = time.time()

R = fmpq_mpoly_ctx.get(("z", "g", "k", "u", "v", "e", "h"))
z, g, k, u, v, e, h = R.gens()
vals = {p: R.constant(fmpq(rng.randint(-40, 40), rng.randint(1, 13))) for p in PROF}
vals["omF"] = 4 + g
vals["lFG"] = (k - vals["omF"] * vals["omG"]) / 2
print(f"line ({C0},{D0}), seed {seed}; random profiles:",
      {p: str(vals[p]) for p in PROF if p not in ("omF", "lFG")}, flush=True)


def load(i):
    """Radial row i in the chart a = 1: its h^0 part and its h^1 coefficient (X89 normalization)."""
    out = [R.constant(0), R.constant(0)]
    cache = {}
    with gzip.open(rows_dir / f"{i:02d}.gz", "rt") as f:
        for line in f:
            ex, co = line.split()
            n, d = co.split("/")
            ex = tuple(map(int, ex.split(",")))
            T, C, D, a, uu, vv, ee = ex[:7]
            prof = ex[7:]
            vd = a + uu + vv + 2 * ee
            hz = DEG[i] - vd
            if hz > 1:
                continue
            zz = STATE[i] - (T + C + D) - vd
            assert zz >= 0
            if prof not in cache:
                pv = R.constant(1)
                for p, x in zip(PROF, prof):
                    if x:
                        pv *= vals[p] ** x
                cache[prof] = pv
            coeff = fmpq(int(n), int(d)) * fmpq(C0) ** C * fmpq(D0) ** D
            out[hz] += coeff * cache[prof] * z ** zz * u ** uu * v ** vv * e ** ee
    return out


F = {i: load(i) for i in range(9)}
print(f"rows loaded [{time.time() - T0:.0f}s]", flush=True)
U = g * z ** 3 / (12 * C0 * D0)
zs, gs, ks = sp.symbols("z g k")


def tosym(p):
    if p == 0:
        return sp.Integer(0)
    assert all(m[3:] == (0, 0, 0, 0) for m, c in p.terms())
    return sp.Add(*[sp.Rational(int(c.p), int(c.q)) * zs ** m[0] * gs ** m[1] * ks ** m[2] for m, c in p.terms()])


def at(p, point):
    pu, pv, pe = point
    return p.compose(z, g, k, pu, pv, pe, R.constant(0), ctx=R)


def series_coeffs(num, den, upto):
    """num/den as a Laurent series in z over Q(g,k), coefficients through z^upto."""
    N = sp.Poly(num, zs)
    Dp = sp.Poly(den, zs)
    m = min(mon[0] for mon in Dp.monoms())
    lead = Dp.coeff_monomial(zs ** m)
    # num/den = z^{-m} * num / (lead * (1 + rest))
    rest = sp.expand(sp.expand(den / zs ** m) / lead - 1)
    n0 = sp.expand(num / lead)
    out = {}
    lo = min(mon[0] for mon in N.monoms()) - m
    # power series inverse of (1 + rest) through the needed order
    need = upto - lo + 1
    inv = sp.Integer(1)
    term = sp.Integer(1)
    for _ in range(need + 1):
        term = sp.expand(-term * rest)
        term = sum(term.coeff(zs, j) * zs ** j for j in range(need + 1))
        inv += term
    prod = sp.expand(n0 * inv)
    for j in range(lo + m, upto + m + 1):
        c = sp.factor(sp.simplify(prod.coeff(zs, j)))
        if c != 0:
            out[j - m] = c
    return out


points = {"x=0": (R.constant(0), U, -U / 2), "x=U": (U, R.constant(0), U / 2)}
res = {}
for name, P in points.items():
    h0 = {i: F[i][0] for i in range(9)}
    h1 = {i: F[i][1] for i in range(9)}
    for i in range(9):
        assert at(h0[i], P) == 0, (name, i, "row does not vanish at the boundary point")
    piv = (0, 3, 6)
    J = sp.Matrix([[tosym(at(h0[i].derivative(x), P)) for x in ("u", "v", "e")] for i in piv])
    b = sp.Matrix([tosym(at(h1[i], P)) for i in piv])
    grad = sp.Matrix([[tosym(at(h0[1].derivative(x), P)) for x in ("u", "v", "e")]])
    d1 = tosym(at(h1[1], P))
    det = sp.expand(J.det())
    adj = J.adjugate()
    num = sp.expand(d1 * det - (grad * adj * b)[0, 0])
    sc = series_coeffs(num, det, 7)
    res[name] = sc
    dz = sp.Poly(det, zs)
    print(f"{name}: rows 0-8 vanish at the point; det J lowest z-order {min(mm[0] for mm in dz.monoms())}, "
          f"coefficient {sp.factor(dz.coeff_monomial(zs ** min(mm[0] for mm in dz.monoms())))}", flush=True)
    print(f"  r_P = d/dh row1 along the branch: z-coefficients through z^7:", flush=True)
    for j, c in sorted(sc.items()):
        print(f"    z^{j}: {c}", flush=True)
print(f"done [{time.time() - T0:.0f}s]", flush=True)
