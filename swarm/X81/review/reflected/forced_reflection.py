"""FORCED-REFLECTION TEST: referee recursion on an UNRESTRICTED (not up-down symmetric) flux with diagonal Hessian vs the lane reflected chart; order-by-order comparison of zero sets (referee recursion vs X81 even_exponent) on the mixed reflected chart.
Usage: compare_mixed2.py ell d lambda w n.  For each lane order N <= n-1 (rows with m <= N) and referee step N+1
print the univariate eliminant in h of both systems (lex Groebner basis, s eliminated)."""
import sys
from fractions import Fraction as Q
import sympy as sp
sys.path.insert(0, 'swarm/X81')
sys.path.insert(0, 'swarm/X81/review/reflected')
import indep_modes
from even_exponent import build

ell, d, lam, w = [sp.nsimplify(sp.sympify(v)) for v in sys.argv[1:5]]
n = int(sys.argv[5])
g = d**2; L = lam/d; nu = L*w; X = 1/(1+g*L**2)
h, s = sp.symbols('h s')
names, rows, _ = build(n - 1, 0, {'ell': Q(str(ell)), 'g': Q(str(g)), 'v': Q(str(nu)), 'x': Q(str(X))}, verify=True)
lane = [(m, sp.expand(sp.sympify(str(f).replace('^', '**'), locals={'h': h, 's': s}))) for m, lab, k, f in rows]
for N in range(4, n):
    out = indep_modes.main(['--ell', str(ell), '--d', str(d), '--lam=' + str(lam), '--w=' + str(w), '--n', str(N + 1)])
    h_e = sp.expand(out['C'][(2, 0)]/w); s_e = sp.expand(out['U'][1] + out['P'].get(1, 0))
    syms = sorted(set().union(*[r.free_symbols for r in out['residuals']], h_e.free_symbols, s_e.free_symbols), key=str)
    ref = [sp.expand(r) for r in out['residuals']] + [h - h_e, s - s_e]
    Gr = sp.groebner(ref, *syms, s, h, order='lex')
    Gl = sp.groebner([e for m, e in lane if m <= N and e != 0], s, h, order='lex')
    er = [p for p in Gr.exprs if p.free_symbols <= {h}]
    el = [p for p in Gl.exprs if p.free_symbols <= {h}]
    print(f'N={N}: referee step {N+1} h-eliminant {[sp.factor(p) for p in er]}; lane m<={N} h-eliminant {[sp.factor(p) for p in el]}', flush=True)
    print(f'   referee basis size {len(Gr.exprs)}, lane basis {[sp.Poly(p, s, h).degree_list() for p in Gl.exprs]}', flush=True)
    odd = {k: sp.factor(v_) for k, v_ in out['W'].items() if k[1] % 2 == 1 and sp.expand(v_) != 0}
    print('   odd flux coefficients left:', odd if len(str(odd)) < 600 else str(odd)[:600], flush=True)
