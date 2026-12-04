"""Refine symmetric Z_4 points in 40 digits; then the order-5 condition there (Im D^5 M(A,A,A)), scaled.
Usage: refine_sym_mp.py <zsym json> [J=4]"""
import sys, json, time
import numpy as np
import mpmath as mp
import zsym, series_mp as sm

rows = [r for r in json.load(open(sys.argv[1])) if r['J'] == 4]
J = 4
mask = zsym.eq_mask(J)
mask5 = zsym.eq_mask(5)
out = []
for i, r in enumerate(rows):
    y = np.array(r['y'])
    h = 1e-7 * np.maximum(1, np.abs(y))
    Y = np.repeat(y[None, :], 9, axis=0)
    for k in range(8):
        Y[k + 1, k] += h[k]
    F = zsym.residuals(Y, J)
    Jm = ((F[1:] - F[0]) / h[:, None]).T
    rn = np.linalg.norm(Jm, axis=1)
    Js = Jm / rn[:, None]
    sv = np.linalg.svd(Js, compute_uv=False)
    ym = [mp.mpf(float(v)) for v in y]
    for it in range(4):
        z = [mp.mpf(0)] * 14
        for k, idx in enumerate(zsym.SYMIDX):
            z[idx] = ym[k]
        cols, o = sm.residuals_mp(z, J)
        Fs = np.array([float(c) for c, m in zip(cols, mask) if m]) / rn
        res = float(np.linalg.norm(Fs))
        print('pt %d it %d scaled residual %.3e' % (i, it, res), flush=True)
        if res < 1e-30:
            break
        step = np.linalg.solve(Js, -Fs)
        ym = [a + mp.mpf(float(s)) for a, s in zip(ym, step)]
    D2k = 2 * o['k'][0, 2].real
    # order 5 at the refined point: the extra equation and its gradient scale (float Jacobian of the J=5 system)
    cols5, o5 = sm.residuals_mp(z, 5)
    F5 = [c for c, m in zip(cols5, mask5) if m]
    Y5 = np.repeat(np.array([float(v) for v in ym])[None, :], 9, axis=0)
    for k in range(8):
        Y5[k + 1, k] += h[k]
    G5 = zsym.residuals(Y5, 5)
    g5 = np.linalg.norm((G5[1:, -1] - G5[0, -1]) / h)
    print('pt %d: D2k = %s hF = %s |Da| = %s; order-5 equation scaled by its gradient: %.3e; '
          'singular values of scaled 8x8 Jacobian: %.2e .. %.2e' % (
              i, mp.nstr(D2k, 15), mp.nstr(-mp.exp(ym[3]), 12), mp.nstr(abs(o['Da'][0]), 8),
              float(F5[-1]) / g5, sv[0], sv[-1]), flush=True)
    out.append(dict(i=i, y=[mp.nstr(v, 35) for v in ym], D2k=mp.nstr(D2k, 25), res=res,
                    order5_scaled=float(F5[-1]) / g5, smin=float(sv[-1])))
json.dump(out, open(sys.argv[1].replace('.json', '_mp.json'), 'w'), indent=1)
