"""M36 v1: independent check of jetsys.JetSys against the definition (sympy, random integer jets, L = 5):
every row of R(X) equals the corresponding Taylor coefficient of Delta chi, div u, [u, grad chi]_i, u.grad chi - 1."""
import random, sympy as sp
from jetsys import JetSys
L = 5
S = JetSys(L)
x, y, z = sp.symbols('x y z')
V = (x, y, z)
random.seed(7)
X = [random.randint(-9, 9) for _ in range(S.n)]
mon = lambda m: x ** m[0] * y ** m[1] * z ** m[2]
chi = sum(X[i] * mon(m) for m, i in S.ic.items())
u = [sum(X[i] * mon(m) for m, i in S.iu[c].items()) for c in range(3)]
B = [sp.diff(chi, v) for v in V]
lap = sp.expand(sum(sp.diff(chi, v, 2) for v in V))
div = sp.expand(sum(sp.diff(u[c], V[c]) for c in range(3)))
br = [sp.expand(sum(u[k] * sp.diff(B[i], V[k]) - B[k] * sp.diff(u[i], V[k]) for k in range(3))) for i in range(3)]
dot = sp.expand(sum(u[c] * B[c] for c in range(3)) - 1)
polys = {'lap': sp.Poly(lap, *V), 'div': sp.Poly(div, *V), 'br0': sp.Poly(br[0], *V), 'br1': sp.Poly(br[1], *V),
         'br2': sp.Poly(br[2], *V), 'dot': sp.Poly(dot, *V)}
R = S.residual_exact(X)
bad = 0
for e, (nm, m, lv) in enumerate(S.rows):
    if polys[nm].coeff_monomial(m) != R[e]:
        bad += 1
print('rows checked:', S.m, ' mismatches:', bad, ' ->', 'OK' if bad == 0 else 'FAILED')
# and the float residual / jacobian agree with the exact ones
import numpy as np
Xf = np.array(X, dtype=float)
print('float residual == exact:', bool(np.all(S.residual(Xf) == np.array(R, dtype=float))))
h = np.zeros(S.n); h[random.randrange(S.n)] = 1.0
print('jacobian directional check:', float(np.abs((S.residual(Xf + h) - S.residual(Xf - h)) / 2 - S.jacobian(Xf) @ h).max()))
