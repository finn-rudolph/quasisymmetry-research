"""M38 t14: spectrum of the dilation-scaled 84 x 84 Jacobian of the stage-10 conditions at a saved run, and the
unnormalised relative residuals per level.   Usage: sw run M38 t14_spec.py file.npz index"""
import gen  # noqa
import sys
import numpy as np
from gen import Gen
from solve import Solver
from rho import dilation
d = np.load(sys.argv[1], allow_pickle=True); ix = int(sys.argv[2])
G = Gen(10); sv = Solver(G)
aref = float(d['aref'][ix]); G.set_chart(aref if aref > 0 else None)
p = np.real(d['P'][ix])
X, q = G.build(p)
lam = dilation(G, X, 9)
F, J, _ = sv.fun(p, 10)
plev = np.concatenate([np.full(7, 2.0)] + [np.full(n + 5, float(n)) for n in range(3, 10)])
lev = sv.levvec(10)
Fs = F * lam ** (-(lev - 1.0)); Js = J * lam ** (-(lev - 1.0))[:, None] * lam ** (plev - 1.0)[None, :]
s = np.linalg.svd(Js, compute_uv=False)
print('status %s f^ %.2e; lam %.2f; scaled |F| %.2e; relative |q_n|/max|X_(n-1)|: %s'
      % (d['status'][ix], d['f'][ix], lam, np.linalg.norm(Fs), ' '.join('%d:%.0e' % (n, np.abs(q[n - 4]).max() / np.abs(X[G.lev == n - 1]).max()) for n in range(4, 11))))
print('scaled singular values (rel), last 30: ' + ' '.join('%.0e' % (x / s[0]) for x in s[-30:]))
U, s2, Vh = np.linalg.svd(Js)
g = U.T @ Fs
print('GN step sizes along the last 30 singular directions (|u_i.F| / s_i): ' + ' '.join('%.0e' % abs(g[i] / s2[i]) if s2[i] > 1e-14 * s2[0] else 'junk' for i in range(54, 84)))
