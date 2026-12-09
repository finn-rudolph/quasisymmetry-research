"""M173 referee: the ground truth of route A from M152's data by a second engine (sympy, not flint).

1. Rebuilds B_3P, B_34, B_45 from scratch/M152/nz_resV.pkl with sympy: parse, divide by the largest power of W0,
   divide by q = 160U^2 - 1262U + 2491 while it divides, take the primitive integer part (M153 modchain.py's recipe,
   re-implemented); compares with the lane's scratch/M173/sylv/inputs.json (up to sign).
2. Res_U(B_3P(w), B_34(w)) and Res_U(B_3P(w), B_45(w)) at a few integer points by sympy's resultant (subresultant PRS
   over ZZ), against the lane's stored R1(w), R2(w); and the degree, order at 0 and the row-max bounds.
   With --all: at every point w = 1 .. D+1 of the row-max bound D (533, 666), i.e. route A's identity R_i = Res_U in
   full by a third engine (a polynomial of degree <= D is fixed by D+1 values; deg R_i <= D is checked too).
usage: SW_TIMEOUT=1800 swarm/sw run M173 swarm/M173/review/res_check.py [--all]
"""
import sys
import json
import pickle
import time
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
U, W0 = sp.symbols("U W0")
d = pickle.load(open(ROOT / "scratch/M152/nz_resV.pkl", "rb"))
lane = json.loads((ROOT / "scratch/M173/sylv/inputs.json").read_text())
q = sp.Poly(160 * U ** 2 - 1262 * U + 2491, U, W0, domain="QQ")
B = {}
for k in ("3P", "34", "45"):
    t0 = time.time()
    f = sp.Poly(sp.sympify(d[k].replace("^", "**"), locals={"U": U, "W0": W0}), U, W0, domain="QQ")
    m = min(mon[1] for mon in f.monoms())
    f = sp.Poly(sp.expand(f.as_expr() / W0 ** m), U, W0, domain="QQ")
    while True:
        a, r = sp.div(f, q)
        if not r.is_zero:
            break
        f = a
    _, fz = f.clear_denoms(convert=True)
    fz = fz.primitive()[1]
    du, dw = fz.degree(U), fz.degree(W0)
    arr = [[0] * (dw + 1) for _ in range(du + 1)]
    for (i, e), c in zip(fz.monoms(), fz.coeffs()):
        arr[i][e] = int(c)
    neg = [[-x for x in r] for r in arr]
    same = arr == lane["B"][k] or neg == lane["B"][k]
    B[k] = fz if arr == lane["B"][k] else -fz   # the lane's sign, so that R(w) is comparable
    print(f"B_{k}: {len(fz.terms())} terms, degrees {(du, dw)}, W0^{m} removed; equals the lane's: {same} "
          f"({time.time() - t0:.1f} s)", flush=True)


def res_at(a, b, w):
    fa = sp.Poly(a.as_expr().subs(W0, w), U, domain="ZZ")
    fb = sp.Poly(b.as_expr().subs(W0, w), U, domain="ZZ")
    # formal degrees = the U-degrees of B: the leading U-coefficient must not vanish at w (checked)
    assert fa.degree() == a.degree(U) and fb.degree() == b.degree(U)
    return int(sp.resultant(fa, fb))


ALL = "--all" in sys.argv
for (a, b), pts in ((("3P", "34"), [1, 2, 267, 534]), (("3P", "45"), [1, 333, 667])):
    R = lane["R"][f"{a}_{b}"]
    m, n = B[a].degree(U), B[b].degree(U)
    rowmax = n * B[a].degree(W0) + m * B[b].degree(W0)
    lo = next(i for i, c in enumerate(R) if c)
    print(f"R_{a}_{b}: stored degree {len(R) - 1}, order at 0 {lo}; Sylvester order {m + n}, row-max bound {rowmax} "
          f"(lane: {lane['rowmax'][f'{a}_{b}']})", flush=True)
    if ALL:
        assert len(R) - 1 <= rowmax
        t0 = time.time()
        bad = [w for w in range(1, rowmax + 2) if res_at(B[a], B[b], w) != sum(c * w ** e for e, c in enumerate(R))]
        print(f"  all {rowmax + 1} points w = 1..{rowmax + 1}: mismatches {bad} ({time.time() - t0:.1f} s)", flush=True)
        continue
    for w in pts:
        t0 = time.time()
        r = res_at(B[a], B[b], w)
        Rw = sum(c * w ** e for e, c in enumerate(R))
        print(f"  w = {w}: sympy Res = stored R(w): {r == Rw}; -R(w): {r == -Rw}; {abs(r).bit_length()} bits "
              f"({time.time() - t0:.1f} s)", flush=True)
