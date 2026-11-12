"""Validate dp_solver on the axisymmetric iota=2 Solov'ev-type solution:
x+iy = e^{is}(cos b + sin b e^{ic}), z = (1/2) sin 2b sin c, tau = -1/2, r = sin^2(2b)/8 + const."""
import numpy as np, jax, jax.numpy as jnp, math
from dp_solver import DP, lm_solve
n = 4
modes = [(1, 0), (1, 1), (0, 1)]
dp = DP(modes, n)
r0 = 0.03
def coef(r):
    b = 0.5 * jnp.arcsin(jnp.sqrt(8 * r)); cb, sb = jnp.cos(b), jnp.sin(b)
    # basis order: 1, cos(1,0), sin(1,0), cos(1,1), sin(1,1), cos(0,1), sin(0,1)
    x = jnp.array([0, cb, 0, sb, 0, 0, 0.0]); y = jnp.array([0, 0, cb, 0, sb, 0, 0.0])
    z = jnp.array([0, 0, 0, 0, 0, 0, 0.5 * jnp.sin(2 * b)])
    return jnp.stack([x, y, z])
f = coef; ders = [f(r0)]
for i in range(1, n + 1):
    f = jax.jacfwd(f); ders.append(f(r0) / math.factorial(i))
co = [jnp.stack([d[a] for d in ders]) for a in range(3)]
for sgn in (1, -1):
    th = dp.pack(co, [-0.5] + [0.0] * n, [0.0] * n)
    if sgn < 0:   # orientation: flip z
        co2 = [co[0], co[1], -co[2]]; th = dp.pack(co2, [-0.5] + [0.0] * n, [0.0] * n)
    r = dp.res(th); print("orientation", sgn, "max |res| =", float(jnp.max(jnp.abs(r))), "n res", r.size, "n unk", th.size)
    print(dp.info(th))
