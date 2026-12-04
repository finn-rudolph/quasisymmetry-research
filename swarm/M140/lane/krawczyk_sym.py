"""Krawczyk certificate for a real Z_4^sigma point: the square 8 x 8 symmetric system (zsym.py's equations at J = 4)
in y = (log kappa, beta, rho, log(-hF), hFF, omF, lFF, lGG), embedded in zj's 14 coordinates with the
antisymmetric ones exactly 0. Usage: krawczyk_sym.py <sym mp json> <index> [r]"""
import sys, json, time
import numpy as np
import mpmath as mp
from mpmath import iv
import krawczyk as kr
import zsym

kr._patch_iv()
pts = json.load(open(sys.argv[1]))
p = pts[int(sys.argv[2])]
r = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-18
J = 4
mask = zsym.eq_mask(J)
yc = [mp.mpf(s) for s in p['y']]
yf = np.array([float(v) for v in yc])
h = 1e-7 * np.maximum(1, np.abs(yf))
Yp = np.repeat(yf[None], 9, 0)
for k in range(8):
    Yp[k + 1, k] += h[k]
F = zsym.residuals(Yp, J)
Jm = ((F[1:] - F[0]) / h[:, None]).T
Y = np.linalg.inv(Jm)
print('cond(J) %.2e' % np.linalg.cond(Jm), flush=True)
ns = kr.build_engine()
n = 8


def embed(ys, zero):
    z = [zero] * 14
    for k, idx in enumerate(zsym.SYMIDX):
        z[idx] = ys[k]
    return z


t0 = time.time()
zi = embed([iv.mpf(v) for v in yc], iv.mpf(0))
x0, consts = kr.state(zi, 6, lambda x: iv.exp(x))
cols, out = kr.residual_cols(ns, x0, consts, J)
Fc = [c.real for c, m in zip(cols, mask) if m]
Fa = [c.real for c, m in zip(cols, mask) if not m]
print('F(centre) (%.0f s): max |F| <= %s; automatic equations: max |.| <= %s' % (
    time.time() - t0, mp.nstr(max(abs(x).b for x in Fc), 5), mp.nstr(max(abs(x).b for x in Fa), 5)), flush=True)
t0 = time.time()
zero = iv.mpc(0, 0)
yd = []
for i in range(8):
    g = np.array([zero] * n, dtype=object)
    g[i] = iv.mpc(1, 0)
    yd.append(kr.D(iv.mpc(iv.mpf([yc[i] - r, yc[i] + r]), 0), g))
zd = embed(yd, kr.D(iv.mpc(0, 0), np.array([zero] * n, dtype=object)))
x0, consts = kr.state(zd, 6, kr.iexp_dual)
cols, out = kr.residual_cols(ns, x0, consts, J)
JX = [[c.g[j].real for j in range(n)] for c, m in zip(cols, mask) if m]
print('J(X) enclosed (%.0f s)' % (time.time() - t0), flush=True)
Ym = [[iv.mpf(float(Y[i, j])) for j in range(n)] for i in range(n)]
ok, worst = True, 0.0
for i in range(n):
    yF = sum((Ym[i][k] * Fc[k] for k in range(n)), iv.mpf(0))
    acc = iv.mpf(0)
    for j in range(n):
        cij = (iv.mpf(1) if i == j else iv.mpf(0)) - sum((Ym[i][k] * JX[k][j] for k in range(n)), iv.mpf(0))
        acc += cij * iv.mpf([-r, r])
    Ki = -yF + acc
    worst = max(worst, float(max(abs(Ki.a), abs(Ki.b))) / r)
    ok = ok and (Ki.a > -r and Ki.b < r)
print('Krawczyk: |K - yc| / r <= %.3e: %s' % (worst, 'CONTAINED (unique zero in Y)' if ok else 'NOT contained'), flush=True)
d2k = 2 * out['k'][0, 2].v.real
print('D^2 k over Y: [%s, %s]' % (mp.nstr(d2k.a, 18), mp.nstr(d2k.b, 18)), flush=True)
json.dump(dict(point=p['y'], r=r, contained=bool(ok), ratio=worst, D2k=[str(d2k.a), str(d2k.b)]),
          open(sys.argv[1].replace('.json', '_krawczyk%s.json' % sys.argv[2]), 'w'), indent=1)
