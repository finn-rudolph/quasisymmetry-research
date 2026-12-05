"""X83 referee: varying-amplitude branches F and G8 by Singular resultants and gcds, from the referee's own derivation.
F: original coordinates (X, L) after P is solved from F = 0; J = numerator of q'''(X) (q from C3), D J, D^2 J.
G: reduced coordinates l = L/X, s = P/X, a = 1/X^2 (G8 is affine in a); own code for the field and the tangency
   J = numerator of E(G) on the graph a = a(B, l, s), then E J, E^2 J with E = d/X.
Then R_i = Res_l(J, D^i J) (i = 1, 2) in Q[B, *], g = gcd(R_1, R_2), factorized.  Contradiction if every factor of g
that depends on the remaining variable divides the guard (B(B-1)(B-4), X(1-X^2), the pivot and the graph's a, a-1)."""
import sys, time
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))
import sympy as sp
from qslib import singular
t0 = time.time()
X, B, L, P, u, v, du, dv = sp.symbols("X B L P u v du dv")
faces = {k: sp.sympify(e) for k, e in (ln.split("|") for ln in (REPO / "swarm/X83/brief/vwall_faces.txt").read_text().splitlines())}
sol = sp.solve([faces["L4_W11"], faces["W30"]], [u, v], dict=True)[0]
U, V = sp.cancel(sol[u]), sp.cancel(sol[v])
FIELD = {X: 1 - X**2, B: B * (2 * P - L), L: U, P: V}
def Dv(f, field): return sp.cancel(sum(sp.diff(f, z) * w for z, w in field.items()))
def num(f): return sp.fraction(sp.cancel(f))[0]
N = num(faces["W31"].xreplace({u: U, v: V, du: Dv(U, FIELD), dv: Dv(V, FIELD)}))
fl = sp.factor_list(N)[1]
FF = [f for f, e in fl if sp.Poly(f, X, B, L, P).total_degree() == 2][0]
G8 = [f for f, e in fl if sp.Poly(f, X, B, L, P).total_degree() == 8][0]
mode = sys.argv[1]
if mode == "F":
    Ps = sp.solve(FF, P)[0]
    fld = {X: 1 - X**2, B: sp.cancel(FIELD[B].subs(P, Ps)), L: sp.cancel(U.subs(P, Ps))}
    q = sp.cancel(faces["C3"].subs({sp.Symbol("hFF"): 0, sp.Symbol("omF"): 0, sp.Symbol("omG"): 0}).xreplace({u: U, v: V}).subs(P, Ps))
    for k in range(3): q = sp.cancel(Dv(q, fld) / (1 - X**2))
    J = [num(q)]
    for k in range(2): J.append(num(Dv(J[-1], fld)))
    names, elim, rest = ["B", "X", "L"], "L", "X"
    guard = ["B", "B-1", "B-4", "X", "X-1", "X+1"]
else:
    l, s, a = sp.symbols("l s a")
    # G8(X, B, X l, X s) = X^8 * Gred(B, l, s, a) with a = 1/X^2
    Gx = sp.expand(G8.subs({L: X * l, P: X * s}))
    Gp = sp.Poly(Gx, X)
    deg = Gp.degree()
    Gred = sp.expand(sum(c * a**((deg - m[0]) // 2) for m, c in zip(Gp.monoms(), Gp.coeffs())))
    assert all((deg - m[0]) % 2 == 0 for m in Gp.monoms())
    assert sp.Poly(Gred, a).degree() == 1
    co = sp.factor(sp.Poly(Gred, a).coeff_monomial(a)); g0 = sp.Poly(Gred, a).coeff_monomial(1)
    print("G8 reduced: affine in a, coefficient", co, flush=True)
    # reduced field: E = d/X; E B = B(2s - l); E l = U/X^2 - l(a-1); E s = V/X^2 - s(a-1); E a = -2a(a-1)
    def red(f, d):
        g = sp.cancel(f.subs({L: X * l, P: X * s}) / X**d)
        n_, d_ = sp.fraction(g)
        out = sp.cancel(n_.subs(X, 1 / sp.sqrt(a)) / d_.subs(X, 1 / sp.sqrt(a)))
        assert not out.has(X) and not out.has(sp.sqrt(a)); return out
    Ur, Vr = red(U, 2), red(V, 2)
    F4 = {B: B * (2 * s - l), l: Ur - l * (a - 1), s: Vr - s * (a - 1), a: -2 * a * (a - 1)}
    asol = sp.cancel(-g0 / sp.Poly(Gred, a).coeff_monomial(a))
    tang = num(Dv(Gred, F4).subs(a, asol))
    fld = {k: sp.cancel(w.subs(a, asol)) for k, w in F4.items() if k != a}
    J = [tang]
    for k in range(2): J.append(num(Dv(J[-1], fld)))
    names, elim, rest = ["B", "s", "l"], "l", "s"
    guard = ["B", "B-1", "B-4"] + [str(sp.expand(f)) for f, e in sp.factor_list(co)[1]] + \
            [str(sp.expand(f)) for f, e in sp.factor_list(num(asol))[1]] + [str(sp.expand(f)) for f, e in sp.factor_list(num(asol - 1))[1]]
syms = [sp.Symbol(n) for n in names]
print(mode, "degrees of J, DJ, D^2J in", names, ":", [sp.Poly(j, *syms).degree_list() for j in J], flush=True)
scr = (singular.ring(0, names, order="dp") + "\n" + "\n".join("poly J%d = %s;" % (i, singular.poly(sp.expand(j), names)) for i, j in enumerate(J)) +
       "\npoly R1 = resultant(J0, J1, %s);\npoly R2 = resultant(J0, J2, %s);\npoly g = gcd(R1, R2);\n" % (elim, elim) +
       "ideal gd = " + ", ".join(guard) + ";\n" +
       "list fg = factorize(g);\nint i; int k; poly rem = 1; int isguard;\n" +
       "for (i = 1; i <= size(fg[1]); i++) { if (deg(fg[1][i], intvec(0,1,0)) > 0) { isguard = 0;\n" +
       "  for (k = 1; k <= size(gd); k++) { if (reduce(fg[1][i], std(gd[k])) == 0) { if (deg(gd[k]) == deg(fg[1][i])) { isguard = 1; } } }\n" +
       "  if (isguard == 0) { rem = rem * fg[1][i]; } } }\n" +
       singular.emit("degR1", "string(deg(R1, intvec(1,0,0))) + \",\" + string(deg(R1, intvec(0,1,0)))") + "\n" +
       singular.emit("degR2", "string(deg(R2, intvec(1,0,0))) + \",\" + string(deg(R2, intvec(0,1,0)))") + "\n" +
       singular.emit("gfactors", "string(size(fg[1])) + \" factors; degrees in the remaining variable: \" + string(deg(g, intvec(0,1,0)))") + "\n" +
       singular.emit("nonguard", "rem") + "\n" + singular.emit("allfactors", "fg[1]") + "\n")
r = singular.run(scr, timeout=3000, max_rss_gb=2.5, cores="0-7")
print("singular ok", r.ok, r.reason if not r.ok else "", "%.1f s" % r.seconds, "peak %.2f GB" % (r.peak_rss_kb / 2**20), flush=True)
if not r.ok: print("NO ANSWER"); raise SystemExit(3)
vals = r.values
print("deg_B, deg_%s of R1:" % rest, vals["degR1"], "; of R2:" % (), vals["degR2"], flush=True)
print("gcd(R1, R2):", vals["gfactors"], flush=True)
print("factors of the gcd:", vals["allfactors"][:1500], flush=True)
print("product of the factors that involve %s and are not guards:" % rest, vals["nonguard"], flush=True)
print("time %.1f s" % (time.time() - t0))
