"""M154 second derivation, step 5: profile strata of the two B = 4 survivors (L = 4X/3, L = 4X) from the chart faces.
Faces used (all from chartlayers_h0.txt): layer 2 of E1, E2, R0, R1, R3, R4, R5 (R2, R6, R7 have the same layer-2
faces as R1, R4, R3), and the layer-3 faces of the three combinations whose layer-2 faces cancel:
T^2 R2 - R1,  -4 R3 - 2 T^2 R4 + 2 T^6 R6 + 4 T^8 R7,  -4 R3 + 2 T^2 R4 - 2 T^6 R6 + 4 T^8 R7.
On a survivor: B = 4, P = L/2, L = r X, dL = -r X^2, d^2 L = 2 r X^3 (dX = -X^2), dP = dL/2.  X is transcendental,
so every X-coefficient of every face vanishes.  Reduced Groebner basis of these coefficients over Q (Singular).
"""
import sys
from pathlib import Path
import sympy as sp
sys.path.insert(0, str(Path(".").resolve()))
from qslib import singular

X, L, u, du, A, P, v, dv, B, bb = sp.symbols("X L u du A P v dv B b")
PROF = "hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
prof = sp.symbols(PROF)
lay = {}
for ln in Path("swarm/M154/lane/second/chartlayers_h0.txt").read_text().splitlines():
    n, k, te, pp = ln.split("|")
    lay[(n, int(k))] = sp.sympify(pp)


def norm(f):
    f = sp.expand(f)
    pa = sp.Poly(f, A)
    par = {m[0] % 2 for m in pa.monoms()}
    assert len(par) == 1
    amin = min(m[0] for m in pa.monoms())
    g = sp.expand(sp.expand(f / A**amin).subs(A, sp.sqrt(B)))
    assert not g.has(sp.sqrt(B))
    return g


faces = {n: norm(lay[(n, 0)]) for n in ("E1_A", "E2_De", "R0_Xi", "R1_W12", "R3_H04", "R4_H13", "R5_H22")}
for a_, b_ in (("R1_W12", "R2_W21"), ("R4_H13", "R6_H31"), ("R3_H04", "R7_H40")):
    assert sp.expand(lay[(a_, 0)] - lay[(b_, 0)]) == 0
faces["W31comb"] = norm(lay[("R2_W21", 1)] - lay[("R1_W12", 1)])
faces["H41comb"] = norm(-4 * lay[("R3_H04", 1)] - 2 * lay[("R4_H13", 1)] + 2 * lay[("R6_H31", 1)] + 4 * lay[("R7_H40", 1)])
faces["H43comb"] = norm(-4 * lay[("R3_H04", 1)] + 2 * lay[("R4_H13", 1)] - 2 * lay[("R6_H31", 1)] + 4 * lay[("R7_H40", 1)])
for k, f in faces.items():
    assert not f.has(bb), (k, "beta in a face")
first = {"4/3": "hFF, omF, hFFF, lFF, lFG, hFFFF, mFFF, mFFG, mFGG",
         "4": "hFF, omF + 8, -mFFG + 22*omG, hFFF, lFF + 12, 11*lFG - 2*mFFG, 8*lGG - mFGG, hFFFF, mFFF + 36"}
for r in (sp.Rational(4, 3), sp.Integer(4)):
    sub = {B: 4, L: r * X, P: r * X / 2, u: -r * X**2, v: -r * X**2 / 2, du: 2 * r * X**3, dv: r * X**3}
    conds = []
    for k, f in faces.items():
        g = sp.expand(f.xreplace(sub))
        cs = [c for c in sp.Poly(g, X).all_coeffs() if c != 0]
        conds += cs
    script = singular.ring(0, PROF) + "\noption(redSB);\n" + singular.ideal(conds, name="Iq") + "\nideal G = std(Iq);\n"
    script += singular.emit("std", "G") + singular.emit("dim", "dim(G)")
    script += "ideal Fq = " + first[str(r)].replace("**", "^") + ";\n"
    script += singular.emit("me_in_first", "size(reduce(Iq, std(Fq)))") + singular.emit("first_in_me", "size(reduce(Fq, G))")
    res = singular.run(script, timeout=600, max_rss_gb=0.9, log_path=f"swarm/M154/lane/second/sing_strata_{r.p}_{r.q}.log")
    print(f"L = {r} X: {len(conds)} coefficient conditions; Singular ok = {res.ok}")
    if res.ok:
        vv = res.values
        print("   reduced Groebner basis:", vv["std"])
        print("   dimension of the stratum in the 12 profile constants:", vv["dim"])
        print("   own ideal inside the first test's ideal (0 = yes):", vv["me_in_first"], "; first test's ideal inside own (0 = yes):", vv["first_in_me"])
    else:
        print("   NOT OK:", res.reason)
