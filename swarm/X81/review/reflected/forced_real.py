"""Forced reflection, independent check with real flux: diagonal Hessian, UNRESTRICTED (not even) real flux and
profiles, imaginary non-Killing exponent, imaginary strain ratio.  Compare with the reflected run (same geometry).
Usage: forced_real.py ell d lam u w n [hjordan]"""
import sys
import sympy as sp
sys.path.insert(0, 'swarm/X81/review/reflected')
import indep_modes
ell, d, lam, u, w = sys.argv[1:6]; n = sys.argv[6]
extra = ['--hjordan'] if 'hjordan' in sys.argv else []
for refl in (['--reflected'], []):
    out = indep_modes.main(['--ell', ell, '--d', d, '--lam=' + lam, '--u=' + u, '--w=' + w, '--real', '--n', n] + refl + extra)
    res = [sp.expand(r) for r in out['residuals']]
    syms = sorted(set().union(*[r.free_symbols for r in res]) if res else [], key=str)
    odd = {k: v for k, v in out['W'].items() if k[1] % 2 == 1 and sp.expand(v) != 0}
    G = (sp.groebner(res, *syms, order='lex') if syms else sp.groebner([1], sp.Symbol('z'))) if res else None
    print('reflected' if refl else 'UNRESTRICTED', '| free symbols in residuals', syms, '| odd flux left', str(odd)[:300])
    print('   Groebner:', [sp.factor(p) for p in G.exprs] if G is not None else None, flush=True)
