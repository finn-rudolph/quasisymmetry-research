"""Validate jets3d class II (finite Fourier along B) on the axisymmetric iota=2 Solov'ev solution
x+iy = e^{is}(cos b e^{it} + sin b e^{-it}), z = -+(1/2) sin 2b sin 2t, r = sin^2(2b)/4."""
import math, numpy as np, jax, jax.numpy as jnp
from jets3d import J3
n = 4; S = J3(2, n, fix=False, cls=2, strong=True)
r0 = 0.03
for sgn in (1.0, -1.0):
    def coef(q):
        r, s = q[0] + r0, q[1]; b = 0.5 * jnp.arcsin(jnp.sqrt(4 * r)); cb, sb = jnp.cos(b), jnp.sin(b)
        x = jnp.array([0, (cb + sb) * jnp.cos(s), (sb - cb) * jnp.sin(s), 0, 0.0])
        y = jnp.array([0, (cb + sb) * jnp.sin(s), (cb - sb) * jnp.cos(s), 0, 0.0])
        z = jnp.array([0, 0, 0, 0, sgn * 0.5 * jnp.sin(2 * b)])
        return jnp.stack([x, y, z])
    ders = [coef]
    for i in range(n): ders.append(jax.jacfwd(ders[-1]))
    z0 = jnp.zeros(2); T = [np.asarray(d(z0)) for d in ders]          # T[k] has shape [3,5] + [2]*k
    th = np.zeros(S.nth); co = np.zeros((3, 5, len(S.mon)))
    for i, (a, b) in enumerate(S.mon):
        idx = (0,) * a + (1,) * b
        co[:, :, i] = T[a + b][(slice(None), slice(None)) + idx] / (math.factorial(a) * math.factorial(b))
    th[:S.ncoef] = co.ravel()
    r = np.asarray(S.res(jnp.asarray(th))); print("sign", sgn, "max|res|", np.abs(r).max(), S.diag(th))
