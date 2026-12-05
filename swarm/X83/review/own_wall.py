"""X83 referee: own derivation of the varying-centre wall exclusion in the ORIGINAL residue coordinates (X, B, L, P),
with Groebner eliminations in Singular (the lane: reduced coordinates l = L/X, s = P/X, a = 1/X^2 and flint
resultant gcds).  Faces: swarm/X83/brief/vwall_faces.txt, checked equal to the v5 engine's (own_faces_v5.txt).
Usage: own_wall.py derive | F | G | const | exc
"""
import sys, time
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))
import sympy as sp
from qslib import singular

t0 = time.time()
X, B, L, P, u, v, du, dv, y = sp.symbols("X B L P u v du dv y")
faces = {k: sp.sympify(e) for k, e in (ln.split("|") for ln in (REPO / "swarm/X83/brief/vwall_faces.txt").read_text().splitlines())}
W, M = faces["L4_W11"], faces["W30"]
sol = sp.solve([W, M], [u, v], dict=True)[0]
U, V = sp.cancel(sol[u]), sp.cancel(sol[v])
det = sp.factor(sp.Matrix([[sp.diff(f, z) for z in (u, v)] for f in (W, M)]).det())
print("det(W11,W30 in u,v) =", det, flush=True)
FIELD = {X: 1 - X**2, B: B * (2 * P - L), L: U, P: V}

def Dfull(f, field=FIELD):
    return sp.cancel(sum(sp.diff(f, z) * w for z, w in field.items()))

def num(f):
    return sp.factor_terms(sp.fraction(sp.cancel(f))[0])

prof0 = {sp.Symbol(k): 0 for k in "hFF omF omG".split()}
C3rest = faces["C3"].subs(prof0)        # C3 = C3rest - q(X)
assert sp.expand(faces["C3"] - C3rest + sp.Symbol("hFF") + 2 * sp.Symbol("omG") * X + sp.Symbol("omF") * X**2) == 0
Wsub = {u: U, v: V, du: Dfull(U), dv: Dfull(V)}
N = sp.cancel(faces["W31"].xreplace(Wsub))
Nn = sp.fraction(N)[0]
fl = sp.factor_list(Nn)
print("W31 numerator factors:", [(sp.Poly(f, X, B, L, P).total_degree(), e, (str(f) if sp.Poly(f, X, B, L, P).total_degree() < 4 else "...")) for f, e in fl[1]], "content", fl[0], flush=True)
print("W31 denominator:", sp.factor(sp.fraction(N)[1]), flush=True)
mode = sys.argv[1]

def sing_poly(f, vars_):
    return singular.poly(sp.expand(f), [str(z) for z in vars_])

if mode == "derive":
    # compare with the lane's F and G in reduced coordinates
    l, s, H = sp.symbols("l p H")
    Flane = -B * l + B * s + B + 2 * l - 4
    for f, e in fl[1]:
        red = sp.cancel(f.subs({L: X * l, P: X * s}))
        for d in range(0, 12):
            g = sp.cancel(red / X**d)
            gg = sp.cancel(sp.fraction(g)[0].subs(X, 1 / sp.sqrt(H)) / sp.fraction(g)[1].subs(X, 1 / sp.sqrt(H)))
            if not gg.has(sp.sqrt(H)) and not gg.has(X):
                break
        print("factor deg", sp.Poly(f, X, B, L, P).total_degree(), "reduced:", ("F-ratio " + str(sp.cancel(gg / Flane))) if sp.Poly(f, P).degree() == 1 and sp.Poly(f, X, B, L, P).total_degree() == 2 else ("H-degree %s" % sp.degree(sp.fraction(sp.cancel(gg))[0], H)), flush=True)
    raise SystemExit(0)

FF = [f for f, e in fl[1] if f.has(P) and sp.Poly(f, X, B, L, P).total_degree() == 2][0]
G8 = [f for f, e in fl[1] if f.has(P) and sp.Poly(f, X, B, L, P).total_degree() > 2][0]
print("F =", FF, "; deg G8 =", sp.Poly(G8, X, B, L, P).total_degree(), flush=True)

def run_sing(script, tag, timeout=3000):
    r = singular.run(script, timeout=timeout, max_rss_gb=2.5, cores="0-7", log_path=str(REPO / f"swarm/X83/review/own_wall_{tag}.singular.log"))
    print(tag, "singular ok", r.ok, r.reason if not r.ok else "", "%.1f s" % r.seconds, "peak %.2f GB" % (r.peak_rss_kb / 2**20), flush=True)
    if not r.ok:
        print("NO ANSWER"); raise SystemExit(3)
    return r.values

if mode in ("F", "Fpar"):
    Psol = sp.solve(FF, P)[0]
    fld = {X: FIELD[X], B: sp.cancel(FIELD[B].subs(P, Psol)), L: sp.cancel(U.subs(P, Psol))}
    assert sp.cancel(Dfull(FF).subs(P, Psol)) == 0, "F not invariant"
    q = sp.cancel(C3rest.xreplace({u: U, v: V}).subs(P, Psol))
    cur = q
    for k in range(3):
        cur = sp.cancel(Dfull(cur, fld) / (1 - X**2))
    J0 = num(cur)
    J1 = num(Dfull(J0, fld)); J2 = num(Dfull(J1, fld))
    print("degrees (X,L,B):", [sp.Poly(j, X, L, B).degree_list() for j in (J0, J1, J2)], flush=True)
    guard = X * (1 - X**2) * B * (B - 1) * (B - 4)
    if mode == "Fpar":
        vs = ["X", "L"]
        script = (singular.ring(0, vs, order="dp", params=("B",)) + "\n" +
                  "ideal I = " + ", ".join(sing_poly(f, sp.symbols("X L B")) for f in (J0, J1, J2)) + ";" +
                  "\noption(redSB);\nideal S = std(I);\n" + singular.emit("S", "S") + "\n" + singular.emit("dimS", "dim(S)") + "\n")
        vals = run_sing(script, "Fpar")
        print("F chart over Q(B), no guard inverted: std(J, DJ, D^2J) =", vals["S"][:300], "dim", vals["dimS"], flush=True)
        print("time %.1f s" % (time.time() - t0)); raise SystemExit(0)
    vs = ["X", "L", "y", "B"]
    script = (singular.ring(0, vs, order="(dp(3),dp(1))") + "\n" +
              "ideal I = " + ", ".join(sing_poly(f, sp.symbols("X L y B")) for f in (J0, J1, J2, y * guard - 1)) + ";" +
              "\noption(redSB);\nideal E = eliminate(I, X*L*y);\n" + singular.emit("E", "E") + "\n")
    vals = run_sing(script, "F")
    print("F chart: elimination ideal in Q[B] (after inverting X(1-X^2)B(B-1)(B-4)):", vals["E"][:400], flush=True)
elif mode == "G":
    # G8 = 0, and its derivatives (the lane: G, EG, E^2G, E^3G)
    G0 = G8
    G1 = num(Dfull(G0)); G2 = num(Dfull(G1)); G3 = num(Dfull(G2))
    print("degrees (X,L,P,B):", [sp.Poly(j, X, L, P, B).degree_list() for j in (G0, G1, G2, G3)], flush=True)
    guard = X * (1 - X**2) * B * (B - 1) * (B - 4)
    vs = ["X", "L", "P", "y"]
    script = (singular.ring(0, vs, order="dp", params=("B",)) + "\n" +
              "ideal I = " + ", ".join(sing_poly(f, sp.symbols("X L P y B")) for f in (G0, G1, G2, G3, y * guard - 1)) + ";" +
              "\noption(redSB);\nideal S = std(I);\n" + singular.emit("S", "S") + "\n")
    vals = run_sing(script, "G", timeout=5400)
    print("G branch over Q(B): std =", vals["S"][:400], flush=True)
elif mode == "const":
    fld = {X: FIELD[X], L: sp.cancel(U.subs(P, L / 2))}
    g = num((2 * V - U).subs(P, L / 2))
    g1 = num(Dfull(g, fld))
    Nc = num(N.subs(P, L / 2))
    guard = X * (1 - X**2) * B * (B - 1) * (B - 4)
    vs = ["L", "y", "B", "X"]
    script = (singular.ring(0, vs, order="(dp(2),dp(2))") + "\n" +
              "ideal I = " + ", ".join(sing_poly(f, sp.symbols("L y B X")) for f in (g, g1, Nc, y * guard - 1)) + ";" +
              "\noption(redSB);\nideal E = eliminate(I, L*y);\n" +
              "int i; poly c = 0; matrix Cf;\nfor (i = 1; i <= size(E); i++) { Cf = coef(E[i], X); int j; for (j = 1; j <= ncols(Cf); j++) { c = gcd(c, Cf[2, j]); } kill j; }\n" +
              singular.emit("content", "factorize(c)") + "\n" + singular.emit("nE", "size(E)") + "\n")
    vals = run_sing(script, "const")
    print("constant amplitude: elimination ideal in Q[B,X] has", vals["nE"], "generators; gcd of all X-coefficients factorizes as", vals["content"], flush=True)
print("time %.1f s" % (time.time() - t0))
