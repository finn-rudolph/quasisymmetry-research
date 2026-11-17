"""M38 t12: per-level residuals of a saved jet (JetSys order, complex or real): which level fails?"""
import gen  # noqa
import sys
import numpy as np
from gen import Gen
from solve import Solver
Xj = np.load(sys.argv[1])
cplx = np.iscomplexobj(Xj)
G = Gen(10, cplx=cplx); S = G.S
X = G.from_jetsys(Xj)
R = S.c0.astype(Xj.dtype) + S.A @ Xj
np.add.at(R, S.bil[:, 0], S.bil[:, 3] * Xj[S.bil[:, 1]] * Xj[S.bil[:, 2]])
prof = np.array([np.abs(Xj[S.collev == n]).max() for n in range(1, 11)])
print('max |X| by level 1..10: ' + ' '.join('%.1e' % v for v in prof))
print('max |R| by level 2..10 / (max|X_n| of that level): ' + ' '.join('%d:%.1e' % (n, np.abs(R[S.rowlev == n]).max() / prof[n - 1]) for n in range(2, 11)))
G.set_chart(complex(X[G.ia]) if cplx else (float(X[G.ia]) if X[G.ia] > 1.2 else None))
p = G.params_of(X, 9)
Xb, q = G.build(p)
print('rebuild from kernel coordinates: max |dX| by level / max|X_n|: ' + ' '.join('%d:%.1e' % (n, np.abs((Xb - X)[G.lev == n]).max() / prof[n - 1]) for n in range(2, 10)))
print('max |q_n| / max|X_n|: ' + ' '.join('%d:%.1e' % (n, np.abs(q[n - 4]).max() / prof[n - 1]) for n in range(4, 11)))
print('chart cond: ' + ' '.join('%.0e' % c for c in G.chart_cond(X[G.ia])))
