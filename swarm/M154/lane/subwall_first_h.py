"""M154: the sub-wall node 0 < w < 1 with varying centre X at every h_F: leading faces and first transverse order.
Input: swarm/M154/lane/faces_hsym.txt (symbolic h = h_F; residue derivation dX = h - X^2).
"""
from pathlib import Path
import sympy as sp

X, B, L, P, u, v, du, dv, h = sp.symbols('X B L P u v du dv h')
n0, n1, n2 = sp.symbols('n0 n1 n2')
hFF, omF, omG, hFFF, lFF, lFG, lGG, hFFFF, mFFF, mFFG, mFGG, mGGG = prof = sp.symbols(
    "hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG")
src = {k: sp.sympify(e) for k, e in (ln.split('|') for ln in Path('swarm/M154/lane/faces_hsym.txt').read_text().splitlines())}
dX = h - X**2
print("== leading faces")
lin_spin = sp.expand((src['W30'] - sp.Rational(35, 4)*src['L4_W11']).subs(B, 0))
print("W30 - 35 W11/4 at B = 0 (spin-linear part / z):", sp.factor(lin_spin))
for Lval in (2*X, 4*X/3):
    b0 = {L: Lval, u: sp.expand(sp.diff(Lval, X)*dX)}
    b0[du] = sp.expand(sp.diff(b0[u], X)*dX)
    print(" L =", Lval, ": C3 spin-free =", sp.factor(sp.expand(src['C3'].subs(B, 0).subs(b0))),
          "| W31 spin-free =", sp.factor(sp.expand(src['W31'].subs(B, 0).subs(b0))))
base = {L: 2*X, u: sp.expand(2*dX), du: sp.expand(-4*X*dX)}
tr = sp.expand(src['L4_W11'].subs(B, 0).subs(base))
vsol = sp.solve(tr, v)[0]
print("trace at L = 2X: dP =", sp.factor(vsol))
base[v] = vsol
base[dv] = sp.expand(sp.diff(vsol, X)*dX + sp.diff(vsol, P)*vsol)
strat = {}
c3 = sp.Poly(sp.expand(src['C3'].subs(B, 0).subs(base)), X)
sol = sp.solve(c3.all_coeffs(), [omF, hFF], dict=True)[0]
strat.update(sol); print("C3 ->", sol)
f = sp.Poly(sp.expand(src['H30'].subs(B, 0).subs(base).subs(strat)), X)
print("H30 coefficients in X:", [sp.factor(c) for c in f.all_coeffs()])
f4 = sp.Poly(sp.expand(src['H40'].subs(B, 0).subs(base).subs(strat)), X)
print("H40 coefficients in X:", [sp.factor(c) for c in f4.all_coeffs()])
print("== first order at l = 2x (the zeroth-order parts are the profile conditions above and are dropped)")
lin = {L: 2*X + n0, u: sp.expand(2*dX) + n1, du: sp.expand(-4*X*dX) + n2, v: base[v], dv: base[dv]}
def first(key):
    g = sp.expand(src[key].subs(lin).subs(strat))
    pol = sp.Poly(g, n0, n1, n2, B)
    out = {}
    for mon, c in pol.terms():
        if sum(mon) == 1:
            out[mon] = sp.factor(c)
    return [out.get(m, 0) for m in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]
rows = {k: first(k) for k in ('C3', 'W31', 'H30', 'H40')}
for k, r in rows.items():
    print(k, 'coefficients of (n0, n1, n2, B):', r)
M = sp.Matrix([[rows[k][i] for i in (0, 1, 3)] for k in ('C3', 'H30', 'H40')])
print('det (C3, H30, H40) in (n0, n1, B) =', sp.factor(M.det()))
a, c = sp.symbols('a c')
comb = [sp.expand(rows['H40'][i] + a*rows['H30'][i] + c*rows['C3'][i]) for i in range(4)]
s = sp.solve([comb[0], comb[1]], [a, c], dict=True)
print('H40 + a H30 + c C3 free of n0, n1:', s, '-> B coefficient', [sp.factor(comb[3].subs(q)) for q in s])
print('n-block (C3, H30) det =', sp.factor(sp.Matrix([[rows[k][i] for i in (0, 1)] for k in ('C3', 'H30')]).det()))
# is the trace needed?  B-coefficient of the combination with v, dv left free
lin2 = {L: 2*X + n0, u: sp.expand(2*dX) + n1, du: sp.expand(-4*X*dX) + n2}
def bco(key):
    g = sp.expand(src[key].subs(lin2).subs(strat))
    return sp.Poly(g, n0, n1, n2, B).coeff_monomial(B)
q = s[0]
print('B coefficient with dP = v free:', sp.factor(sp.expand(bco('H40') + q[a]*bco('H30') + q[c]*bco('C3'))))

print("== the full leading stratum, then first order again")
def case(label, hv, extra):
    sc = {k: sp.expand(e.subs(h, hv)) for k, e in src.items()}
    bs = {k: sp.expand(e.subs(h, hv)) for k, e in base.items()}
    ln = {k: sp.expand(e.subs(h, hv)) for k, e in lin.items()}
    st = dict(extra)
    eqs = []
    for key in ('C3', 'H30', 'H40'):
        eqs += sp.Poly(sp.expand(sc[key].subs(B, 0).subs(bs).subs(st)), X).all_coeffs()
    eqs = [sp.expand(e) for e in eqs if sp.expand(e) != 0]
    unknowns = [q for q in (omF, hFF, lFG, lFF, hFFF, mFFF, mFFG, mFGG, hFFFF, mGGG) if q not in st]
    if hv == 0:
        unknowns.remove(mGGG)
    sol = sp.solve(eqs, unknowns, dict=True)
    print(label, "->", sol)
    assert len(sol) == 1
    st.update(sol[0])
    def first2(key):
        g = sp.expand(sc[key].subs(ln).subs(st))
        pol = sp.Poly(g, n0, n1, n2, B)
        out = {}
        for mon, c in pol.terms():
            if sum(mon) == 0:
                assert sp.simplify(c) == 0, (key, c)
            if sum(mon) == 1:
                out[mon] = sp.factor(c)
        return [out.get(m, 0) for m in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]
    rows = {k: first2(k) for k in ('C3', 'W31', 'H30', 'H40')}
    for k, r in rows.items():
        print("  ", k, r)
    M = sp.Matrix([[rows[k][i] for i in (0, 1, 3)] for k in ('C3', 'H30', 'H40')])
    print("   det (C3, H30, H40) in (n0, n1, B) =", sp.factor(M.det()))
    print("   n-block (C3, H30) det =", sp.factor(sp.Matrix([[rows[k][i] for i in (0, 1)] for k in ('C3', 'H30')]).det()))
case("h = 0", 0, {})
case("h != 0 (h symbolic; h*omG = 0 from the X^1 coefficient of H30 forces omG = 0)", h, {omG: 0})
