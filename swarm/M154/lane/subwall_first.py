"""M154: the sub-wall node 0 < w < 1, varying centre X, at h_F = 0: first transverse order.

Input: the thirteen wall faces at h_F = 0 (swarm/M154/brief/faces_h0.txt; layer 0 of the engine series, every
Z-degree; B = Z^2 = t z^2, P = Dz/z, u = DL, du = D^2 L, v = DP, dv = D^2 P).
For an even row with a spin-free part (C3, W31, H30, H40):  row = f0(x, l-jets) + B f1(x, l-jets, P-jets) + (terms
of valuation > v(B)).  Base: l = 2x (forced), DP = xP - P^2 (trace, forced mod m).  Unknowns: n_i = D^i(l - 2x).
Linear forms in (n0, n1, n2, B) modulo valuation > mu = min v(n_i, B):  full column rank => contradiction.
"""
from pathlib import Path
import sympy as sp

X, B, L, P, u, v, du, dv = sp.symbols('X B L P u v du dv')
n0, n1, n2, n3 = sp.symbols('n0 n1 n2 n3')
hFF, omF, omG, hFFF, lFF, lFG, lGG, hFFFF, mFFF, mFFG, mFGG, mGGG = prof = sp.symbols(
    "hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG")
src = {k: sp.sympify(e) for k, e in (ln.split('|') for ln in Path('swarm/M154/brief/faces_h0.txt').read_text().splitlines())}

base = {L: 2*X, u: -2*X**2, du: 4*X**3, v: X*P - P**2, dv: -3*X*P**2 + 2*P**3}
print("== leading order (B = 0, l = 2x): spin-free parts of the even rows, coefficient by coefficient in X")
strat = {}
for key in ('C3', 'W31', 'H30', 'H40'):
    f0 = sp.expand(src[key].subs(B, 0).subs(base))
    print(key, 'spin-free at l = 2x:', sp.factor(f0) if f0 != 0 else 0)
# the forced stratum, row by row
strat[omF] = 4; strat[hFF] = 0
f = sp.Poly(sp.expand(src['H30'].subs(B, 0).subs(base).subs(strat)), X)
sol = sp.solve(f.all_coeffs(), [lFG, lFF, hFFF], dict=True)
print('H30 ->', sol)
strat.update(sol[0])
f = sp.Poly(sp.expand(src['H40'].subs(B, 0).subs(base).subs(strat)), X)
print('H40 coefficients in X:', [sp.factor(c) for c in f.all_coeffs()])
sol = sp.solve(f.all_coeffs(), [mFFF, mFFG, mFGG, mGGG, hFFFF], dict=True)
print('H40 ->', sol)
strat.update(sol[0])
print('stratum:', strat, '| free:', [p for p in prof if p not in strat])

print("== first order")
lin = {L: 2*X + n0, u: -2*X**2 + n1, du: 4*X**3 + n2, v: X*P - P**2, dv: -3*X*P**2 + 2*P**3}
def first(key):
    g = sp.expand(src[key].subs(lin).subs(strat))
    pol = sp.Poly(g, n0, n1, n2, B)
    out = {}
    for mon, c in pol.terms():
        d = sum(mon)
        if d == 0:
            assert sp.expand(c) == 0, (key, 'zeroth order does not vanish', c)
        elif d == 1:
            out[mon] = sp.factor(c)
    return [out.get(m, 0) for m in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]
rows = {k: first(k) for k in ('C3', 'W31', 'H30', 'H40')}
for k, r in rows.items():
    print(k, 'coefficients of (n0, n1, n2, B):', r)
# D of the C3 linear form: D n_i = n_{i+1}, D X = -X^2, D P = X P - P^2, D B = B (2P - 2X)  (to first order)
def Dlin(r):
    d = lambda c: sp.expand(sp.diff(c, X)*(-X**2) + sp.diff(c, P)*(X*P - P**2))
    return [d(r[0]), sp.expand(d(r[1]) + r[0]), sp.expand(d(r[2]) + r[1]), sp.expand(d(r[3]) + r[3]*(2*P - 2*X))]
assert rows['C3'][2] == 0
rows['DC3'] = Dlin(rows['C3'])
print('DC3', rows['DC3'])
for quad in (('C3', 'DC3', 'W31', 'H30'), ('C3', 'DC3', 'W31', 'H40'), ('C3', 'DC3', 'H30', 'H40')):
    M = sp.Matrix([rows[k] for k in quad])
    print('det', quad, '=', sp.factor(M.det()))
M3 = sp.Matrix([rows[k][:3] for k in ('C3', 'DC3', 'W31')])
print('det of the n-block (C3, DC3, W31) =', sp.factor(M3.det()))
# the combination of H30, H40, C3 free of n
a, c = sp.symbols('a c')
comb = [sp.expand(rows['H40'][i] + a*rows['H30'][i] + c*rows['C3'][i]) for i in range(4)]
s = sp.solve([comb[0], comb[1]], [a, c], dict=True)
print('H40 + a H30 + c C3 free of n0, n1:', s, '-> B coefficient', [sp.factor(comb[3].subs(q)) for q in s], 'n2 coefficient', [sp.factor(comb[2].subs(q)) for q in s])
