"""X83 referee: own check of the exceptional amplitudes B = 1, 4 (constant B, so P = L/2): Groebner bases over Q(X)
in Singular (the lane: sympy gcds in Q(X)[L]); invariance of the survivor; the profile ideal from all 13 faces."""
import sys, time
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))
import sympy as sp
from qslib import singular
t0 = time.time()
X, B, L, P, u, v, du, dv = sp.symbols("X B L P u v du dv")
faces = {k: sp.sympify(e) for k, e in (ln.split("|") for ln in (REPO / "swarm/X83/brief/vwall_faces.txt").read_text().splitlines())}
PROF = sp.symbols("hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG")
prof0 = {sp.Symbol(k): 0 for k in "hFF omF omG".split()}
def num(f): return sp.fraction(sp.cancel(f))[0]
def sp2s(f, names): return singular.poly(sp.expand(f), [str(z) for z in names])
def run(script, tag):
    r = singular.run(script, timeout=600, max_rss_gb=1.0, cores="0-7")
    print(tag, "singular ok", r.ok, "%.1f s" % r.seconds, flush=True)
    if not r.ok: print("NO ANSWER", r.reason); raise SystemExit(3)
    return r.values
for b in (1, 4):
    rows = {k: sp.expand(f.xreplace({B: b, P: L / 2, v: u / 2, dv: du / 2})) for k, f in faces.items()}
    piv = sp.diff(rows["L4_W11"], u)
    assert piv.is_Rational and piv != 0 and sp.diff(rows["L4_W11"], u, 2) == 0
    Ub = sp.cancel(-rows["L4_W11"].subs(u, 0) / piv)
    def Db(f): return sp.cancel((1 - X**2) * sp.diff(f, X) + Ub * sp.diff(f, L))
    rows = {k: sp.cancel(f.xreplace({u: Ub, du: Db(Ub)})) for k, f in rows.items()}
    qd = rows["C3"].subs(prof0)
    for k in range(3): qd = sp.cancel(Db(qd) / (1 - X**2))
    eqs = [num(rows["W30"]), num(rows["W31"]), num(rows["H33"]), num(qd)]
    scr = (singular.ring(0, ["L"], order="dp", params=("X",)) + "\nideal I = " + ", ".join(sp2s(f, (L, X)) for f in eqs)
           + ";\noption(redSB);\nideal S = std(I);\n" + singular.emit("S", "S") + "\n")
    S = run(scr, "B=%d" % b)["S"]
    print("B = %d: std over Q(X) of (W30, W31, H33, q''') = %s" % (b, S), flush=True)
    if S.strip() != "1":
        g5 = sp.sympify(S.replace("^", "**"))
        print("   factors over Q[X, L]:", sp.factor_list(g5)[1].__len__(), [sp.Poly(f, L).degree() for f, e in sp.factor_list(g5)[1]], flush=True)
        cur = g5
        for it in range(4):
            cur = sp.Poly(cur, L, domain=sp.QQ.frac_field(X)).sqf_part().as_expr()
            scr = (singular.ring(0, ["L"], order="dp", params=("X",)) + "\nideal I = " + ", ".join(sp2s(num(f), (L, X)) for f in (cur, Db(cur)))
                   + ";\noption(redSB);\nideal S = std(I);\n" + singular.emit("S", "S") + "\n")
            S2 = run(scr, "closure%d" % it)["S"]
            print("   invariant closure step %d: std(g, Dg) over Q(X) = %s" % (it, S2), flush=True)
            new = sp.sympify(S2.replace("^", "**"))
            if sp.Poly(new, L).degree() == sp.Poly(cur, L).degree(): break
            cur = new
    if b == 4:
        g = L - sp.Rational(4, 3) * X
        print("   D(L - 4X/3) restricted to L = 4X/3:", sp.simplify(Db(g).subs(L, 4 * X / 3)), flush=True)
        coeffs = []
        for k, f in rows.items():
            coeffs += [c for c in sp.Poly(num(f.subs(L, 4 * X / 3)), X).all_coeffs() if c != 0]
        scr = (singular.ring(0, [str(p) for p in PROF], order="dp") + "\nideal I = " + ", ".join(sp2s(c, PROF) for c in coeffs)
               + ";\noption(redSB);\nideal S = std(I);\n" + singular.emit("S", "S") + "\n" + singular.emit("dim", "dim(S)") + "\n")
        vals = run(scr, "profiles")
        print("   profile ideal from all 13 faces on (B, L, P) = (4, 4X/3, 2X/3):", vals["S"], "; dim", vals["dim"], flush=True)
print("time %.1f s" % (time.time() - t0))
