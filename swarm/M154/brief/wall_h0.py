"""M154 brief writer's first test, step 2: X83's square-root wall (w = 1, varying centre X) at h_F = 0.

At h_F = 0 the slope residue is dX = -X^2 and X83's elliptic coordinate H = h_F/X^2 is identically 0, so X83's
determinant-chart argument (resultants over Q(b) with H transcendental) does not apply as written.  Here: scale by X
(l = L/X, p = P/X, b = B, E = d/X, EX = -X); the faces are weighted homogeneous, so the profile-free parts become
polynomials in (b, l, p) and the solved u, v.  The scaled residue field is E b = b(2p - l), E l = U + l, E p = V + p.
Profile-free conditions on the residue curve: N (W31), M (H33), J (C3: q(X) = omF X^2 + hFF with constant profiles
means f := C3_0/X^2 satisfies E^2 f - 2 E f = 0).  Writes polynomials for the Singular step.
"""
from pathlib import Path
import sympy as sp

X, B, L, P, u, v, du, dv = sp.symbols('X B L P u v du dv')
b, l, p = sp.symbols('b l p')
U_, V_, Ud, Vd = sp.symbols('U_ V_ Ud Vd')
prof = sp.symbols("hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG")
src = {k: sp.sympify(e) for k, e in (ln.split('|') for ln in Path('swarm/M154/brief/faces_h0.txt').read_text().splitlines())}
W, M30 = src['L4_W11'], src['W30']
det = sp.Matrix([[sp.diff(f, z) for z in (u, v)] for f in (W, M30)]).det()
print('det(W11, W30 in u, v) =', sp.factor(det))
fu, fv = next(iter(sp.linsolve((W, M30), (u, v))))

def scaled(f, d):
    """f weighted homogeneous of weight d (X, L, P: 1; u, v: 2; du, dv: 3; B: 0) -> f/X^d in (b, l, p, U_, V_, Ud, Vd)."""
    g = sp.expand(f.xreplace({L: X*l, P: X*p, u: X**2*U_, v: X**2*V_, du: X**3*Ud, dv: X**3*Vd, B: b}))
    g = sp.expand(g / X**d)
    assert not g.has(X), ('not homogeneous', d)
    return g

U = sp.cancel(scaled(fu, 2)); V = sp.cancel(scaled(fv, 2))
assert not U.has(U_, V_, Ud, Vd) and not V.has(U_, V_, Ud, Vd)
field = {b: b*(2*p - l), l: U + l, p: V + p}
def E(g): return sp.cancel(sum(sp.diff(g, z)*w for z, w in field.items()))
sub = {U_: U, V_: V, Ud: sp.cancel(E(U) - 2*U), Vd: sp.cancel(E(V) - 2*V)}
def num(g): return sp.factor(sp.fraction(sp.cancel(g))[0])
guard = b*(b - 1)*(b - 4)

# W31 (weight 3), H33 (weight 3; profile-free at h_F = 0), C3 (weight 2 without profiles)
N = sp.cancel(scaled(src['W31'], 3).xreplace(sub))
Mh = sp.cancel(scaled(src['H33'], 3).xreplace(sub))
c3 = src['C3']
c30 = c3.subs(dict.fromkeys(prof, 0))
print('C3 profile part:', sp.factor(sp.expand(c3 - c30)))
f = sp.cancel(scaled(c30, 2).xreplace(sub))
J = sp.cancel(E(E(f)) - 2*E(f))
out = []
for name, g in (('N', N), ('M', Mh), ('J', J), ('Eb', field[b]), ('El', field[l]), ('Ep', field[p]), ('f', f)):
    nn, dd = sp.fraction(sp.cancel(g))
    fl = sp.factor_list(nn)
    print(name, 'numerator factors:', [(str(q) if sp.Poly(q, b, l, p).total_degree() < 4 else 'deg %d' % sp.Poly(q, b, l, p).total_degree(), e) for q, e in fl[1]],
          '| denominator', sp.factor(dd), flush=True)
    out.append(f"{name}|{sp.expand(nn)}|{sp.expand(dd)}")
Path('swarm/M154/brief/wall_h0_polys.txt').write_text("\n".join(out) + "\n")
# the remaining profile faces, scaled, for later use
rest = []
for key in ('H30', 'H31', 'H32', 'H40', 'H41', 'H42', 'H43', 'H44'):
    rest.append(f"{key}|{src[key]}")
print('done')
