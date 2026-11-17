"""M38 t15: check of the stabiliser Z2 x Z2 of the normal form (theorem.md) and of cover.py's sign vectors.
For a saved run: X -> m X and X -> tau X (tau = half-turn about e_y with (chi,u) -> (-chi,-u)) are again in normal
form with the same a, the unnormalised conditions q_n keep their norms, G0 and W0 change sign as stated, and the
normalised objective is unchanged.   Usage: sw run M38 t15_sym.py file.npz index"""
import gen  # noqa
import sys
import numpy as np
from gen import Gen
from solve import Solver
import cover

d = np.load(sys.argv[1], allow_pickle=True); ix = int(sys.argv[2])
G = Gen(10); sv = Solver(G, inv=(0.75, 0.25), sig=0.1, amax=4.0)
aref = float(d['aref'][ix]); G.set_chart(aref if aref > 0 else None)
p = np.real(d['P'][ix])
X, q = G.build(p)
sm = np.ones(G.N); stau = np.ones(G.N)
for i in range(G.N):
    c = G.S.cols[G.cperm[i]]; m = c[-1]
    isy = (c[0] == 'u' and c[1] == 1)
    sm[i] = (-1.0) ** (m[1] + (1 if isy else 0))
    stau[i] = (-1.0) ** (m[0] + m[2] + (1 if (c[0] == 'chi' or isy) else 0))
low = G.lev <= 5
print('cover.py sign vectors agree with the engine layout on the 160 low coefficients: m %s, tau %s'
      % (np.array_equal(sm[low], cover.SM), np.array_equal(stau[low], cover.ST)))
inv0 = G.invariants(X)
f0 = np.linalg.norm(sv.fun(p, 10, jac=False)[0])
print('original : a %.6f G0 %+.6f W0 %+.6f theta %+.4f | f^ %.6e | |q_n| %s'
      % (inv0['a'], inv0['G0'], inv0['W0'], p[5], f0, ' '.join('%.3e' % np.linalg.norm(v) for v in q)))
for name, sg in (('m', sm), ('tau', stau), ('m tau', sm * stau)):
    Xg = X * sg
    nf = abs(Xg[G.ic[(0, 0, 1)]] - 1) + abs(Xg[G.ic[(1, 0, 0)]]) + abs(Xg[G.ic[(0, 1, 0)]]) + abs(Xg[G.iu[1][(0, 0, 0)]]) + abs(Xg[G.iu[2][(0, 0, 0)]] - 1)
    pg = G.params_of(Xg, 9)
    Xb, qg = G.build(pg)
    inv = G.invariants(Xb)
    fg = np.linalg.norm(sv.fun(pg, 10, jac=False)[0])
    print('%-8s : a %.6f G0 %+.6f W0 %+.6f theta %+.4f | f^ %.6e | normal form defect %.0e, rebuild |dX|/|X| %.1e, max rel. change of |q_n| %.1e'
          % (name, inv['a'], inv['G0'], inv['W0'], pg[5], fg, nf, np.abs(Xb - Xg).max() / np.abs(Xg).max(),
             max(abs(np.linalg.norm(qg[k]) - np.linalg.norm(q[k])) / np.linalg.norm(q[k]) for k in range(len(q)))))
