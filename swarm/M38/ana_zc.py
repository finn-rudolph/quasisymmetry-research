"""M38 ana_zc: complex zeros found by search.py --cplx 1.  The 5-jet (X5, chart-independent) is re-embedded: kernel
coordinates of levels 6..9 by the linear solve of vp.VP, then
 - complex invariants and M18's quadric (a^2+2)^2 s^2 + 4 (a^2+1) t^2 (complex locus where the first transfer drops rank),
 - ALL stage-10 equations of M36's JetSys (level 10 completed by least squares), complex arithmetic,
 - local dimension of the zero set (scaled Jacobian), extension to stage 11 (rho_11 of the 6-jet).
Usage: sw run M38 ana_zc.py runs/Z3_w0_001.npz [...] [--save prefix]"""
import gen  # noqa
import sys
import numpy as np
from gen import Gen
from solve import Solver
from vp import VP
from rho import rho, dilation

files = [f for f in sys.argv[1:] if f.endswith('.npz')]
save = sys.argv[sys.argv.index('--save') + 1] if '--save' in sys.argv else ''
G = Gen(10, cplx=True); sv = Solver(G, inv=(0.75, 0.25), sig=0.1, amax=4.0); v = VP(sv, 10)
G11 = Gen(11, cplx=True)
key11 = {c: i for i, c in enumerate(G11.S.cols)}
map11 = np.array([G11.cinv[key11[G.S.cols[G.cperm[i]]]] for i in range(G.N)])
fc = lambda z: '%.5f%+.5fi' % (z.real, z.imag)
low = np.nonzero(G.lev <= 5)[0]
for fn in files:
    d = np.load(fn, allow_pickle=True)
    for i in np.nonzero(d['f'] < 1e-9)[0]:
        X = np.zeros(G.N, dtype=complex); X[low] = d['X5'][i]
        a = X[G.ia]
        G.set_chart(complex(a))
        plow = G.params_of(X, 5)
        Fs, Jr, c, aux = v.eval(plow, np.zeros(v.nhigh, dtype=complex))
        print('   re-embedded 5-jet: |F^| = %.2e' % np.linalg.norm(Fs))
        r = v.lm(plow, c, maxit=60, ftol=1e-13, gtol=1e-12)
        plow, c = r['plow'], r['c']
        p = np.concatenate([plow, c])
        X, q = G.build(p)
        inv = G.invariants(X)
        s, t = inv['s'], inv['t']
        quad = (a ** 2 + 2) ** 2 * s ** 2 + 4 * (a ** 2 + 1) * t ** 2
        print('%s #%d: f^ (search) %.2e; polished: |F^| = %.2e (%s, %d it)' % (fn.split('/')[-1], i, d['f'][i], r['f'], r['status'], r['it']))
        print('   a %s  s %s  t %s  a^2+1 = %s' % (fc(inv['a']), fc(s), fc(t), fc(a * a + 1)))
        print('   H11 %s H12 %s H13 %s H23 %s om %s' % (fc(inv['H11']), fc(inv['H12']), fc(inv['H13']), fc(inv['H23']), fc(inv['om'])))
        print('   G0 %s  W0 %s  Q %s  |quadric| / |a^2+2|^2 = %.3f' % (fc(inv['G0']), fc(inv['W0']), fc(inv['Q']), abs(quad) / abs(a * a + 2) ** 2))
        c10 = np.nonzero(G.lev == 10)[0]; r10 = np.nonzero(G.rlev == 10)[0]
        A10 = G.jac_full(X)[np.ix_(r10, c10)]
        x10, *_ = np.linalg.lstsq(A10, -G.residual(X)[r10], rcond=1e-11)
        Xf = X.copy(); Xf[c10] = x10
        Xj = G.to_jetsys(Xf)
        S = G.S
        R = S.c0.astype(complex) + S.A @ Xj
        np.add.at(R, S.bil[:, 0], S.bil[:, 3] * Xj[S.bil[:, 1]] * Xj[S.bil[:, 2]])
        lam = dilation(G, X, 9)
        print('   max |R_M36| over all %d stage-10 equations (weights lam^-(level-1), lam = %.2f): %.1e; max |X| by level: %s'
              % (len(R), lam, np.abs(R * lam ** (-(S.rowlev - 1.0))).max(), ' '.join('%.0e' % np.abs(Xf[G.lev == n]).max() for n in range(2, 11))))
        F, J, _ = sv.fun(p, 10)
        plev = np.concatenate([np.full(7, 2.0)] + [np.full(n + 5, float(n)) for n in range(3, 10)])
        Js = J * lam ** (plev - 1.0)[None, :]
        Js = Js / np.linalg.norm(Js, axis=1, keepdims=True)
        ss = np.linalg.svd(Js, compute_uv=False)
        print('   scaled Jacobian, smallest singular values (rel): ' + ' '.join('%.0e' % (x / ss[0]) for x in ss[-12:]))
        X11 = np.zeros(G11.N, dtype=complex); X11[map11] = Xf
        print('   rho_10 %.1e  rho_11 %.2e (6-jet); imaginary part of the 5-jet / total %.3f'
              % (rho(G11, X11, 10, lam), rho(G11, X11, 11, lam), np.linalg.norm(X[low].imag) / np.linalg.norm(X[low])), flush=True)
        if save:
            np.save('%s_%d.npy' % (save, i), Xj)
