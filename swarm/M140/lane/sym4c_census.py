"""Census of the complex points of Z_4^sigma found by zsymc runs (runs/zsymc_seed*.json, J = 4 rows), together with
the real ones (runs/sym4_all_mp.json, sym4_new_mp.json): distinct up to complex conjugation (the equations are real,
so conjugate points are both solutions); at each, the ninth equation (order 5, (M_5(AAA) - M_5(BBB)) / 2i) scaled by
its gradient norm, |Da|, |det A0| and D^2 k. A zero there would be a point of Z_5^sigma (excess, symmetric (E_5) false)."""
import json, glob
import numpy as np
import zsymc

pts = []
for f in sorted(glob.glob('swarm/M140/lane/runs/zsymc_seed*.json')):
    for r in json.load(open(f)):
        if r['J'] == 4:
            pts.append(np.array([complex(a, b) for a, b in r['y']]))
for f in ('swarm/M140/lane/runs/sym4_all_mp.json', 'swarm/M140/lane/runs/sym4_new_mp.json'):
    for r in json.load(open(f)):
        y = np.array([float(v) for v in r['y']])
        # zsym's real coordinates: (log kappa, beta, rho, log(-hF), hFF, omF, lFF, lGG) -> zsymc's
        pts.append(np.array([np.exp(y[0]), y[1], y[2], -np.exp(y[3]), y[4], y[5], y[6], y[7]], dtype=complex))
uniq = []
for y in pts:
    if all(min(np.abs(y - u).max(), np.abs(y.conj() - u).max()) > 1e-6 * (1 + np.abs(u).max()) for u in uniq):
        uniq.append(y)
Y = np.array(uniq)
F4 = zsymc.residuals(Y, 4)
n = 8
h = 1e-7 * np.maximum(1.0, np.abs(Y))
Z = np.repeat(Y[:, None, :], n + 1, axis=1)
for i in range(n):
    Z[:, i + 1, i] += h[:, i]
F5all = zsymc.residuals(Z.reshape(-1, n), 5).reshape(len(Y), n + 1, -1)
F5 = F5all[:, 0]
Jm = np.transpose((F5all[:, 1:] - F5[:, None, :]) / h[:, :, None], (0, 2, 1))
rn = np.linalg.norm(Jm, axis=2)
e9 = np.abs(F5[:, 8]) / rn[:, 8]
F, A, out = zsymc.residuals(Y, 4, full=True)
sv = np.array([np.linalg.svd(Jm[i, :8] / rn[i, :8, None], compute_uv=False)[-1] for i in range(len(Y))])
real = np.abs(Y.imag).max(axis=1) < 1e-8
print('%d points found (%d with conjugates merged), real %d' % (len(pts), len(Y), real.sum()))
for i in np.argsort(e9):
    print('  order-5 scaled %.2e | order<=4 scaled %.1e | min sv %.1e | |Da| %.2e |det A0| %.1e | D2k %s | real %s' % (
        e9[i], np.abs(F5[i, :8] / rn[i, :8]).max(), sv[i], abs(out['Da'][i]), abs(out['detA0'][i]),
        np.round(2 * out['k'][i, 2], 4), real[i]))
print('min over points of the scaled order-5 equation: %.2e' % e9.min())
print('min |Da| %.2e, min |det A0| %.2e, min sv of scaled order<=4 Jacobian %.1e' % (
    np.abs(out['Da']).min(), np.abs(out['detA0']).min(), sv.min()))
