"""Brief writer's first test for X83, step 2: the residue system of the varying-centre square-root wall.

Reads vwall_faces.txt. Solves the W (L4_W11) and M (W30) faces for u = dL, v = dP (as C8 does at X = 1), builds the
residue vector field on (X, B, L, P) with dX = 1 - X^2, dB = B(2P - L), and substitutes into the other 11 faces.
Then, at the given profiles (random rationals by seed, or 'sym' to keep them as parameters of the coefficient field),
decides in Singular whether the face ideal, saturated by B * det * (1 - X^2), meets Q[X] (or Q(profiles)[X])
nontrivially. A nonzero element forces X algebraic over the constants, hence constant: contradiction with a varying
centre. Usage: vwall_invariant.py SEED [--deriv k] [--rows C3,W31,...]
"""
import sys, time, random, argparse
from pathlib import Path
import sympy as sp
from qslib import singular

ap = argparse.ArgumentParser()
ap.add_argument("seed")
ap.add_argument("--deriv", type=int, default=0)
ap.add_argument("--rows", default="")
ap.add_argument("--timeout", type=float, default=1200)
ap.add_argument("--char", type=int, default=0)
ap.add_argument("--log", default="swarm/X83/brief/vwall_singular.log")
a = ap.parse_args()
t0 = time.time()
X, L, u, du, P, v, dv, B = sp.symbols("X L u du P v dv B")
faces = {}
for line in Path("swarm/X83/brief/vwall_faces.txt").read_text().splitlines():
    k, e = line.split("|")
    faces[k] = sp.sympify(e)
W, M = faces["L4_W11"], faces["W30"]
for nm, f in (("W", W), ("M", M)):
    assert not f.has(du, dv) and sp.Poly(f, u, v).total_degree() <= 1, nm
J = sp.Matrix([[sp.diff(W, u), sp.diff(W, v)], [sp.diff(M, u), sp.diff(M, v)]])
det = sp.factor(J.det())
print("det in (u,v):", det, flush=True)
sol = sp.solve([W, M], [u, v], dict=True)[0]
fu, fv = sp.together(sol[u]), sp.together(sol[v])
dX, dB = 1 - X**2, B * (2 * P - L)


def V(f):
    return sp.together(sp.diff(f, X) * dX + sp.diff(f, B) * dB + sp.diff(f, L) * fu + sp.diff(f, P) * fv)


Vfu, Vfv = V(fu), V(fv)
PROFS = sorted({str(s) for f in faces.values() for s in f.free_symbols} - {"X", "B", "L", "P", "u", "v", "du", "dv"})
print("profiles present:", PROFS, flush=True)
if a.seed == "sym":
    pv = {}
else:
    rnd = random.Random(int(a.seed))
    pv = {sp.Symbol(p): sp.Rational(rnd.randint(-30, 30), rnd.randint(1, 7)) for p in PROFS}
    print("profile values:", {str(k): str(w) for k, w in pv.items()}, flush=True)
rows = [k for k in faces if k not in ("L4_W11", "W30")]
if a.rows:
    rows = a.rows.split(",")
eqs = []
for k in rows:
    f = faces[k].subs({du: Vfu, dv: Vfv}, simultaneous=True).subs({u: fu, v: fv}, simultaneous=True)
    f = f.subs(pv)
    num = sp.factor_terms(sp.numer(sp.together(f)))
    num = sp.expand(num)
    if num == 0:
        print(k, "vanishes identically after substitution", flush=True)
        continue
    fl = sp.factor_list(num)
    keep = sp.prod([g**e for g, e in fl[1] if g.has(L) or g.has(P) or g.has(B)])
    print(k, "numerator: total degree", sp.Poly(keep, X, B, L, P).total_degree(), "dropped factors",
          [str(g) for g, e in fl[1] if not (g.has(L) or g.has(P) or g.has(B))], flush=True)
    eqs.append(sp.expand(keep))
for it in range(a.deriv):
    new = []
    for f in eqs[-len(rows):] if it else eqs:
        g = sp.numer(sp.together(V(f)))
        new.append(sp.expand(g))
    eqs += new
    print("added", len(new), "derivatives", flush=True)
detnum = sp.numer(sp.together(det))
guard = sp.expand(B * detnum * (1 - X**2))
params = [] if a.seed != "sym" else PROFS
vars_ = ["Zg", "B", "L", "P", "X"]
allv = vars_ + params
Zg = sp.Symbol("Zg")
script = "\n".join([
    singular.ring(a.char, vars_, order="dp", params=params),
    singular.ideal(eqs + [sp.expand(Zg * guard - 1)], allv, char=a.char or None, name="I"),
    "ideal S = eliminate(I, Zg);",
    "ideal E = eliminate(S, B*L*P);",
    "ideal SS = std(S);",
    singular.emit("dimS", "dim(SS)"),
    singular.emit("E", "E"),
    singular.emit("SS", "SS"),
])
run = singular.run(script, timeout=a.timeout, max_rss_gb=2.5, log_path=a.log)
print(run.summary(), flush=True)
if not run.ok:
    print("NO ANSWER:", run.reason)
    sys.exit(3)
print("dim of saturated ideal (Krull, in B,L,P,X over the coefficient field):", run.values["dimS"])
print("elimination ideal in X:", run.values["E"][:3000])
print("saturated basis (first 3000 chars):", run.values["SS"][:3000])
print("time %.1f s" % (time.time() - t0))
print("EXIT 0")
