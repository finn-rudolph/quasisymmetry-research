"""Brief writer X83 (second): the varying-centre wall at the exceptional amplitudes B = 1, 4 (det of W, M in (u, v)
vanishes there). B constant gives D0 B = 0, so P = L/2, v = u/2, dv = du/2. Unknowns X (varying, D0 X = 1 - X^2), L,
u = D0 L, du, ddu as jet variables; profiles eliminated through q (from H32 or C3) and q''' = 0 as in vwall_branch.py,
plus H43. Prints the u-coefficients of W, M and the resulting constraints; then Singular (char --char) decides the
ideal of all faces (low/mid profiles through q, r) with total-derivative prolongations, saturated by (1 - X^2).
Usage: vwall_exc.py --B 1|4 [--char 32003] [--prolong k]
"""
import sys, time, argparse
from pathlib import Path
import sympy as sp
from qslib import singular

ap = argparse.ArgumentParser()
ap.add_argument("--B", type=int, required=True)
ap.add_argument("--char", type=int, default=32003)
ap.add_argument("--prolong", type=int, default=3)
ap.add_argument("--timeout", type=float, default=1200)
ap.add_argument("--direct", action="store_true", help="profiles as D0-constant ring variables (no q, r jets); adds H40")
a = ap.parse_args()
t0 = time.time()
here = Path(__file__).resolve().parent
X, L, u, du, P, v, dv, B = sp.symbols("X L u du P v dv B")
J = sp.symbols("u0:8")          # jets of L: J[0] = u = D0 L, J[1] = D0 u, ...
pn = "hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG".split()
pr = {n: sp.Symbol(n) for n in pn}
faces = {}
for line in (here / "vwall_faces.txt").read_text().splitlines():
    k, e = line.split("|")
    faces[k] = sp.sympify(e, locals={**pr, "X": X, "B": B, "L": L, "P": P})
Q = sp.symbols("q0:4")          # q and its X-derivatives (constants: omF = q2/2, ...)
low = {pr["hFF"]: Q[0] - X * Q[1] + X**2 * Q[2] / 2, pr["omF"]: Q[2] / 2, pr["omG"]: (Q[1] - X * Q[2]) / 2}
Rr = sp.symbols("r0:5")
mid = {pr["hFFF"]: Rr[0] - 6 * pr["lFG"] * X - 3 * (pr["lFF"] + pr["lGG"]) * X**2 - 2 * pr["lFG"] * X**3}
sub = {B: a.B, P: L / 2, v: J[0] / 2, dv: J[1] / 2, u: J[0], du: J[1]}


def D0(f):
    """total derivative: D0 X = 1 - X^2, D0 L = u0, D0 u_i = u_{i+1}; q_i: D0 q_i = (1 - X^2) q_{i+1}, q3 = 0;
    r_i: D0 r_i = (1 - X^2) r_{i+1}"""
    out = sp.diff(f, X) * (1 - X**2) + sp.diff(f, L) * J[0]
    for i in range(len(J) - 1):
        out += sp.diff(f, J[i]) * J[i + 1]
    for i in range(3):
        out += sp.diff(f, Q[i]) * (1 - X**2) * (Q[i + 1] if i + 1 < 3 else 0)
    for i in range(4):
        out += sp.diff(f, Rr[i]) * (1 - X**2) * Rr[i + 1]
    return sp.expand(out)


eqs = []
rows = ["L4_W11", "W30", "W31", "C3", "H31", "H32", "H33", "H43", "H44", "H30", "H41", "H42"]
if a.direct:       # profiles stay ring variables, constants of D0 (sp.diff by X, L, u_i only); H40 added
    rows.append("H40")
for k in rows:
    if a.direct:
        g = sp.expand(faces[k].subs(sub, simultaneous=True))
    else:
        g = sp.expand(faces[k].subs(mid).subs(low).subs(sub, simultaneous=True))
        left = {str(s) for s in g.free_symbols} & set(pn)
        assert not left, (k, left)
    eqs.append(g)
    print(k, ": free symbols", sorted(map(str, g.free_symbols)), flush=True)
if not a.direct:   # r-condition r' - X r'' + (X^2 - 1) r'''/2 = 0 in terms of X-derivatives r1, r2, r3
    eqs.append(sp.expand(Rr[1] - X * Rr[2] + (X**2 - 1) * Rr[3] / 2))
base = list(eqs)
cur = list(eqs)
for it in range(a.prolong):
    cur = [D0(f) for f in cur]
    eqs += cur
used = sorted({str(s) for f in eqs for s in f.free_symbols}, key=str)
print("variables:", used, flush=True)
vars_ = ["Zg"] + [s for s in used if s not in ("X",)] + ["X"]
syms = {s: sp.Symbol(s) for s in vars_}
script = "\n".join([
    singular.ring(a.char, vars_, order="dp"),
    singular.ideal(eqs + [sp.expand(sp.Symbol("Zg") * (1 - X**2) - 1)], vars_, char=a.char or None, name="I"),
    "ideal S = std(eliminate(I, Zg));",
    singular.emit("dimS", "dim(S)"),
    "ideal EX = eliminate(S, " + "*".join(v for v in vars_ if v != "X") + ");",
    singular.emit("EX", "EX"),
    'LIB "primdec.lib";',
    "list C = minAssGTZ(S); string rep = \"\"; int i; ideal G;",
    "for (i = 1; i <= size(C); i++) { G = std(C[i]); rep = rep + \"component \" + string(i) + \": dim \" + string(dim(G) - 1) + \": \" + string(G)[1, 1500] + newline; }",
    singular.emit("comps", "rep"),
])
run = singular.run(script, timeout=a.timeout, max_rss_gb=2.5)
print(run.summary(), flush=True)
if not run.ok:
    print("NO ANSWER:", run.reason)
    sys.exit(3)
d = int(run.values["dimS"])
print("B =", a.B, "| prolongations", a.prolong, "| char", a.char, "| Krull dim with Zg:", d,
      "-> UNIT" if d < 0 else "")
print("elimination ideal in X (nonzero: X algebraic over the constants, contradiction with X varying):",
      run.values["EX"][:800])
print(run.values["comps"])
print("time %.1f s" % (time.time() - t0))
print("EXIT 0")
