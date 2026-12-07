"""M154 second derivation (fork), sub-wall node 0 < w < 1 at h_F = 0, from the STATEMENT's chart rows only
(swarm/M146/attach/rows/ through chart_engine.py; nothing of own_engine.py or of the raw rows of X64/X73 is read;
swarm/M154/brief/faces_h0.txt and the parent's subwall_first.txt are NOT read here).

Even chart equations used (lowest T-layer = wall face, A-power 0; B = Z^2 = t z^2, P = Dz/z):
   E1 : c d (r_2 + s_2 - 2A)                       (the A-equation)
   R0 : Xi_4 - hFFF
   Hs : sum_{j=0..4} T^(2j) R_{3+j}                (R3..R7 = H04, H13, H22, H31, H40; the polarization H_{4,0})
1. Support: Z-degrees and beta-degrees of the T-layers 0, 1, 2 (relative to the face layer) of these equations
   and of each R_{3+j}.  Claim to confirm: layer 0 has Z-degree in {0, 2, 4, ...} (relative to its lowest), layer 1 has
   only terms of odd Z-degree >= 1.
2. Leading order at the base l = 2x (Dl = -2x^2), B = 0: the spin-free parts, coefficient by coefficient in X ->
   profile stratum (Singular, reduced Groebner basis; compared with the parent's stratum by ideal inclusion both ways).
3. First order in (n0, n1, B), n_i = D^i(l - 2x), at the base DP = xP - P^2, on the stratum.
4. Combinations free of n_i.
Exact over Q, X, P and the free profiles symbolic.
"""
import sys
from pathlib import Path
import sympy as sp
sys.path.insert(0, str(Path("swarm/M154/lane/second").resolve()))
sys.path.insert(0, str(Path(".").resolve()))
from chart_engine import build, evaluate, equations, NAMES
from qslib import singular

# ---------- 1. supports from the engine (raw variables)
N = 5
eng, val = build(N)
iZ = [NAMES.index(f"Z{k}") for k in range(9)]
ib, ih = NAMES.index("b"), NAMES.index("h")
eqs = equations()
print("== 1. supports {(Z-degree, beta-degree): number of monomials} of the T-layers above the face layer, h_F = 0")
ser = {}
for name in ("E1_A", "R0_Xi", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"):
    s, Nc, Nd = evaluate(eng, val, eqs[name])
    ser[name] = s
    k0 = None
    out = []
    for i, c in enumerate(s.c):
        sup = {}
        for ex, co in c.to_dict().items():
            if ex[ih]:
                continue
            key = (sum(ex[j] for j in iZ), ex[ib])
            sup[key] = sup.get(key, 0) + 1
        if sup and k0 is None:
            k0 = i
        if k0 is not None and i <= k0 + 2:
            out.append((i - k0, sorted(sup.items())))
    zmin = min(k[0] for k, _ in out[0][1])
    ok0 = all((k[0] - zmin) % 2 == 0 and k[1] == 0 for k, _ in out[0][1])
    ok1 = all((k[0] - zmin) % 2 == 1 and k[0] - zmin >= 1 for k, _ in out[1][1])
    print(f"{name} (times c^{Nc} d^{Nd}; lowest Z-degree of the face {zmin}):")
    for i, sup in out:
        print(f"   layer {i}: {sup}")
    print(f"   layer 0: Z-degree - {zmin} even and beta-free: {ok0};  layer 1: Z-degree - {zmin} odd and >= 1: {ok1}")
    assert ok0 and ok1

# the polarized sum Hs = sum_j T^(2j) R_{3+j}: layers aligned at the common face exponent
hs = None
for j, name in enumerate(("R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40")):
    s = ser[name]
    assert s.m + 2 * j == ser["R3_H04"].m, "T-exponents of R_{3+j} are not -2j apart"
    hs = list(s.c) if hs is None else [p_ + q_ for p_, q_ in zip(hs, s.c)]
k0 = next(i for i, c in enumerate(hs) if c)
print("Hs = sum_j T^(2j) R_{3+j}:")
for i in range(k0, k0 + 3):
    sup = {}
    for ex, co in hs[i].to_dict().items():
        if ex[ih]:
            continue
        key = (sum(ex[j] for j in iZ), ex[ib])
        sup[key] = sup.get(key, 0) + 1
    print(f"   layer {i - k0}: {sorted(sup.items())}")
    if i == k0 + 1:
        assert all(k[0] % 2 == 1 for k in sup), "layer 1 of Hs"

# ---------- faces in residue variables (written by layers_chart.py from the same engine)
X, L, u, du, A, P, v, dv, B, bb = sp.symbols("X L u du A P v dv B b")
n0, n1 = sp.symbols("n0 n1")
PROF = "hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
hFF, hFFF, hFFFF, omF, omG, lFF, lFG, lGG, mFFF, mFFG, mFGG, mGGG = sp.symbols(PROF)
lay = {}
for ln in Path("swarm/M154/lane/second/chartlayers_h0.txt").read_text().splitlines():
    nm, k, te, pp = ln.split("|")
    lay[(nm, int(k))] = sp.sympify(pp)


def face(name):
    f = sp.expand(lay[(name, 0)])
    pa = sp.Poly(f, A)
    assert all(m[0] % 2 == 0 for m in pa.monoms()), (name, "not even in A")
    g = sp.expand(f.subs(A, sp.sqrt(B)))
    assert not g.has(sp.sqrt(B)) and not g.has(du) and not g.has(dv) and not g.has(bb)
    return g


F = {"E1": face("E1_A"), "R0": face("R0_Xi")}
gj = [face(n) for n in ("R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40")]
F["Hs"] = sp.expand(sum(gj))
for j, g in enumerate(gj):
    F[f"R{3+j}"] = g

# ---------- 2. leading order
print("== 2. leading order: B = 0, l = 2x, Dl = -2x^2 (the spin-free parts do not contain P, DP)")
base0 = {L: 2 * X, u: -2 * X**2, B: 0}
conds = []
for k in ("E1", "R0", "Hs", "R3", "R4", "R5", "R6", "R7"):
    f0 = sp.expand(F[k].xreplace(base0))
    assert not f0.has(P) and not f0.has(v), k
    cs = [c for c in sp.Poly(f0, X).all_coeffs() if c != 0]
    conds += cs
    if k in ("E1", "R0", "Hs"):
        print(f"{k} spin-free at l = 2x: {sp.factor(f0)}")
parent = [omF - 4, hFF, hFFF, lFF + 4, lFG + 2 * omG, hFFFF, mFFF - 8, mFFG - 6 * omG, mFGG + 4 * lGG]
script = singular.ring(0, PROF) + "\noption(redSB);\n" + singular.ideal(conds, name="Iq") + "\nideal G = std(Iq);\n"
script += singular.ideal(parent, name="Fq") + "\n"
script += singular.emit("std", "G") + singular.emit("dim", "dim(G)")
script += singular.emit("me_in_parent", "size(reduce(Iq, std(Fq)))") + singular.emit("parent_in_me", "size(reduce(Fq, G))")
res = singular.run(script, timeout=600, max_rss_gb=0.9, log_path="swarm/M154/lane/second/sing_subwall_stratum.txt")
print("Singular ok:", res.ok)
if not res.ok:
    print("NOT OK:", res.reason); sys.exit(3)
print("   reduced Groebner basis of all X-coefficients of the spin-free parts (E1, R0, Hs, R3..R7):", res.values["std"])
print("   dimension in the 12 profile constants:", res.values["dim"])
print("   own ideal in the parent's stratum ideal (0 = yes):", res.values["me_in_parent"], "; parent's in own (0 = yes):", res.values["parent_in_me"])
strat = {omF: 4, hFF: 0, hFFF: 0, lFF: -4, lFG: -2 * omG, hFFFF: 0, mFFF: 8, mFFG: 6 * omG, mFGG: -4 * lGG}

# ---------- 3. first order
print("== 3. first order in (n0, n1, B) at l = 2x + n0, Dl = -2x^2 + n1, DP = xP - P^2, on the stratum")
lin = {L: 2 * X + n0, u: -2 * X**2 + n1, v: X * P - P**2}
rows = {}
for k, f in F.items():
    g = sp.expand(f.xreplace(lin).xreplace(strat))
    pol = sp.Poly(g, n0, n1, B)
    out = {}
    for mon, c in pol.terms():
        d = sum(mon)
        if d == 0:
            assert sp.expand(c) == 0, (k, "zeroth order does not vanish", c)
        elif d == 1:
            out[mon] = sp.factor(c)
    rows[k] = [out.get(m, sp.Integer(0)) for m in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    print(f"{k}: coefficients of (n0, n1, B): {rows[k]}   free symbols {sorted(map(str, set().union(*[c.free_symbols for c in rows[k]])))}")
norm = {"C3 := 8 E1": [8 * c for c in rows["E1"]], "H30 := (4/3) R0 (+ (B/2)(C3 + W11), second order at this base)": [sp.Rational(4, 3) * c for c in rows["R0"]],
        "H40 := Hs": rows["Hs"]}
print("in the first test's normalization:")
for k, r in norm.items():
    print(f"   {k}: {[sp.factor(c) for c in r]}")

# ---------- 4. combinations free of n
print("== 4. combinations")
M = sp.Matrix([rows["E1"], rows["R0"], rows["Hs"]])
print("det of (E1, R0, Hs) in (n0, n1, B) =", sp.factor(M.det()))
Mn = sp.Matrix([[8 * c for c in rows["E1"]], [sp.Rational(4, 3) * c for c in rows["R0"]], rows["Hs"]])
print("det of (8 E1, (4/3) R0, Hs) in (n0, n1, B) =", sp.factor(Mn.det()), "  (the first test's normalization of C3, H30, H40)")
a, c = sp.symbols("a c")
comb = [sp.expand(rows["Hs"][i] + a * rows["R0"][i] + c * rows["E1"][i]) for i in range(3)]
sol = sp.solve([comb[0], comb[1]], [a, c], dict=True)
for q in sol:
    print(f"Hs + ({q[a]}) R0 + ({q[c]}) E1 : coefficients of (n0, n1, B) = {[sp.factor(sp.expand(x_.subs(q))) for x_ in comb]}")
    print(f"   i.e. H40 + ({sp.Rational(3, 4) * q[a]}) H30 + ({q[c] / 8}) C3 in the first test's normalization")
# the same with each single R_{3+j} in place of Hs
for j in range(5):
    k = f"R{3+j}"
    comb = [sp.expand(rows[k][i] + a * rows["R0"][i] + c * rows["E1"][i]) for i in range(3)]
    sol = sp.solve([comb[0], comb[1]], [a, c], dict=True)
    for q in sol:
        print(f"{k} + ({q[a]}) R0 + ({q[c]}) E1 : coefficients of (n0, n1, B) = {[sp.factor(sp.expand(x_.subs(q))) for x_ in comb]}")
print("EXIT 0")
