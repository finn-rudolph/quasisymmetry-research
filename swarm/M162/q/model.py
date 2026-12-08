"""M162: is X89's pair (F, D12) at the k-face a coordinate change in (z, h) of the same pair for a (g,k)-model?
Model profile: every constant zero except omF = 4 + g, lFG = k/2 (so k = 2 lFG).  Full profile: X89 referee's CASE
'rand' (same g, k).  Line (1,3,5), weights (4,5).  Computes N = F and D12 for both through weight 44 resp. 39,
their differences, and solves the FIRST-ORDER equivalence problem
     N_mod(z + dz, h + dh) (1 + uN) = N_full  (through 44),   D_mod(z + dz, h + dh)(1 + uD) = D_full (through 39)
with dz, dh, uN, uD polynomials of positive relative weight (all monomials of weight <= the needed order).
Negative control: the same test with D_full replaced by D_mod + (z D_mod's face) must be solvable.
Usage: swarm/sw run M162 swarm/M162/q/model.py
"""
import sys
import time
from fractions import Fraction
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
import indep_face as IF  # noqa: E402
from indep_rows import rows as export  # noqa: E402
from indep_checks import CASES, PROF, gk  # noqa: E402

wz, wh = 4, 5
TOPN, TOPD = 44, 39
t0 = time.time()
R = export(None, log=lambda s: None)
full = dict(CASES["rand"])
g, k = gk("rand")
CASES["model"] = {p: "0" for p in PROF}
CASES["model"]["omF"] = str(4 + g)
CASES["model"]["lFG"] = str(k / 2)
assert gk("model") == (g, k)
z, h = sp.symbols("z h")


def pair(case):
    IF.set_ctx(())
    rows = IF.line_rows(R, case, 3, 5)
    s = IF.Solver(rows, wz, wh, TOPN + wh)
    vals, AB = s.solve((0, 3, 6))
    (s0, s1) = vals[2]
    A1, B1 = AB[1]
    A2, B2 = AB[2]
    N = s.cut(A1 * A1 + s1 * A1 * B1 - s0 * B1 * B1, TOPN)
    D = s.cut(A1 * B2 - A2 * B1, TOPD)
    tos = lambda p: sum((sp.Rational(int(c.p), int(c.q)) * z**int(m[0]) * h**int(m[1])
                         for m, c in zip(p.monoms(), p.coeffs())), sp.Integer(0))
    return tos(N), tos(D)


def wpart(p, w):
    return sum((c * z**i * h**j for (i, j), c in sp.Poly(p, z, h).as_dict().items() if wz * i + wh * j == w),
               sp.Integer(0))


Nm, Dm = pair("model")
Nf, Df = pair("rand")
print(f"g = {g}, k = {k} [{time.time()-t0:.0f}s]", flush=True)
for w in range(40, TOPN + 1):
    print(f"N  weight {w}: full - model = {sp.factor(wpart(Nf - Nm, w))}", flush=True)
for w in range(35, TOPD + 1):
    print(f"D12 weight {w}: full - model = {sp.factor(wpart(Df - Dm, w))}", flush=True)


def mons(lo, hi):
    return [z**i * h**j for i in range(12) for j in range(10) if lo <= wz * i + wh * j <= hi]


def first_order(Nt, Dt, label):
    """unknown dz (weights 5..8), dh (6..9), uN (1..4), uD (1..4); linear in the unknowns"""
    unk, dz, dh, uN, uD = [], 0, 0, 0, 0
    for nm, lo, hi in (("a", 5, 8), ("b", 6, 9), ("m", 1, 4), ("n", 1, 4)):
        for mo in mons(lo, hi):
            c = sp.Symbol(f"{nm}_{sp.Poly(mo, z, h).monoms()[0]}")
            unk.append(c)
            if nm == "a":
                dz += c * mo
            elif nm == "b":
                dh += c * mo
            elif nm == "m":
                uN += c * mo
            else:
                uD += c * mo
    eqs = []
    dN = sp.expand(sp.diff(Nm, z) * dz + sp.diff(Nm, h) * dh + Nm * uN - (Nt - Nm))
    dD = sp.expand(sp.diff(Dm, z) * dz + sp.diff(Dm, h) * dh + Dm * uD - (Dt - Dm))
    for p, top in ((dN, TOPN), (dD, TOPD)):
        for (i, j), c in sp.Poly(p, z, h).as_dict().items():
            if wz * i + wh * j <= top:
                eqs.append(c)
    sol = sp.linsolve(eqs, unk)
    print(f"{label}: {len(eqs)} equations in {len(unk)} unknowns: "
          f"{'SOLVABLE' if sol != sp.S.EmptySet else 'NO first-order coordinate change'}", flush=True)
    return sol != sp.S.EmptySet


r1 = first_order(Nf, Df, "full vs model (N through 44, D12 through 39)")
ctl = first_order(Nm, Dm + sp.expand(z * wpart(Dm, 35)), "control: D_mod + z*face(D_mod)")
print("RESULT:", "NEGATIVE (no coordinate change)" if not r1 else "a first-order coordinate change exists",
      "| control", "OK" if ctl else "FAILED", f"[{time.time()-t0:.0f}s]")
