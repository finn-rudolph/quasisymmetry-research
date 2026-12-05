"""Referee's independent recursion vs X81's generators on the other reflected charts (order by order).
chart in {rot, diag, shear, hjordan}:
  rot    : lambda = 0 Jordan, u=1 (alpha=-1), w=0     vs even_rotation.build (free V0)
  diag   : non-Killing lambda, u=1, w=0               vs even_exp_pure.build(diag=True) (free V0)
  shear  : non-Killing lambda, u=0, w=1               vs even_exp_pure.build(diag=False) (free V0, S1)
Usage: compare_charts.py chart ell d lam n
Prints for each lane order N the univariate eliminant (last variable V0) of both systems."""
import sys
from fractions import Fraction as Q
import sympy as sp
sys.path.insert(0, 'swarm/X81')
sys.path.insert(0, 'swarm/X81/review/reflected')
import indep_modes

chart = sys.argv[1]
ell, d, lam = [sp.nsimplify(sp.sympify(v)) for v in sys.argv[2:5]]
n = int(sys.argv[5])
g = d**2; L = lam/d
v, s = sp.symbols('v s')
if chart == 'rot':
    from even_rotation import build
    names, rows, den = build(n - 1, 0, None, verify=True)
    fix = {'ell': ell, 'g': g}
    lane_vars = [v]
    rows = [(m, f) for m, y, f in rows]
    myargs = ['--jordan', '--u', '1', '--w', '0']
elif chart in ('diag', 'shear'):
    from even_exp_pure import build
    names, rows, den = build(n - 1, 0, chart == 'diag', None)
    X = 1/(1 + g*L**2)
    fix = {'ell': ell, 'g': g, 'x': X}
    lane_vars = [v] if chart == 'diag' else [s, v]
    rows = [(m, f) for m, lab, y, f in rows]
    myargs = ['--lam', str(lam)] + (['--u', '1', '--w', '0'] if chart == 'diag' else ['--u', '0', '--w', '1'])
elif chart == 'hjordan':
    # lam = i, u = 1, w = i d k (k real); X81 reflected_jordan.build, free (h, s)
    from reflected_jordan import build
    kk = sp.nsimplify(sp.sympify(sys.argv[6]))
    names, rows, _ = build(n - 1, 0, {'ell': Q(str(ell)), 'g': Q(str(g)), 'k': Q(str(kk))}, check=True)
    fix = {}
    rows = [(m, f) for m, typ, y, f in rows]
    lane_vars = [s, sp.Symbol('hh')]
    myargs = ['--hjordan', '--lam', 'I', '--u', '1', '--w=' + str(sp.I * d * kk)]
loc = {k: sp.Symbol(k) for k in names}
lane = []
for m, f in rows:
    e = sp.sympify(str(f).replace('^', '**'), locals=loc)
    e = sp.expand(e.subs({loc[k]: val for k, val in fix.items() if k in loc}))
    if 'v' in loc: e = e.subs({loc['v']: v})
    if 's' in loc: e = e.subs({loc['s']: s})
    if chart == 'hjordan': e = e.subs({loc['h']: sp.Symbol('hh')})
    lane.append((m, sp.expand(e)))
for N in range(4, n):
    refl = [] if 'nonrefl' in sys.argv else ['--reflected']
    out = indep_modes.main(['--ell', str(ell), '--d', str(d), '--n', str(N + 1)] + refl + myargs)
    V0 = sp.expand(out['P'][0] / d)
    maps = [v - V0]
    if chart in ('shear', 'hjordan'):
        maps.append(s - sp.expand(out['U'][1] + out['P'].get(1, 0)))
    if chart == 'hjordan':
        maps = [maps[1], sp.Symbol('hh') - sp.expand(out['C'][(2, 0)] / (sp.I * d))]
        v_ = sp.Symbol('hh')
    syms = sorted(set().union(*[r.free_symbols for r in out['residuals']], *[m_.free_symbols for m_ in maps]) - set(lane_vars), key=str)
    Gr = sp.groebner([sp.expand(r) for r in out['residuals']] + maps, *syms, *lane_vars, order='lex')
    lrows = [e for m, e in lane if m <= N and e != 0]
    Gl = sp.groebner(lrows, *lane_vars, order='lex') if lrows else None
    last = lane_vars[-1]
    er = [sp.factor(p) for p in Gr.exprs if p.free_symbols <= {last}]
    el = [sp.factor(p) for p in Gl.exprs if p.free_symbols <= {last}] if Gl is not None else 'no rows'
    print(f'N={N}: referee step {N+1}: {er} | lane m<={N}: {el}', flush=True)
    if chart == 'rot':
        print('   alpha, beta =', out['alpha'], out['beta'])
    if 'nonrefl' in sys.argv:
        odd = {k: v_ for k, v_ in out['W'].items() if k[1] % 2 == 1 and sp.expand(v_) != 0}
        print('   odd flux coefficients left:', str(odd)[:500], flush=True)
