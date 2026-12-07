"""M154 second derivation, step 3: profile-free reduced system from the CHART faces only.

Own faces (chartlayers_h0.txt):  c3 := 8*face(E1),  w11 := (8(4B+1) face(E1) - 512 face(E2))/B,  w30 := 2 face(R1),
w31 := layer-3 of (T^2 R2 - R1) (the layer-2 faces of R1 and T^2 R2 are identical, so they cancel identically).
Then, as in the first test but from these faces: solve (u, v) = (dL, dP) from w11, w30; scale l = L/X, p = P/X, b = B,
E = d/X; N := w31/X^3 after substitution; f := (profile-free part of c3)/X^2, J := E^2 f - 2 E f.
Compares with the engine faces (faces_h0.txt) and with the first test's N, J, El, Ep (wall_h0_polys.txt), and writes
own_polys.txt (numerators and denominators, for the Singular step).
"""
from pathlib import Path
import sympy as sp

X, L, u, du, A, P, v, dv, B, bb = sp.symbols("X L u du A P v dv B b")
b, l, p = sp.symbols("b l p")
prof = sp.symbols("hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG")
eng = {k: sp.sympify(e) for k, e in (ln.split("|") for ln in Path("swarm/M154/brief/faces_h0.txt").read_text().splitlines())}
lay = {}
for ln in Path("swarm/M154/lane/second/chartlayers_h0.txt").read_text().splitlines():
    n, k, te, pp = ln.split("|")
    lay[(n, int(k))] = sp.sympify(pp)


def norm(f):
    f = sp.expand(f)
    pa = sp.Poly(f, A)
    par = {m[0] % 2 for m in pa.monoms()}
    assert len(par) == 1, par
    amin = min(m[0] for m in pa.monoms())
    g = sp.expand(sp.expand(f / A**amin).subs(A, sp.sqrt(B)))
    assert not g.has(sp.sqrt(B))
    return amin, g


e1 = norm(lay[("E1_A", 0)])[1]
e2 = norm(lay[("E2_De", 0)])[1]
r0 = norm(lay[("R0_Xi", 0)])[1]
r1 = norm(lay[("R1_W12", 0)])[1]
assert sp.expand(lay[("R1_W12", 0)] - lay[("R2_W21", 0)]) == 0
print("layer-2 faces of R1_W12 (T^-3) and R2_W21 (T^-5) are identical polynomials")
c3 = sp.expand(8 * e1)
w11 = sp.cancel((8 * (4 * B + 1) * e1 - 512 * e2) / B)
w30 = sp.expand(2 * r1)
g31raw = sp.expand(lay[("R2_W21", 1)] - lay[("R1_W12", 1)])
print("layer 3 of T^2 R2 - R1: free symbols", sorted(map(str, g31raw.free_symbols)))
am, w31 = norm(g31raw)
print("   A-power", am)
print("own c3  - engine C3  =", sp.expand(c3 - eng["C3"]))
print("own w11 - engine W11 =", sp.expand(w11 - eng["L4_W11"]))
print("own w30 - engine W30 =", sp.expand(w30 - eng["W30"]))
# w31 against engine W31: allow a multiple of W30 with a multiplier linear in X, L, P over Q[B]
for kap in (sp.cancel(sp.diff(w31, du) / sp.diff(eng["W31"], du)),):
    print("ratio of du-coefficients own w31 / engine W31 =", sp.factor(kap))
    rest = sp.expand(sp.cancel(w31 - kap * eng["W31"]))
    q, r = sp.div(sp.Poly(rest, u, v, X, L, P), sp.Poly(eng["W30"], u, v, X, L, P), domain=sp.QQ.frac_field(B))
    print("   own w31 - ratio*W31 = (", sp.factor(q.as_expr()), ") * W30 + remainder", sp.factor(r.as_expr()))
h30 = sp.expand(sp.Rational(4, 3) * r0 + B / 2 * (c3 + w11))
print("(4/3) face(R0) + (B/2)(c3 + w11) - engine H30 =", sp.expand(h30 - eng["H30"]))
print("-(c3 + w11)/2 - engine H32 =", sp.expand(-(c3 + w11) / 2 - eng["H32"]))

# reduced system from own faces
det = sp.factor(sp.Matrix([[sp.diff(f, z) for z in (u, v)] for f in (w11, w30)]).det())
print("det(own w11, own w30 in u, v) =", det)
fu, fv = next(iter(sp.linsolve((w11, w30), (u, v))))
U_, V_, Ud, Vd = sp.symbols("U_ V_ Ud Vd")


def scaled(f, d):
    g = sp.expand(f.xreplace({L: X * l, P: X * p, u: X**2 * U_, v: X**2 * V_, du: X**3 * Ud, dv: X**3 * Vd, B: b}))
    g = sp.expand(g / X**d)
    assert not g.has(X), "not homogeneous"
    return g


U = sp.cancel(scaled(fu, 2)); V = sp.cancel(scaled(fv, 2))
field = {b: b * (2 * p - l), l: U + l, p: V + p}
def E(g): return sp.cancel(sum(sp.diff(g, z) * w for z, w in field.items()))
sub = {U_: U, V_: V, Ud: sp.cancel(E(U) - 2 * U), Vd: sp.cancel(E(V) - 2 * V)}
N = sp.cancel(scaled(w31, 3).xreplace(sub))
c30 = c3.subs(dict.fromkeys(prof, 0))
print("own c3 profile part:", sp.factor(sp.expand(c3 - c30)))
f = sp.cancel(scaled(c30, 2).xreplace(sub))
J = sp.cancel(E(E(f)) - 2 * E(f))
first = {}
for ln in Path("swarm/M154/brief/wall_h0_polys.txt").read_text().splitlines():
    n, nn, dd = ln.split("|")
    first[n] = sp.sympify(nn) / sp.sympify(dd)
out = []
for name, g in (("N", N), ("J", J), ("Eb", field[b]), ("El", field[l]), ("Ep", field[p]), ("f", f)):
    nn, dd = sp.fraction(sp.cancel(g))
    rat = sp.cancel(g / first[name])
    print(name, ": own / first test =", rat, "| numerator total degree", sp.Poly(nn, b, l, p).total_degree(), "| denominator", sp.factor(dd))
    out.append(f"{name}|{sp.expand(nn)}|{sp.expand(dd)}")
Path("swarm/M154/lane/second/own_polys.txt").write_text("\n".join(out) + "\n")
print("N numerator factors:", [(str(q) if sp.Poly(q, b, l, p).total_degree() < 4 else "deg %d" % sp.Poly(q, b, l, p).total_degree(), e) for q, e in sp.factor_list(sp.fraction(N)[0])[1]])
