"""M277. Pairs with shear on conics at literal P4: analysis of the four nontrivial cases and a second-engine check.

Run: swarm/sw run M277 swarm/M277/pairs_analyze.py > swarm/M277/pairs_analyze.txt
Input: swarm/M277/pairs/pairs_<lambda>_<pairs>_<shear|plateau>.json  (pairs_shear.py, X87 engine, exact over Q).
For each case: the remaining equations are reduced by hand-chosen steps (sympy, exact), real sample points are found
(numerical), and at each sample point the rows Q2, C32, Q3 of X162's independent Cartesian engine, with free shear
AND the kernels ker_1, ker_2 added to beta_1, beta_2 (the degree-3 and degree-4 radial equations are NOT imposed),
are evaluated in 40-digit arithmetic on the conic.  A row is zero if |row| / |largest term| < 1e-30.
"""
import json
import sys
import sympy as sp

sys.path.insert(0, "swarm/X162")
import cartesian as C

DPS = 40
A, W = sp.symbols("A W", positive=True)
I2, j2, pp, b11, b20, c30, c03, a2C, l = sp.symbols("I2 j2 pp b11 b20 c30 c03 a2C l")
LOC = dict(A=A, W=W, I2=I2, j2=j2, pp=pp, b11=b11, b20=b20, c30=c30, c03=c03, a2C=a2C)


def load(lam, pairs, shear):
    d = json.load(open(f"swarm/M277/pairs/pairs_{lam}_{pairs}_{'shear' if shear else 'plateau'}.json"))
    d["solved"] = {k: sp.sympify(v, locals=LOC) for k, v in d["solved"].items()}
    d["eqs"] = {k: sp.sympify(v, locals=LOC) for k, v in d["eqs"].items()}
    return d


# ---------------- X162 rows with free shear and both kernels (literal convention)
orig = C.data


def data_mixed(top, plateau):
    assert not plateau
    S, beta, I, G, om = orig(top, False)
    g, u, v = C.g, C.u, C.v
    beta = dict(beta)
    beta[1] = beta[1] + g['a'] * u + g['b'] * v
    beta[2] = beta[2] + g['c'] * (u * u - v * v) + 2 * g['d'] * u * v
    return S, beta, I, G, om


C.data = data_mixed
ROWS = C.raw(top=4, plateau=False)
NAMES = C.names
for key in ("Q2", "C32", "Q3"):
    deg = dict(zip(NAMES, ROWS[key].degrees()))
    print(f"X162 row {key} with kernels and free shear: {len(ROWS[key])} terms; degrees in a, b, c, d, j2:",
          [int(deg[s]) for s in ("a", "b", "c", "d", "j2")])


def check(label, lam, Av, Wv, I2v, consts, pairC):
    """consts: dict of constants (numbers); pairC: dict h -> (aC, bC).  Returns worst relative residual."""
    Av, Wv, I2v = (sp.Float(str(z), DPS) if not isinstance(z, sp.Float) else z for z in (Av, Wv, I2v))
    n = lam * Wv
    J = I2v - (n - Wv) * Av
    e = sp.sqrt(Av**2 - 1)
    K = Av + e * sp.cos(2 * Wv * l)
    sig = sp.diff(K, l) / (2 * Wv * K)
    x = -n * sig
    p = sp.diff(K, l) / (2 * K) + x
    Y = (J - Wv / K) - I2v + n / K
    ric = sp.diff(x, l) - (x**2 + n**2 * (1 - 1 / K**2) + 2 * n * Y / K)
    xi, eta = K - Av, -sp.diff(K, l) / (2 * Wv)
    pv = {}
    for h, (aC, bC) in pairC.items():
        d = sp.Rational(lam) * h / 2
        assert d.q == 1
        z = (aC + sp.I * bC) * (xi + sp.sign(d) * sp.I * eta) ** abs(int(d))
        pv["ab"[0] if h == 1 else "c"] = sp.re(sp.expand(z))
        pv["b" if h == 1 else "d"] = sp.im(sp.expand(z))
    Pj, Tj = [p], [Y]
    for _ in range(5):
        Pj.append(sp.diff(Pj[-1], l)); Tj.append(sp.diff(Tj[-1], l))
    worst = sp.Float(0)
    for lv in ("0.3", "1.1", "2.3"):
        lv = sp.Float(lv, DPS)
        kv = sp.sqrt(sp.N(K.subs(l, lv), DPS))
        v = {"k": kv, "ki": 1 / kv, "nu": n, "ni": 1 / n, "x": sp.N(x.subs(l, lv), DPS), "I2": I2v}
        for j in range(6):
            v[f"P{j}"] = sp.N(Pj[j].subs(l, lv), DPS); v[f"T{j}"] = sp.N(Tj[j].subs(l, lv), DPS)
        for s_ in "abcd":
            v[s_] = sp.N(pv[s_].subs(l, lv), DPS) if s_ in pv else sp.Float(0)
        v.update({k_: sp.N(val, DPS) for k_, val in consts.items()})
        assert abs(sp.N(ric.subs(l, lv), DPS)) < sp.Float(10) ** (-30)
        for name in ("Q2", "C32", "Q3"):
            tot, big = sp.Float(0, DPS), sp.Float(0, DPS)
            for mon, c in ROWS[name].to_dict().items():
                term = sp.Rational(int(c.p), int(c.q))
                for nm, ex in zip(NAMES, mon):
                    ex = int(ex)
                    if ex:
                        term = term * v[nm] ** ex
                tot += term
                big = max(big, abs(term))
            worst = max(worst, abs(tot) / big)
    amp = {h: (sp.N(a_, 8), sp.N(b_, 8)) for h, (a_, b_) in pairC.items()}
    print(f"   [{label}] X162 rows at 3 values of l: largest |row|/|largest term| = {sp.N(worst, 3)} "
          f"{'PASS' if worst < sp.Float(10) ** (-30) else 'FAIL'}; pair amplitudes {amp}, j2 = {sp.N(consts['j2'], 8)}, "
          f"pp = {sp.N(consts['pp'], 8)}")
    return worst < sp.Float(10) ** (-30)


def consts_at(d, vals):
    """All constants at a numerical point: solved ones by substitution, free ones from vals."""
    out = {}
    names = ["b20", "b11", "b02", "pp", "c30", "c21", "c12", "c03", "I4", "j2"]
    for nm in names:
        if nm in d["solved"]:
            out[nm] = sp.N(d["solved"][nm].subs(vals), DPS)
        else:
            sym = LOC.get(nm)
            out[nm] = sp.N(vals.get(sym, 0), DPS)
    return out


def pair_at(d, vals, h):
    def get(nm):
        if nm in d["solved"]:
            return sp.N(d["solved"][nm].subs(vals), DPS)
        return sp.N(vals.get(LOC.get(nm, sp.Symbol(nm)), 0), DPS)
    return get(f"a{h}C"), get(f"b{h}C")


F = lambda s_: sp.Float(s_, DPS)
ok = True
data31 = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
As, Js, nus, oms = sp.symbols("A J nu om")
H31 = sp.sympify(data31["residuals"][0])
J231 = sp.sympify(data31["Q3"]["j2"])


def h31(lam):
    return sp.expand(sp.numer(sp.together(H31.subs({As: A, nus: lam * W, oms: W, Js: I2 - (lam - 1) * W * A}))))


print("\n=== S+ : second pair, lambda = n/om = 1 (M23's conic) ===")
d = load("1", "2", True)
print("literal: no equation remains; unsolved:", [m for m in ("j2",) if m not in d["solved"]],
      "| a2C =", d["solved"].get("a2C", "free"), "| b2C =", sp.factor(d["solved"]["b2C"]))
print("   I4 - A j2 =", sp.factor(sp.expand(d["solved"]["I4"] - A * j2)), " (so I4 = I4[M23] + A (j2 - j2[M23]))")
print("   pp =", sp.factor(d["solved"]["pp"]), "(M23's value; independent of j2)")
print("   constants that contain j2:", [k for k, v in d["solved"].items() if v.has(j2)])
for vals in ({A: F("1.7"), W: F("0.9"), I2: F("0.35"), j2: F("0.123"), c03: 0},
             {A: F("2.4"), W: F("-0.6"), I2: F("-0.8"), j2: F("-0.4"), c03: 0}):
    ok &= check("S+ shear", 1, vals[A], vals[W], vals[I2], consts_at(d, vals), {2: pair_at(d, vals, 2)})
dp = load("1", "2", False)
print("plateau: equations left:", len(dp["eqs"]), "| b2C =", sp.factor(dp["solved"]["b2C"]), "(t_second)")

print("\n=== S- : second pair, lambda = -1 ===")
d = load("-1", "2", True)
E = sp.expand(sp.numer(sp.together(d["eqs"]["Q3[0,0]"])))
print("literal: one equation E(A, W, I2) = 0 remains, free: a2C and c30 (equivalently b2C); E =", sp.factor(E))
ratio = sp.cancel(h31(-1) / E)
print("   X31's H at lambda = -1 divided by E:", sp.factor(ratio), "(E is X31's condition iff this has no zero with A > 1)")
print("   c21 - c03 =", sp.factor(d["solved"]["c21"] - c03), "| j2 =", sp.factor(d["solved"]["j2"]))
print("   b2C =", sp.factor(d["solved"]["b2C"]))
print("   constants that contain the pair unknowns:", [k for k, v in d["solved"].items() if v.has(a2C) or v.has(c30)])
pts = []
for Av, Iv in ((F("1.5"), F("0.4")), (F("2.2"), F("-0.3")), (F("1.2"), F("1.0")), (F("3.0"), F("0.1"))):
    poly = sp.Poly(E.subs({A: Av, I2: Iv}), W)
    for r in poly.nroots(n=DPS, maxsteps=200):
        if abs(sp.im(r)) < sp.Float(10) ** (-25) and abs(sp.re(r)) > sp.Float(10) ** (-6):
            pts.append((Av, sp.re(r), Iv))
print(f"   real points of E = 0 at four (A, I2): {len(pts)}", [(sp.N(a_, 4), sp.N(w_, 6), sp.N(i_, 4)) for a_, w_, i_ in pts])
for (Av, Wv, Iv) in pts[:3]:
    vals = {A: Av, W: Wv, I2: Iv, a2C: F("0.37"), c30: F("-0.21"), c03: 0}
    ok &= check("S- shear", -1, Av, Wv, Iv, consts_at(d, vals), {2: pair_at(d, vals, 2)})
dp = load("-1", "2", False)
Fm1 = sp.expand(-4 * d["solved"]["j2"] / W)
print("plateau: equations", list(dp["eqs"]), "| each divided by F = -4 j2/W:",
      {k: ("multiple of F" if sp.rem(sp.expand(sp.numer(sp.together(v))), Fm1, I2) == 0 else "not a multiple")
       for k, v in dp["eqs"].items()})
# real points of F = E = 0 with A > 1
res = sp.resultant(E, Fm1, I2)
res = sp.factor(res)
print("   Res_I2(E, F) =", str(res)[:600])
found = []
for Av in [F(str(1 + 0.05 * i)) for i in range(1, 80)]:
    poly = sp.Poly(sp.expand(res.subs(A, Av)), W)
    if poly.degree() < 1:
        continue
    for r in poly.nroots(n=30, maxsteps=300):
        if abs(sp.im(r)) < 1e-20 and sp.re(r) > 1e-6:
            Wv = sp.re(r)
            # common root in I2
            for ri in sp.Poly(Fm1.subs({A: Av, W: Wv}), I2).nroots(n=30):
                if abs(sp.im(ri)) < 1e-20 and abs(sp.N(E.subs({A: Av, W: Wv, I2: sp.re(ri)}))) < 1e-12:
                    found.append((Av, Wv, sp.re(ri)))
print(f"   real points of F = E = 0 with 1 < A <= 5 (grid in A, W > 0): {len(found)}",
      [(sp.N(a_, 4), sp.N(w_, 8), sp.N(i_, 8)) for a_, w_, i_ in found[:6]])
if found:
    Av, Wv, Iv = found[len(found) // 2]
    sol = sp.nsolve([E.subs(A, Av), Fm1.subs(A, Av)], [W, I2], [Wv, Iv], prec=DPS)
    vals = {A: Av, W: sol[0], I2: sol[1], a2C: F("0.37"), c30: F("-0.21"), c03: 0}
    cc = consts_at(d, vals)
    print("   plateau point: A =", Av, "W =", sp.N(sol[0], 20), "I2 =", sp.N(sol[1], 20), "j2 =", sp.N(cc["j2"], 5))
    ok &= check("S- plateau", -1, Av, sol[0], sol[1], cc, {2: pair_at(d, vals, 2)})

print("\n=== F- : first pair, lambda = -2 (om = -n/2) ===")
d = load("-2", "1", True)
e1 = sp.factor(d["eqs"]["Q3[-1,1]"])
print("literal: Q3[-1,1] =", e1)
e2 = sp.expand(sp.numer(sp.together(d["eqs"]["Q3[0,0]"])))
co = sp.factor(sp.diff(e2, b20))
print("   Q3[0,0] is affine in b20 with coefficient", co)
b20s = sp.solve(e2, b20)[0]
sub = {b11: 0, b20: b20s}
b1 = sp.factor(sp.simplify(d["solved"]["b1C"].subs(sub)))
j2s = sp.factor(d["solved"]["j2"].subs(sub))
print("   so b11 = 0 (a1C = 0), b20 solved; free: A, W, I2 (3 parameters).  j2 =", j2s)
print("   pair amplitude b1C = N/D with N of", len(sp.Poly(sp.numer(b1), A, W, I2).terms()), "terms; D =", sp.denom(b1))
rr = sp.cancel(h31(-2) / sp.numer(b1))
print("   X31's H at lambda = -2 divided by numerator of b1C:", sp.factor(rr))
for vals in ({A: F("1.6"), W: F("0.5"), I2: F("0.3"), c03: 0}, {A: F("2.5"), W: F("-0.35"), I2: F("0.9"), c03: 0}):
    vals = {**vals, b11: 0, b20: sp.N(b20s.subs(vals), DPS)}
    ok &= check("F- shear", -2, vals[A], vals[W], vals[I2], consts_at(d, vals), {1: pair_at(d, vals, 1)})
dp = load("-2", "1", False)
print("plateau: extra equation", sp.factor(dp["eqs"]["Q3[2,0]"]), "(= t_first's 14 = W^2 D*)")

print("\n=== F+ : first pair, lambda = 2 (om = n/2) ===")
d = load("2", "1", True)
q1 = sp.expand(sp.numer(sp.together(d["eqs"]["C32[0,0]"])))
P1 = sp.Poly(q1, pp)
print("literal: C32[0,0] is a polynomial in pp of degree", P1.degree(), "with leading coefficient", P1.LC())
disc = sp.factor(sp.discriminant(q1, pp))
print("   discriminant in pp:", str(disc)[:700])
b1 = d["solved"]["b1C"]
print("   a1C =", d["solved"].get("a1C"), "| b1C =", sp.factor(b1))
print("   j2 =", str(sp.factor(d["solved"]["j2"]))[:300], "...")
cnt = 0
for vals in ({A: F("1.6"), W: F("0.5"), I2: F("0.3"), c03: 0}, {A: F("2.5"), W: F("0.35"), I2: F("0.9"), c03: 0},
             {A: F("1.3"), W: F("0.8"), I2: F("-0.4"), c03: 0}, {A: F("4.0"), W: F("0.2"), I2: F("1.5"), c03: 0}):
    roots = [r for r in sp.Poly(q1.subs(vals), pp).nroots(n=DPS) if abs(sp.im(r)) < sp.Float(10) ** (-25)]
    print(f"   (A, W, I2) = ({vals[A]}, {vals[W]}, {vals[I2]}): real roots pp:", [sp.N(sp.re(r), 8) for r in roots])
    for r in roots:
        v2 = {**vals, pp: sp.re(r)}
        ok &= check("F+ shear", 2, vals[A], vals[W], vals[I2], consts_at(d, v2), {1: pair_at(d, v2, 1)})
        cnt += 1
print("   literal points checked:", cnt)
dp = load("2", "1", False)
q2 = sp.expand(sp.numer(sp.together(dp["eqs"]["Q3[2,0]"])))
P2 = sp.Poly(q2, pp)
print("plateau: second equation Q3[2,0], degree in pp", P2.degree(), "leading coefficient", P2.LC())
lin = sp.expand(q1 * P2.LC() - q2 * P1.LC())
assert sp.Poly(lin, pp).degree() == 1
pps = sp.solve(lin, pp)[0]
Phi = sp.factor(sp.numer(sp.together(q1.subs(pp, pps))))
print("   eliminating pp: pp =", str(sp.factor(pps))[:300], "...")
print("   Phi(A, W, I2) =", str(Phi)[:1200])
b1p = sp.factor(sp.together(b1.subs(pp, pps)))
print("   b1C on the plateau locus = ", str(b1p)[:500])
PhiE = sp.expand(sp.numer(sp.together(q1.subs(pp, pps))))
found = []
for Av in [F(str(1 + 0.1 * i)) for i in range(1, 40)]:
    for Iv in [F(str(-2 + 0.25 * i)) for i in range(17)]:
        poly = sp.Poly(PhiE.subs({A: Av, I2: Iv}), W)
        if poly.degree() < 1:
            continue
        for r in poly.nroots(n=30, maxsteps=400):
            if abs(sp.im(r)) < 1e-20 and abs(sp.re(r)) > 1e-6:
                Wv = sp.re(r)
                vv = {A: Av, W: Wv, I2: Iv}
                den = sp.N(sp.denom(sp.together(pps)).subs(vv))
                if abs(den) < 1e-12:
                    continue
                pv_ = sp.N(pps.subs(vv), 30)
                bb = sp.N(b1.subs({**vv, pp: pv_}), 30)
                if abs(sp.N(q1.subs({**vv, pp: pv_}))) < 1e-10 * (1 + abs(pv_)) ** 2 and abs(sp.N(q2.subs({**vv, pp: pv_}))) < 1e-10 * (1 + abs(pv_)) ** 2:
                    found.append((Av, Wv, Iv, pv_, bb))
nz = [t for t in found if abs(t[4]) > 1e-8]
print(f"   real points of the plateau locus on the grid 1 < A < 5, |I2| <= 2: {len(found)}; with b1C != 0: {len(nz)}")
for t in nz[:6]:
    print("     A, W, I2, pp, b1C =", [sp.N(z, 8) for z in t])
if nz:
    Av, Wv, Iv, pv_, bb = nz[len(nz) // 2]
    Wv = sp.nsolve(PhiE.subs({A: Av, I2: Iv}), W, Wv, prec=DPS)
    vals = {A: Av, W: Wv, I2: Iv, c03: 0}
    vals[pp] = sp.N(pps.subs(vals), DPS)
    cc = consts_at(d, vals)
    print("   plateau point: j2 =", sp.N(cc["j2"], 5), "(must vanish)")
    ok &= check("F+ plateau", 2, Av, Wv, Iv, cc, {1: pair_at(d, vals, 1)})

print("\nALL CHECKS PASS" if ok else "\nSOME CHECK FAILED")
sys.exit(0 if ok else 3)
