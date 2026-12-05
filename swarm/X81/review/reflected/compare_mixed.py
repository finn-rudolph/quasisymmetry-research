"""Compare the referee's independent recursion with X81's even_exponent.build on the mixed reflected chart.

At a rational geometry (ell, d, lambda, w) the lane's free inputs are h = [x^2] Z_i (Z = Z_r + w Z_i) and
s = S_1 = U_1 + P_1.  The referee's recursion has its own free symbols; we express h and s in them and
compare the zero sets of the two residual systems.
"""
import sys
from fractions import Fraction as Q
import sympy as sp
sys.path.insert(0, 'swarm/X81')
sys.path.insert(0, 'swarm/X81/review/reflected')
import indep_modes
from even_exponent import build

ell, d, lam, w = sp.Rational(sys.argv[1]), sp.Rational(sys.argv[2]), sp.Rational(sys.argv[3]), sp.Rational(sys.argv[4])
n = int(sys.argv[5])
out = indep_modes.main(['--ell', str(ell), '--d', str(d), '--lam', str(lam), '--w', str(w), '--reflected', '--n', str(n)])
g = d**2; L = lam/d; nu = L*w; X = 1/(1+g*L**2)
h_expr = sp.expand(out['C'][(2, 0)]/w)
s_expr = sp.expand(out['U'][1] + out['P'].get(1, 0))
V0_expr = sp.expand(out['P'][0]/d)
print('referee: h =', h_expr, ' s =', s_expr, ' V0 =', V0_expr)
res = [sp.expand(r) for r in out['residuals']]
print('referee residuals:', len(res))
# lane rows at the same geometry, flux degrees 3..n (its m-index); lane m corresponds to referee step m+1
names, rows, fields = build(n - 1, 0, {'ell': Q(str(ell)), 'g': Q(str(g)), 'v': Q(str(nu)), 'x': Q(str(X))}, verify=True)
h, s = sp.symbols('h s')
lane = []
for m, lab, k, f in rows:
    e = sp.sympify(str(f.as_expr() if hasattr(f, 'as_expr') else f).replace('^', '**'), locals={'h': h, 's': s})
    lane.append((m, lab, k, sp.expand(e)))
print('lane rows:', [(m, lab, k, sp.Poly(e, h, s).total_degree()) for m, lab, k, e in lane if e != 0])
# substitute the referee's parametrization into the lane rows: they must lie in the radical of the referee residuals
syms = sorted(set().union(*[r.free_symbols for r in res]) | h_expr.free_symbols | s_expr.free_symbols, key=str)
print('referee free symbols in h, s, residuals:', syms)
lane_sub = [sp.expand(e.subs({h: h_expr, s: s_expr})) for _, _, _, e in lane]
G_ref = sp.groebner(res, *syms, order='lex') if res else None
print('referee Groebner basis:', G_ref)
for (m, lab, k, e), es in zip(lane, lane_sub):
    if e == 0: continue
    red = G_ref.reduce(es)[1] if G_ref is not None else es
    print(f'lane m={m} {lab} slot {k}: reduces to {"0" if red == 0 else str(sp.factor(red))[:200]}')
# conversely: referee residuals in terms of lane coordinates when the map is invertible
