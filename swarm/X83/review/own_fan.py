"""X83 referee: the h_F = 0 parabolic fan from the v5 engine (own Laurent arithmetic and Frenet dictionary; the lane
used X78's logarithmic_faces).  Bounded-spin variables z = 2(c - d) - beta t with z ~ T^(-w); slope
D x = h - x^2 + beta T^2 z substituted (h = h_F = 0, beta = 1); layers (T-exponent i, spin-jet degree j), weight
i - w j.  Flat data: x, l and all their jets have residue 0, normalized z-jets D^k z / z have residue 0 for k >= 1,
spin amplitude A != 0.  On the minimal face only pure z0^j terms survive; their sum, a polynomial in A, is the
obstruction.  Usage: own_fan.py P0 | random <seed>   (P0 = the lane's profile omF = 4, lFF = -4, mFFF = 8)."""
import sys, time, random
from fractions import Fraction as Fr
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "swarm/X78/review/v5"))
import own_v5_faces as V
from own_logjets import Lau, frenet, row_info, evaluate, PROF
from flint import fmpq
import sympy as sp

t0 = time.time()
KEYS = ["C3", "L4_W11", "W30", "W31"] + [f"H3{v}" for v in range(4)] + [f"H4{v}" for v in range(5)]
Rg, G, names = V.jet_ring([], "xlz")
one = Rg.constant(1)
if sys.argv[1] == "P0":
    pv = dict.fromkeys(PROF, 0); pv.update(omF=4, lFF=-4, mFFF=8)
else:
    rnd = random.Random(int(sys.argv[2]))
    pv = {p: Fr(rnd.randint(-50, 50), rnd.randint(1, 9)) for p in PROF}
print("profile (h_F = 0, beta = 1):", {k: str(v) for k, v in pv.items()}, flush=True)
prof = {p: one * fmpq(Fr(pv[p]).numerator, Fr(pv[p]).denominator) for p in PROF}
prof["hF"] = Rg.constant(0)
zi = [names.index(f"z{k}") for k in range(V.NJ)]
iz0 = names.index("z0")
bad = []
for key in KEYS:
    groups, mrow, mneg = row_info(V.RAW, V.POL[key])
    L = Lau(10 ** 6, Rg.constant(0))
    # D x0 = h - x0^2 (+ b z0 at T^(e+2)); h -> 0, b -> 1 below
    D = V.make_D(L, G, names, "lz", (2, G["b"] * G["z0"]))
    val = frenet(L, {0: G["x0"]}, {0: G["l0"]}, {0: G["z0"]}, one, D, one)
    s = evaluate(L, val, prof, groups, one, 10 ** 6)
    lay = {}
    pure = {}
    for e, c in s.items():
        c = c.subs({"h": 0, "b": 1})
        for ex, q in c.to_dict().items():
            j = int(sum(int(ex[i]) for i in zi)); e = int(e)
            lay.setdefault((e, j), 0)
            if all(int(ex[i]) == 0 for i in range(len(ex)) if i != iz0):
                pure[(e, j)] = pure.get((e, j), 0) + q
    lay = set(lay)
    pure = {k: v for k, v in pure.items() if v != 0}
    def face(w):
        low = min(i - w * j for i, j in lay)
        return {k for k in lay if k[0] - w * k[1] == low}
    cuts = {Fr(0), Fr(2)}
    for (i, j) in lay:
        for (a, b) in lay:
            if j != b:
                w = Fr(i - a, j - b)
                if 0 < w < 2 and (i, j) in face(w) and (a, b) in face(w):
                    cuts.add(w)
    cuts = sorted(cuts)
    tests = cuts[:-1] + [(a + b) / 2 for a, b in zip(cuts, cuts[1:])]
    obstructed = []
    A = sp.Symbol("A")
    for w in sorted(tests):
        f = face(w) & set(pure)
        if f:
            poly = sp.factor(sum(sp.Rational(int(pure[k].p), int(pure[k].q)) * A ** k[1] for k in f))
            if poly != 0:
                obstructed.append((str(w), str(poly)))
    print(key, "breakpoints", ",".join(map(str, cuts)), "| flat data obstructed at", obstructed if obstructed else "none", flush=True)
    bad += [(key, o) for o in obstructed]
print("SUMMARY:", "flat data passes every first face for all 0 <= w < 2" if not bad else
      "obstructed weights: " + "; ".join(sorted({w for k, (w, p) in bad}, key=Fr)))
print("time %.1f s" % (time.time() - t0))
