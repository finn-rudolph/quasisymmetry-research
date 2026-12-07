"""M154 second derivation, step 6: the first transverse order at the two B = 4 survivors, from the chart equations.

Actual valuation ring, D-regular prime, T^2 = t, Z = T z.  Survivor: l = r x + n (r = 4/3 or 4), Z = A + v (A = +-2),
profiles on the stratum (free: omG, lGG, mGGG).  n_i = D^i n, v_i = D^i v, mu = min(nu(T), nu(n), nu(v)) > 0.
Modulo valuation >= 2 mu:  D x = -x^2 + b A T,  D T = -(r x/2) T,  D^j x = g_j(x) + b A e_j(x) T with
g_{j+1} = -x^2 g_j',  e_{j+1} = g_j' - x^2 e_j' - (r x/2) e_j,  so  l_j = r g_j + n_j + r b A e_j T,  Z_0 = A + v_0,
Z_j = v_j (j >= 1).
Each chart equation (times c^Nc d^Nd) is  T^m (c_k0 + T c_(k0+1) + T^2 c_(k0+2) + ...) = 0  with c_k polynomials in
x, l_j, Z_j, b, profiles (own engine).  Linear forms (valid mod 2 mu), coefficients polynomial in the actual x:
  second order (10 equations):  lin(c_k0) + T c_(k0+1)(base)                      [c_k0(base) = 0 is checked]
  combinations whose c_k0 cancel identically (T^2 R2 - R1 and the two odd polarizations of R3..R7):
                                lin(sum lam c_(k0+1)) + T (sum lam c_(k0+2))(base) [sum lam c_(k0+1)(base) = 0 checked]
and their D-derivatives (D acts on the forms by -x^2 d/dx, T -> -(r x/2) T, n_i -> n_(i+1), v_i -> v_(i+1)).
Columns n0, n1, n2, v0, v1, v2, v3, T.  Full column rank 8 for every value of the free profiles <=> contradiction
with the definition of mu.  Uniformity: 7 rows R with a nonzero 7x7 minor in the non-T columns (a polynomial in X);
rank < 8 at a profile point iff det(R + row i) = 0 in C[X] for every other row i; the X-coefficients of these
determinants generate an ideal in Q[omG, lGG, mGGG]; Singular: is it (1)?
"""
import sys, itertools, time
from pathlib import Path
import sympy as sp
from sympy.polys.matrices import DomainMatrix
sys.path.insert(0, str(Path("swarm/M154/lane/second").resolve()))
sys.path.insert(0, str(Path(".").resolve()))
from chart_engine import build, evaluate, equations, pstr, NAMES
from qslib import singular

t0 = time.time()
Nlay = 5
eng, val = build(Nlay)
S = {n: sp.Symbol(n) for n in NAMES}
X, T = sp.symbols("X T")
b = S["b"]
omG, lGG, mGGG = S["omG"], S["lGG"], S["mGGG"]
nj = sp.symbols("n0:9"); vj = sp.symbols("v0:9")
layers = {}
for name, monos in equations().items():
    s, Nc, Nd = evaluate(eng, val, monos)
    cs = [sp.sympify(pstr(p), locals=S).subs(S["h"], 0) for p in s.c]
    k0 = next(i for i, c in enumerate(cs) if sp.expand(c) != 0)
    layers[name] = [sp.expand(c) for c in cs[k0:k0 + 3]]
    assert len(layers[name]) == 3
print("layers built %.1f s" % (time.time() - t0), flush=True)
for a_, b_ in (("R1_W12", "R2_W21"), ("R4_H13", "R6_H31"), ("R3_H04", "R7_H40")):
    assert sp.expand(layers[a_][0] - layers[b_][0]) == 0
print("lowest layers of (R1, T^2 R2), (T^2 R4, T^6 R6), (R3, T^8 R7) are identical raw polynomials")
COMB = {"W31c": {"R2_W21": 1, "R1_W12": -1},
        "H41c": {"R3_H04": -4, "R4_H13": -2, "R6_H31": 2, "R7_H40": 4},
        "H43c": {"R3_H04": -4, "R4_H13": 2, "R6_H31": -2, "R7_H40": 4}}
for cname, lam in COMB.items():
    assert sp.expand(sum(w * layers[k][0] for k, w in lam.items())) == 0, cname

STRATA = {
    "L=4X/3": (sp.Rational(4, 3), dict(hFF=0, omF=0, hFFF=0, lFF=0, lFG=0, hFFFF=0, mFFF=0, mFFG=0, mFGG=0)),
    "L=4X": (sp.Integer(4), dict(hFF=0, omF=-8, hFFF=0, lFF=-12, lFG=4 * omG, hFFFF=0, mFFF=-36, mFFG=22 * omG,
                                 mFGG=8 * lGG)),
}
cols = (*nj[:3], *vj[:4], T)
raw_vars = [S[f"l{j}"] for j in range(9)] + [S[f"Z{j}"] for j in range(9)]


def run(tag, r, prof, A):
    base = {S["x"]: X}
    var = {}
    g, e = X, sp.Integer(0)
    for j in range(9):
        base[S[f"l{j}"]] = sp.expand(r * g)
        var[S[f"l{j}"]] = nj[j] + r * b * A * e * T
        g, e = sp.expand(-X**2 * sp.diff(g, X)), sp.expand(sp.diff(g, X) - X**2 * sp.diff(e, X) - r * X * e / 2)
        base[S[f"Z{j}"]] = A if j == 0 else 0
        var[S[f"Z{j}"]] = vj[j]
    psub = {S[k]: w for k, w in prof.items()}

    def at_base(c):
        return sp.expand(c.xreplace(psub).xreplace(base))

    def lin(c):
        c = c.xreplace(psub)
        return sp.expand(sum(sp.diff(c, y).xreplace(base) * var[y] for y in raw_vars if c.has(y)))

    def linD(f):
        return sp.expand(-X**2 * sp.diff(f, X) - r * X * T / 2 * sp.diff(f, T)
                         + sum(sp.diff(f, z) * w for jets in (nj, vj) for z, w in zip(jets, jets[1:])))
    forms = {}
    for name, (c0, c1, c2) in layers.items():
        assert at_base(c0) == 0, (tag, A, name, "face does not vanish on the stratum")
        forms[(name, 0)] = sp.expand(lin(c0) + T * at_base(c1))
    for cname, lam in COMB.items():
        c1 = sum(w * layers[k][1] for k, w in lam.items())
        c2 = sum(w * layers[k][2] for k, w in lam.items())
        assert at_base(c1) == 0, (tag, A, cname, "third-order face does not vanish on the stratum")
        forms[(cname, 0)] = sp.expand(lin(c1) + T * at_base(c2))
    for (name, o) in list(forms):
        forms[(name, 1)] = linD(forms[(name, 0)])
    keep = {k: f for k, f in forms.items() if not any(f.has(z) for z in (*nj[3:], *vj[4:]))}
    tags = sorted(keep)
    for k in tags:
        f = keep[k]
        assert sp.expand(f - sum(sp.diff(f, c) * c for c in cols)) == 0, (k, "not linear")
        tc = sp.diff(f, T)
        assert sp.expand(tc - b * tc.subs(b, 1)) == 0, (k, "T column not proportional to beta")
    M = sp.Matrix([[sp.expand(sp.diff(keep[k], c).subs(b, 1)) for c in cols] for k in tags])
    free = set().union(*[e_.free_symbols for e_ in M]) - {X}
    free7 = set().union(*[e_.free_symbols for e_ in M[:, :7]]) - {X}
    print(f"{tag} A={A}: {len(tags)} linear forms in the 8 columns: {[k[0] + ('' if k[1] == 0 else '^D') for k in tags]}")
    print(f"   symbols besides X: all columns {sorted(map(str, free))}; non-T columns {sorted(map(str, free7))}")
    Path(f"swarm/M154/lane/second/transverse_{'a' if r != 4 else 'b'}_{A}.txt").write_text(
        "\n".join(f"{k}|{[str(x_) for x_ in M.row(i)]}" for i, k in enumerate(tags)) + "\n")
    # rank of the non-T columns over Q(X)
    K7 = sp.QQ.frac_field(X)
    if free7:
        print("   non-T columns are NOT profile-free; uniform test not run"); return
    D7 = DomainMatrix([[K7.from_sympy(e_) for e_ in M[i, :7]] for i in range(M.rows)], (M.rows, 7), K7)
    print("   rank of the 7 non-T columns over Q(X):", D7.rank())
    # choose 7 rows with nonzero 7x7 minor (greedy)
    R = []
    for i in range(M.rows):
        trial = R + [i]
        Dt = DomainMatrix([[K7.from_sympy(e_) for e_ in M[k, :7]] for k in trial], (len(trial), 7), K7)
        if Dt.rank() == len(trial):
            R = trial
        if len(R) == 7:
            break
    m7 = sp.factor(M.extract(R, list(range(7))).det())
    print("   rows R:", [tags[i] for i in R], "; 7x7 minor of the non-T columns:", m7)
    KP = sp.QQ[X, omG, lGG, mGGG]
    conds = []
    for i in range(M.rows):
        if i in R:
            continue
        Dm = DomainMatrix([[KP.from_sympy(e_) for e_ in M.row(k)] for k in R + [i]], (8, 8), KP)
        d = KP.to_sympy(Dm.det())
        if d != 0:
            conds += [c for c in sp.Poly(d, X).all_coeffs() if c != 0]
    print("   8x8 minors det(R + row i): X-coefficients collected:", len(conds))
    nonconst = [c for c in conds if c.free_symbols]
    const = [c for c in conds if not c.free_symbols]
    print("   among them nonzero constants (a nonzero constant already gives the unit ideal):", len(const))
    script = singular.ring(0, ["omG", "lGG", "mGGG"]) + "\n" + singular.ideal(conds, name="Iq") + "\nideal G = std(Iq);\n" + singular.emit("std", "G")
    res = singular.run(script, timeout=600, max_rss_gb=0.9, log_path=f"swarm/M154/lane/second/sing_transverse_{'a' if r != 4 else 'b'}_{A}.txt")
    print("   Singular ok:", res.ok, "; Groebner basis of the conditions for rank < 8 in Q[omG, lGG, mGGG]:", res.values["std"] if res.ok else res.reason, flush=True)


for tag, (r, prof) in STRATA.items():
    for A in (2, -2):
        run(tag, r, prof, A)
print("time %.1f s" % (time.time() - t0))
