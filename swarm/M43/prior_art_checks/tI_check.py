"""prior M43, test I: consistency: tangent of C5 at O* (chart nr2 = 1) in ker J0; values of the cubic parts on it;
and the full (not truncated) cokernel functions along the exact curve C5."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm42'))
from m42lib import *
import sympy as sp
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tG_newton.py')).read().split('def run(pt):')[0].split('t0 = time.time()')[1])
pt = P0
hp, gp, spp = [sp.Rational(v.numerator, v.denominator) for v in pt]
yst = sp.Matrix([-32 / gp, 0, 0, 32 / gp]); ystar = dict(zip(ys, yst))
Ls = layers_at(pt)
L0 = sp.Matrix([l[0] for l in Ls])
J0 = L0.jacobian(ys).subs(ystar)
v5 = sp.Matrix([-1, 24 / (gp * spp), 0, 1])
print('J0 v5 =', list(J0 * v5))
print('nullspace K =', [list(k) for k in J0.nullspace()])
x = sp.symbols('x')
c5 = {ys[0]: -x, ys[1]: (3 * gp * x**2 - 96 * x) / (4 * gp * spp), ys[2]: 0, ys[3]: x}
print('L0 on C5 (exact curve):', [sp.simplify(l.subs(c5)) for l in L0])
