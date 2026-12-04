"""Refine float Z_J points in 40-digit arithmetic (Newton with the float Jacobian, residuals in mpmath).
Usage: refine_mp.py <runs json> <J> [indices...]"""
import sys, json, time
import numpy as np
import mpmath as mp
import zj, series_mp as sm

rows = [r for r in json.load(open(sys.argv[1])) if r['J'] == int(sys.argv[2])]
J = int(sys.argv[2])
idx = [int(a) for a in sys.argv[3:]] or range(len(rows))
out = []
for i in idx:
    z = np.array(rows[i]['z'])
    F, Jm = zj.jacobian(z[None, :], J)
    rn = np.linalg.norm(Jm[0], axis=1)
    Js = Jm[0] / rn[:, None]
    sv = np.linalg.svd(Js, compute_uv=False)
    zm = [mp.mpf(float(x)) for x in z]
    hist = []
    for it in range(4):
        t0 = time.time()
        cols, o = sm.residuals_mp(zm, J)
        Fs = np.array([float(c) for c in cols]) / rn
        r = float(np.linalg.norm(Fs))
        hist.append(r)
        print('pt %d it %d scaled residual %.3e (%.0f s)' % (i, it, r, time.time() - t0), flush=True)
        if r < 1e-30:
            break
        step = np.linalg.lstsq(Js, -Fs, rcond=None)[0]
        zm = [a + mp.mpf(float(s)) for a, s in zip(zm, step)]
    D2k = 2 * o['k'][0, 2].real
    D3k = 6 * o['k'][0, 3].real
    shift = max(abs(float(a) - b) for a, b in zip(zm, z))
    print('pt %d: D2k = %s  D3k = %s  hF = %s  |Da| = %s  shift from float point %.1e  sing. values of scaled '
          'Jacobian: max %.2e min %.2e' % (i, mp.nstr(D2k, 15), mp.nstr(D3k, 10), mp.nstr(-mp.exp(zm[7]), 12),
                                           mp.nstr(abs(o['Da'][0]), 8), shift, sv[0], sv[-1]), flush=True)
    out.append(dict(i=i, J=J, z=[mp.nstr(a, 35) for a in zm], residual_history=hist, D2k=mp.nstr(D2k, 30),
                    D3k=mp.nstr(D3k, 20), smin=float(sv[-1]), smax=float(sv[0])))
json.dump(out, open(sys.argv[1].replace('.json', '_mp_J%d.json' % J), 'w'), indent=1)
