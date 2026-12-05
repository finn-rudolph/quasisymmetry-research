"""Brief writer X83 (second), first test: the varying-centre square-root wall at h_F = 1, profiles ELIMINATED,
branch by branch of N = W31 (python-flint for the derivation, Singular for the ideal).

Setting (X78 REVIEW, addendum 2026-12-04 (second), open question 1): residue unknowns X, B = Z^2, L, P with
D0 X = 1 - X^2 (h_F = 1, X varying), D0 B = B(2P - L); the 13 wall faces (vwall_faces.txt, from vwall_faces.py).
W, M are linear in u = D0 L, v = D0 P with det -B(B-1)(B-4)/... ; off B = 0, 1, 4 they give the residue field V.
N = W31 then factors as (B - 1) * F * G8 with F = BL - BP - BX - 2L + 4X (V-invariant) and G8 of degree 8
(vwall_N.out). The profiles are D0-constants, so along the trajectory they enter as polynomials in X:
  q(X) = omF X^2 + 2 omG X + hFF (faces C3, H31, H32, H43, H44 and products in H30, H42), q''' = 0;
  r(X) = hFFF + 6 lFG X + 3(lFF + lGG) X^2 + 2 lFG X^3 (faces H30, H41, H42), r' - X r'' + (X^2 - 1) r'''/2 = 0.
H32 = H32_0 + q/2 gives q as a function on the state; H42 = H42_0 + r/2 + (q-terms) gives r. The remaining faces
and the two jet conditions are then profile-free. H40 (the only face with hFFFF, mXXX) is not used.
Rational functions are numerator / delta^k with delta = det (1 - X^2); d/dX = V/(1 - X^2).
Usage: vwall_branch.py --branch F|G8|none --eqs Q3,H43,H30,H41,R3,C3,H31,H44 [--char 32003] [--prolong k]
A unit ideal (saturated by B(B-1)(B-4)(1-X^2)) means: no residue point of that branch at ANY complex profile.
"""
import sys, time, argparse
from pathlib import Path
import sympy as sp
import flint
from qslib import singular

ap = argparse.ArgumentParser()
ap.add_argument("--branch", default="F")
ap.add_argument("--eqs", default="Q3,H43,H30,H41,R3,C3,H31,H44")
ap.add_argument("--char", type=int, default=32003)
ap.add_argument("--prolong", type=int, default=0, help="V-derivatives of the branch factor added (G8 branch)")
ap.add_argument("--timeout", type=float, default=1800)
ap.add_argument("--log", default="")
ap.add_argument("--slice", type=int, default=0, help="X0 != 0: test the fibre over X = X0 (see below)")
ap.add_argument("--inv", type=int, default=0, help="rounds S <- sat(S + Vt(S)) in Singular (invariant part)")
ap.add_argument("--decompose", action="store_true", help="minimal associated primes, X-variation and V-tangency of each")
a = ap.parse_args()
t0 = time.time()
here = Path(__file__).resolve().parent
names = ["X", "B", "L", "P"]
ctx = flint.fmpq_mpoly_ctx.get(tuple(names), "degrevlex")
Xf, Bf, Lf, Pf = ctx.gens()
X, B, L, P, u, v, du, dv = sp.symbols("X B L P u v du dv")
Q0, Q1, Q2, R0 = sp.symbols("Q0 Q1 Q2 R0")
pn = "hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG".split()
pr = {n: sp.Symbol(n) for n in pn}
faces = {}
for line in (here / "vwall_faces.txt").read_text().splitlines():
    k, e = line.split("|")
    faces[k] = sp.sympify(e, locals={**pr, "X": X, "B": B, "L": L, "P": P})


def to_flint(e):
    """sympy polynomial in X, B, L, P -> fmpq_mpoly"""
    p = sp.Poly(sp.expand(e), X, B, L, P)
    out = ctx.from_dict({tuple(m): flint.fmpq(int(sp.Rational(c).p), int(sp.Rational(c).q)) for m, c in p.terms()})
    return out


# W, M linear in u, v
W, M = faces["L4_W11"], faces["W30"]
for f in (W, M):
    assert sp.Poly(f, u, v).total_degree() == 1 and not f.has(du, dv)
a1, b1, c1 = [to_flint(sp.expand(x)) for x in (sp.diff(W, u), sp.diff(W, v), W.subs({u: 0, v: 0}))]
a2, b2, c2 = [to_flint(sp.expand(x)) for x in (sp.diff(M, u), sp.diff(M, v), M.subs({u: 0, v: 0}))]
det = a1 * b2 - a2 * b1
Nu = b1 * c2 - b2 * c1          # u = Nu / det
Nv = a2 * c1 - a1 * c2          # v = Nv / det
print("det =", det.factor(), flush=True)
one_m_x2 = 1 - Xf**2
delta = det * one_m_x2


def Vt(n):
    """det * V (polynomial derivation)"""
    return (det * one_m_x2 * n.derivative("X") + det * Bf * (2 * Pf - Lf) * n.derivative("B")
            + Nu * n.derivative("L") + Nv * n.derivative("P"))


Vt_delta = Vt(delta)


class R:
    """num / delta^k"""
    def __init__(s, n, k=0):
        s.n, s.k = n, k

    def __add__(s, o):
        o = o if isinstance(o, R) else R(ctx.from_dict({}) + o)
        k = max(s.k, o.k)
        return R(s.n * delta**(k - s.k) + o.n * delta**(k - o.k), k)

    __radd__ = __add__

    def __mul__(s, o):
        o = o if isinstance(o, R) else R(ctx.from_dict({}) + o)
        return R(s.n * o.n, s.k + o.k)

    __rmul__ = __mul__

    def __neg__(s):
        return R(-s.n, s.k)

    def __sub__(s, o):
        return s + (-o)

    def V(s):          # V = (1 - X^2) Vt / delta
        return R(one_m_x2 * (delta * Vt(s.n) - s.k * s.n * Vt_delta), s.k + 2)

    def DX(s):         # d/dX = Vt / delta
        return R(delta * Vt(s.n) - s.k * s.n * Vt_delta, s.k + 2)


def poly_R(n):
    return R(n, 0)


uR = R(Nu * one_m_x2, 1)       # Nu/det = Nu (1 - X^2)/delta
vR = R(Nv * one_m_x2, 1)
duR, dvR = uR.V(), vR.V()
low = {pr["hFF"]: Q0 - X * Q1 + X**2 * Q2 / 2, pr["omF"]: Q2 / 2, pr["omG"]: (Q1 - X * Q2) / 2}
mid = {pr["hFFF"]: R0 - 6 * pr["lFG"] * X - 3 * (pr["lFF"] + pr["lGG"]) * X**2 - 2 * pr["lFG"] * X**3}


def face_R(expr, extra):
    """substitute u, v, du, dv and the given R-values of symbols (Q0, Q1, Q2, R0) into a sympy polynomial"""
    gens = [u, v, du, dv] + list(extra.keys())
    vals = [uR, vR, duR, dvR] + list(extra.values())
    p = sp.Poly(sp.expand(expr), *gens)
    tot = R(ctx.from_dict({}), 0)
    for mon, c in p.terms():
        term = R(to_flint(c), 0)
        for g, e in zip(vals, mon):
            for _ in range(e):
                term = term * g
        tot = tot + term
    return tot


G = {}
for k, f in faces.items():
    if k in ("L4_W11", "W30", "H40"):
        continue
    g = sp.expand(f.subs(mid).subs(low))
    left = {str(s) for s in g.free_symbols} & set(pn)
    assert not left, (k, left)
    G[k] = g
assert sp.expand(sp.diff(G["H32"], Q0)) == sp.Rational(1, 2) and not G["H32"].has(Q1, Q2, R0)
assert sp.expand(sp.diff(G["H42"], R0)) == sp.Rational(1, 2)
assert not any(G[k].has(R0) for k in ("C3", "H31", "H32", "H43", "H44", "H33", "W31"))
# q and its X-jets
Qx = face_R(-2 * G["H32"].subs(Q0, 0), {})
Qd1 = Qx.DX()
Qd2 = Qd1.DX()
qs = {Q0: Qx, Q1: Qd1, Q2: Qd2}
print("q: num degree", Qx.n.total_degree(), "| q': ", Qd1.n.total_degree(), "| q'':", Qd2.n.total_degree(),
      " (%.1f s)" % (time.time() - t0), flush=True)
# r and its X-jets
Rx = face_R(-2 * G["H42"].subs(R0, 0), qs)
print("r: num degree", Rx.n.total_degree(), " (%.1f s)" % (time.time() - t0), flush=True)
cand = {}
cand["N"] = lambda: face_R(G["W31"], {})
cand["Q3"] = lambda: Qd2.DX()
for k in ("H43", "H30", "H41", "C3", "H31", "H44", "H33"):
    cand[k] = (lambda k=k: face_R(G[k], {**qs, R0: Rx}))


def R3():
    r1 = Rx.DX(); r2 = r1.DX(); r3 = r2.DX()
    x2m1 = R(Xf**2 - 1, 0)
    return r1 - R(Xf, 0) * r2 + x2m1 * r3 * R(ctx.from_dict({}) + flint.fmpq(1, 2), 0)


cand["R3"] = R3
guardf = Bf * (Bf - 1) * (Bf - 4) * one_m_x2


def strip(n):
    """remove guard factors (B, B-1, B-4, 1 +- X) and constants from a numerator"""
    c, fac = n.factor()
    keep = ctx.from_dict({}) + 1
    dropped = []
    for f, e in fac:
        if _divides(f, guardf):
            dropped.append(str(f))
            continue
        keep = keep * f**e
    return keep, dropped


def _divides(f, g):
    q, r = divmod(g, f)
    return r == 0


eqs = []
for name in a.eqs.split(","):
    val = cand[name]()
    n = val.n
    if n == 0:
        print(name, ": vanishes identically", flush=True)
        continue
    try:
        n2, dropped = strip(n)
    except Exception as ex:      # factorization too costly: keep as is
        n2, dropped = n, ["(not factored: %s)" % ex]
    print(name, ": numerator degree", n.total_degree(), "terms", len(n.to_dict()), "-> after guard factors removed: degree",
          n2.total_degree(), "dropped", dropped, " (%.1f s)" % (time.time() - t0), flush=True)
    eqs.append(n2)
# the branch of N
Nn = cand["N"]().n
c, fac = Nn.factor()
print("N factors:", [(f.total_degree(), e) for f, e in fac], flush=True)
Ff = Bf * Lf - Bf * Pf - Bf * Xf - 2 * Lf + 4 * Xf
G8 = [f for f, e in fac if f.total_degree() == 8]
assert any(f == Ff or f == -Ff for f, e in fac), "linear factor not found"
if a.branch == "F":
    branch = [Ff]
elif a.branch == "G8":
    branch = [G8[0]]
    cur = G8[0]
    for _ in range(a.prolong):
        cur = Vt(cur)
        branch.append(cur)
else:
    branch = []
print("branch", a.branch, ": generators of degrees", [b.total_degree() for b in branch], flush=True)


def to_sing(p):
    terms = []
    for mon, cf in p.to_dict().items():
        m = "*".join(f"{nm}^{e}" for nm, e in zip(names, mon) if e)
        cs = str(cf)
        terms.append(f"({cs})" + (f"*{m}" if m else ""))
    return "+".join(terms) if terms else "0"


gens = [to_sing(p) for p in eqs + branch]
gs = to_sing(guardf)
if a.slice:
    # The generators and `a.inv` rounds of V-derivatives of them (no Groebner basis in between), then X = X0 for a
    # random X0: a component on which X varies has points over a generic X0, and on an invariant one all these vanish.
    sl = "\n".join([
        f"ring r = {a.char}, (Zg, B, L, P, X), dp;",
        f"poly dt = {to_sing(det)}; poly nu = {to_sing(Nu)}; poly nv = {to_sing(Nv)};",
        "proc Vt(poly f) { return(dt*(1-X^2)*diff(f,X) + dt*B*(2*P-L)*diff(f,B) + nu*diff(f,L) + nv*diff(f,P)); }",
        "ideal I0 = " + ",\n".join(gens) + ";",
        "ideal I = I0; ideal cur = I0; int it; int k; ideal nxt;",
        f"for (it = 1; it <= {a.inv}; it++) {{ nxt = ideal(); for (k = 1; k <= size(cur); k++) "
        "{ nxt = nxt + ideal(Vt(cur[k])); } I = I + nxt; cur = nxt; }",
        f"I = subst(I, X, {a.slice}); I = I + ideal(X - {a.slice}) + ideal(Zg*subst({gs}, X, {a.slice}) - 1);",
        "ideal S = std(I);",
        singular.emit("dimS", "dim(S)"),
        singular.emit("vdimS", "vdim(S)"),
    ])
    run = singular.run(sl, timeout=a.timeout, max_rss_gb=2.5, log_path=a.log or None)
    print(run.summary(), flush=True)
    if not run.ok:
        print("NO ANSWER:", run.reason)
        sys.exit(3)
    d = int(run.values["dimS"])
    print("slice X =", a.slice, "| char", a.char, "| rounds of V-derivatives", a.inv, "| dim", d, "| vdim",
          run.values["vdimS"], "->", "EMPTY fibre: no component with X varying" if d < 0 else "fibre not empty")
    print("time %.1f s" % (time.time() - t0))
    print("EXIT 0")
    sys.exit(0)
script = "\n".join([
    f"ring r = {a.char}, (Zg, B, L, P, X), dp;",
    "option(redSB);",
    "ideal I = " + ",\n".join(gens) + f",\nZg*({gs}) - 1;",
    "ideal S = std(eliminate(I, Zg));",
    singular.emit("dimS", "dim(S)"),
    singular.emit("nS", "size(S)"),
    singular.emit("S1", "S[1]"),
])
if a.decompose or a.inv:
    script += "\n" + "\n".join([
        'LIB "primdec.lib"; LIB "elim.lib";',
        f"poly dt = {to_sing(det)}; poly nu = {to_sing(Nu)}; poly nv = {to_sing(Nv)};",
        "proc Vt(poly f) { return(dt*(1-X^2)*diff(f,X) + dt*B*(2*P-L)*diff(f,B) + nu*diff(f,L) + nv*diff(f,P)); }",
        f"poly gd = {gs};",
        "string irep = \"\"; int it; int k; ideal Sn;",
        f"for (it = 1; it <= {a.inv}; it++) {{",
        "  Sn = S; for (k = 1; k <= size(S); k++) { Sn = Sn + ideal(Vt(S[k])); }",
        "  S = std(sat(Sn, gd));",
        "  irep = irep + \"round \" + string(it) + \": dim \" + string(dim(S) - 1) + \", generators \" + string(size(S)) + newline;",
        "  if (dim(S) < 0) { break; }",
        "}",
        singular.emit("irep", "irep"),
    ])
if a.decompose:
    script += "\n" + "\n".join([
        "list C = minAssGTZ(S);",
        singular.emit("ncomp", "size(C)"),
        "string rep = \"\"; int i; int j; ideal G; ideal T; int inv; int xv; ideal EXc;",
        "for (i = 1; i <= size(C); i++) {",
        "  G = std(C[i]); inv = 1;",
        "  for (j = 1; j <= size(G); j++) { if (reduce(Vt(G[j]), G) != 0) { inv = 0; } }",
        "  EXc = eliminate(G, Zg*B*L*P);",
        "  xv = (EXc[1] == 0);",
        "  rep = rep + \"component \" + string(i) + \": dim \" + string(dim(G) - 1) + \", X varies on it: \" + string(xv)"
        "   + \", V-tangent: \" + string(inv) + \", generators: \" + string(size(G)) + \", ideal: \" + string(G)[1, 600]"
        "   + \", X-eliminant: \" + string(EXc)[1, 200] + newline;",
        "}",
        singular.emit("comps", "rep"),
    ])
run = singular.run(script, timeout=a.timeout, max_rss_gb=2.5, log_path=a.log or None)
print(run.summary(), flush=True)
if not run.ok:
    print("NO ANSWER:", run.reason)
    sys.exit(3)
d = int(run.values["dimS"])
print("char", a.char, "| Krull dim of the saturated ideal in (Zg, B, L, P, X):", d, "->",
      "UNIT IDEAL: no residue point on this branch at any profile" if d < 0 else f"solution set of dimension {d - 1}")
print("generators:", run.values["nS"], "; first:", run.values["S1"][:1500])
if a.inv:
    print("invariant-part rounds (dimension of the solution set after each):")
    print(run.values["irep"])
if a.decompose:
    print("minimal associated primes:", run.values["ncomp"])
    print(run.values["comps"])
print("time %.1f s" % (time.time() - t0))
print("EXIT 0")
