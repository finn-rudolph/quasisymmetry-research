"""M154: the curve data of type (i) read from the same face file as the surface primes (support for "shared" in the
case table).  Input: swarm/M154/lane/faces_hsym.txt.  On a curve the residue derivation is 0: all jets u, du, v, dv
vanish, X^2 = h (normalize X = h = 1), and the residue of Dz/z is P = w L/2 (z of order -w in units of T,
DT/T = -l/2).  Compare with M137 a_proof.md, Statement 1 and family B (l. 93-96).
"""
from pathlib import Path
import sympy as sp

X, B, L, P, u, v, du, dv, h, w = sp.symbols('X B L P u v du dv h w')
src = {k: sp.sympify(e) for k, e in (ln.split('|') for ln in Path('swarm/M154/lane/faces_hsym.txt').read_text().splitlines())}
curve = {u: 0, v: 0, du: 0, dv: 0, h: 1, X: 1}
print("== sub-wall and wall leading faces at a curve place (X = h = 1, jets 0, P = w L/2)")
lin = sp.expand((src['W30'] - sp.Rational(35, 4)*src['L4_W11']).subs(B, 0).subs(curve))
print("spin-linear face W30 - 35 W11/4 at B = 0:", sp.factor(lin))
for Lv in (2, sp.Rational(4, 3)):
    tr = sp.factor(sp.expand(src['L4_W11'].subs(B, 0).subs(curve).subs({L: Lv, P: w*Lv/2})))
    w31 = sp.factor(sp.expand(src['W31'].subs(B, 0).subs(curve).subs({L: Lv})))
    print(f"  L = {Lv}: trace face in w: {tr}   roots w = {sp.solve(tr, w)} | W31 spin-free: {w31}")
print("== the wall w = 1 (P = L/2, B a nonzero constant): profile-free faces W11, W30, W31, H33")
wall = dict(curve); wall[P] = L/2
fs = [sp.factor(sp.expand(src[k].subs(wall))) for k in ('L4_W11', 'W30', 'W31', 'H33')]
for k, f in zip(('W11', 'W30', 'W31', 'H33'), fs):
    print("  ", k, "=", f)
G = sp.groebner([sp.numer(sp.together(f)) for f in fs] + [sp.Symbol('y')*B - 1], sp.Symbol('y'), L, B, order='lex')
print("   Groebner basis with B != 0 (lex y > L > B):", [sp.factor(g) for g in G.exprs])
print("== bounded torsion (w <= 0): spin-free faces of C3 and W31 at X = h = 1, jets 0")
print("   W31 spin-free:", sp.factor(sp.expand(src['W31'].subs(B, 0).subs(curve))))
print("   C3 spin-free :", sp.factor(sp.expand(src['C3'].subs(B, 0).subs(curve))))
