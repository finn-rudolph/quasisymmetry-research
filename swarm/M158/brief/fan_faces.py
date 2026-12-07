"""M158 brief writer, first test, part 1: the curve cones of the D-regular block read automatically from M154's face
file swarm/M154/lane/faces_hsym.txt (the wall layer of the thirteen polarized rows; B = residue of t z^2, P = residue
of Dz/z, L = residue of l, X = residue of x; generator swarm/M154/lane/faces_hsym.py).

Curve place (transversal): residue derivation 0, so u = du = v = dv = 0, X^2 = h, normalized X = h = 1 (dilation),
P = w L/2 (w = -nu(z) in units of nu(T)).  B = tz^2 has order 2 - 2w.  Cones of the B-direction: w < 1 (each face
replaced by its lowest B-coefficient), w = 1 (whole face, B != 0), w > 1 (highest B-coefficient).
For each cone: the ideal of the initial forms in Q[L, w, profiles] (w a variable on the open cones), with the
guard that a face is used only where it is not identically zero; eliminate the profiles; report the (L, w)
solutions.  Compare with M154's table (curve column): R.0 (w <= 0): R in {1, 2}; R.1 (0 < w < 1): none;
R.2 (w = 1): R = 2, or R = 4/3 with B = 4; R.3 (1 < w <= 2): none.
Caveat built into the test: the lowest B-coefficient of a face is the initial form of its row only if the row has
no lower-order terms off the wall layer at that w (M154 Lemma 1); part 2 (fan_rows.py) checks this from raw rows.
"""
from pathlib import Path
import sympy as sp

src = {k: sp.sympify(e) for k, e in (ln.split('|') for ln in
       Path('swarm/M154/lane/faces_hsym.txt').read_text().splitlines())}
X, B, L, P, u, v, du, dv, h, w = sp.symbols('X B L P u v du dv h w')
prof = sorted({s for f in src.values() for s in f.free_symbols} - {X, B, L, P, u, v, du, dv, h}, key=str)
curve = {u: 0, v: 0, du: 0, dv: 0, h: 1, X: 1}
faces = {k: sp.expand(f.subs(curve).subs(P, w * L / 2)) for k, f in src.items()}

def bcoef(f, which):
    p = sp.Poly(f, B)
    ks = [m[0] for m in p.monoms()]
    k = min(ks) if which == 'low' else max(ks)
    return k, sp.expand(p.coeff_monomial(B**k))

print("faces (curve place, X = h = 1, P = wL/2): B-degrees  [min, max]")
for k, f in faces.items():
    p = sp.Poly(f, B)
    print(f"  {k:7s} B-degrees {sorted({m[0] for m in p.monoms()})}")

def solve_cone(name, polys, extra=()):
    polys = [sp.numer(sp.together(q)) for q in polys if q != 0]
    print(f"\n== cone {name}: {len(polys)} nonzero initial forms")
    for q in polys:
        fs = sp.factor_list(q)
    gens = list(prof) + [L, w] + list(extra)
    G = sp.groebner(polys, *gens, order='lex')
    elim = [g for g in G.exprs if not (g.free_symbols & set(prof))]
    print("   profile-free part of the lex basis (profiles > L > w):")
    for g in elim:
        print("    ", sp.factor(g))
    return G

low = {k: bcoef(f, 'low')[1] for k, f in faces.items()}
high = {k: bcoef(f, 'high')[1] for k, f in faces.items()}
print("\nlowest-B coefficients that are free of P (hence of w):",
      [k for k, f in low.items() if not f.has(w)])
solve_cone("w < 1 (lowest B-coefficients)", list(low.values()))
y = sp.Symbol('y')
G1 = solve_cone("w = 1 (whole faces, B != 0)", [f.subs(w, 1) for f in faces.values()] + [y * B - 1], extra=(B, y))
solve_cone("w > 1 (highest B-coefficients)", list(high.values()))
# The w <= 0 statement of M154 uses only the faces whose lowest B-coefficient is P-free (C3, W31):
print("\n== M154's own reading of R.0: C3 and W31 lowest-B faces only")
for k in ('C3', 'W31'):
    print("  ", k, sp.factor(low[k]))
