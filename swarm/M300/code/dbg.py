import sys, time
import numpy as np
sys.path.insert(0, 'swarm/M300/code')
import eng, pts, search as S
z = pts.conic()[0]
w0 = S.to_k1([float(v) for v in z])
r, kn, xi = S.F(w0[None], 8, False)
J = S.jac(w0[None], r, 8, False)[0]
print('xi_2m at conic', r[0])
print('row norms', np.sqrt(np.sum(J**2, axis=1)))
D = 1/np.sqrt(np.sum(J**2, axis=1))
print('sv row-scaled', np.linalg.svd(J*D[:, None], compute_uv=False))
for h in (1e-5, 1e-6, 1e-7):
    Jh = S.jac(w0[None], r, 8, False, h=h)[0]
    print('h', h, 'sv', np.linalg.svd(Jh*D[:, None], compute_uv=False)[-3:])
# 11 equations
r, kn, xi = S.F(w0[None], 11, False)
J = S.jac(w0[None], r, 11, False)[0]
D = 1/np.sqrt(np.sum(J**2, axis=1))
print('sv 11 rows', np.linalg.svd(J*D[:, None], compute_uv=False))
t = time.time(); S.F(np.repeat(w0[None], 1000, axis=0), 8, False); print('1000 evals N=16: %.2f s' % (time.time()-t))
rng = np.random.default_rng(0)
W = w0[None] + 1e-3 * rng.normal(size=(4, 8)) * np.maximum(np.abs(w0), 0.05)[None]
w, st, me = S.newton(W, deflate=False, verbose=True, iters=12)
print(st, me, np.max(np.abs(w - w0), axis=1))
