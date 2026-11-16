"""R5: inspect one start of torus_ode.py and try to extend the solution jet to higher order in t.
usage: torus_probe.py K N seed start mode N2 N3 ...   (reproduces start number `start` of `torus_ode.py K N * seed mode`)
"""
import sys, runpy
import numpy as np
from scipy.optimize import least_squares
np.set_printoptions(precision=2, linewidth=220, suppress=False)
K, N, seed, start = (int(a) for a in sys.argv[1:5]); mode = sys.argv[5]; Ns = [int(a) for a in sys.argv[6:]]
here = __file__.rsplit('/', 1)[0]

def load(n):
    sys.argv = ['torus_ode.py', str(K), str(n), '1', str(seed), mode, '4000']
    return runpy.run_path(here + '/torus_ode.py', run_name='torus_mod')

def report(ns, p, tag):
    r = ns['eqs'](p); g, det = ns['guards'](p)
    R, n = ns['R'], ns['N']
    Z = (ns['LZ'] @ p).reshape(R, n + 1); H = (ns['LH'] @ p).reshape(R, n + 1)
    M = np.concatenate([(ns['TZ'] @ p).reshape(R, n), (ns['TH'] @ p).reshape(R, n)])
    sv = np.linalg.svd(np.concatenate([M.real, M.imag]), compute_uv=False)
    print(f'[{tag}] N = {n}: max|eq| = {np.abs(r).max():.1e}, guards = {np.abs(g).max():.1e}, normalised torsion = {det:.3f}')
    print('   singular values of the B-harmonic Taylor matrix:', sv[:8])
    print('   |Z_k| Taylor coefficients (rows k = -K..K, columns t^0..):')
    print(np.abs(Z)[:, :min(n + 1, 10)])
    print('   |H_k| (rows k = 0..K):')
    print(np.abs(H)[K:, :min(n + 1, 10)])
    return np.abs(r).max()

ns = load(N)
rng = np.random.default_rng(seed)
for s in range(start + 1):
    p0 = (rng.normal(size=(ns['nrow'], N + 1))*(0.6**np.arange(N + 1))).ravel()
sol = least_squares(ns['fun'], p0, jac=ns['jacf'], method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=600)
p = sol.x
report(ns, p, 'reproduced')
for n2 in Ns:
    ns2 = load(n2)
    q0 = np.zeros((ns2['nrow'], n2 + 1)); q0[:, :p.reshape(ns['nrow'], -1).shape[1]] = p.reshape(ns['nrow'], -1)
    sol2 = least_squares(ns2['fun'], q0.ravel(), jac=ns2['jacf'], method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
    res = report(ns2, sol2.x, 'extended')
    low = np.abs(sol2.x.reshape(ns2['nrow'], -1)[:, :p.reshape(ns['nrow'], -1).shape[1]] - p.reshape(ns['nrow'], -1)).max()
    print(f'   change of the lower-order coefficients: {low:.1e}')
    ns, p = ns2, sol2.x
