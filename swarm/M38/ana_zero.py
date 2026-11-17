"""M38 ana_zero: the zeros found by search.py (control runs): second jet, check with M36's JetSys at stage 10 (level 10
completed by least squares), half-turn parity about e_y (stellarator-symmetric jets of M18 have it), local dimension of
the zero set, extension to stage 11 (rho_11 of the 6-jet).   Usage: sw run M38 ana_zero.py runs/C3_w0_000.npz [...]"""
import gen  # noqa
import sys
import numpy as np
from gen import Gen
from solve import Solver
from rho import rho, dilation

files = [f for f in sys.argv[1:] if f.endswith('.npz')]
G = Gen(10); sv = Solver(G)
G11 = Gen(11)
low10 = np.array([G11.cinv[G11.S.ic[m]] if False else 0 for m in []])
# parity under sigma(x,y,z) = (-x, y, -z): chi odd, u_x, u_z even, u_y odd in (x,z) jointly
viol = np.zeros(G.N, dtype=bool)
for i in range(G.N):
    c = G.S.cols[G.cperm[i]]
    m = c[-1]; par = (m[0] + m[2]) % 2
    if c[0] == 'chi':
        viol[i] = (par == 0)
    else:
        viol[i] = (par == 1) if c[1] in (0, 2) else (par == 0)
# map of the stage-10 jet into Gen(11) ordering
key11 = {c: i for i, c in enumerate(G11.S.cols)}
map11 = np.array([G11.cinv[key11[G.S.cols[G.cperm[i]]]] for i in range(G.N)])
for fn in files:
    d = np.load(fn, allow_pickle=True)
    for i in np.nonzero(d['status'] == 'zero')[0]:
        aref = float(d['aref'][i]); G.set_chart(aref if aref > 0 else None)
        p = np.real(d['P'][i])
        X, q = G.build(p)
        inv = G.invariants(X)
        # complete level 10 by least squares and check ALL equations of M36's JetSys
        c10 = np.nonzero(G.lev == 10)[0]; r10 = np.nonzero(G.rlev == 10)[0]
        A10 = G.jac_full(X)[np.ix_(r10, c10)]
        x10, *_ = np.linalg.lstsq(A10, -G.residual(X)[r10], rcond=1e-11)
        Xf = X.copy(); Xf[c10] = x10
        R = G.S.residual(G.to_jetsys(Xf))
        lam = dilation(G, X, 9)
        wts = lam ** (-(G.S.rowlev - 1.0))
        F, J, _ = sv.fun(p, 10)
        s = np.linalg.svd(J, compute_uv=False)
        null = int((s < 1e-8 * s[0]).sum())
        par = np.linalg.norm((X * lam ** (-(G.lev - 1.0)))[viol]) / np.linalg.norm(X * lam ** (-(G.lev - 1.0)))
        X11 = np.zeros(G11.N); X11[map11] = Xf
        print('%s #%d: a %.4f H11 %+.4f H12 %+.4f H13 %+.1e H23 %+.4f theta %+.4f om %+.4f | G0 %+.1e W0 %+.4g |Q| %.3f lam %.2f'
              % (fn.split('/')[-1], i, inv['a'], inv['H11'], inv['H12'], inv['H13'], inv['H23'], p[5], inv['om'], inv['G0'], inv['W0'], abs(inv['Q']), lam))
        print('    max |R_M36| over all %d stage-10 equations (dilation-weighted): %.1e | nullity of the 84 x 84 Jacobian: %d (sv %.1e %.1e | %.1e)'
              % (len(R), np.abs(R * wts).max(), null, s[-null - 2], s[-null - 1], s[-null]))
        print('    half-turn about e_y: anti-invariant part / total = %.2e | rho_10 %.1e rho_11 %.2e (6-jet)'
              % (par, rho(G11, X11, 10, lam), rho(G11, X11, 11, lam)), flush=True)
        print('    anti-invariant fraction by level: ' + ' '.join('%d:%.0e' % (n, np.linalg.norm(Xf[viol & (G.lev == n)]) / np.linalg.norm(Xf[G.lev == n])) for n in range(2, 11)))
        # scaled Jacobian for the local dimension
        P = len(p); plev = np.concatenate([np.full(7, 2.0)] + [np.full(n + 5, float(n)) for n in range(3, 10)])
        Js = J * lam ** (plev - 1.0)[None, :]
        Js = Js / np.linalg.norm(Js, axis=1, keepdims=True)
        ss = np.linalg.svd(Js, compute_uv=False)
        print('    scaled Jacobian: smallest singular values (rel): ' + ' '.join('%.0e' % (x / ss[0]) for x in ss[-12:]))
