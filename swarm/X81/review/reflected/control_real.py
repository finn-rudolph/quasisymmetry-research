"""Control for the --real option: reflected horizontal Jordan chart (lam=i, u=1, w=i d k) at ell=2, d=3, k=1/2.
The complex (unrestricted) run and the lane both give the h-cubic 15552 h^3 + 7103376 h^2 + 173179140 h + 152355137435;
here h = [x^2]c/(i d) is expressed in the real recursion's free symbol and substituted."""
import sys
import sympy as sp
sys.path.insert(0, 'swarm/X81/review/reflected')
import indep_modes
out = indep_modes.main(['--ell', '2', '--d', '3', '--hjordan', '--lam', 'I', '--u', '1', '--w=' + str(sp.I*3*sp.Rational(1, 2)), '--reflected', '--real', '--n', '5'])
h = sp.expand(out['C'][(2, 0)] / (3*sp.I))
res = out['residuals']
print('h =', h, '| residuals', [sp.factor(r) for r in res])
cub = 15552*sp.Symbol('h')**3 + 7103376*sp.Symbol('h')**2 + 173179140*sp.Symbol('h') + 152355137435
sub = sp.expand(cub.subs(sp.Symbol('h'), h))
t = sorted(set().union(*[r.free_symbols for r in res]) | h.free_symbols, key=str)
print('free symbols', t)
for r in res:
    if r.free_symbols:
        print('lane cubic(h(t)) mod referee residual:', sp.rem(sp.Poly(sub, *t), sp.Poly(r, *t)) if len(t) == 1 else 'multi')
