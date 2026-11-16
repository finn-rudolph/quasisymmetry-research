"""Numerical model of the reduced third-order vacuum system (float64, jax).

State y = (k0, k1, P0, P1, P2, T0, T1); constants c = (nu, b20, b11, b02, c30, c21, c12, c03, j2).
Flow: k0' = k1, k1' = Pinney, P0' = P1, P1' = P2, P2' = P3expr (C3-hat), T0' = T1, T1' = T2expr (Q2).
Constraint: Xi-hat(y; c) = 0 along the orbit.
"""
import numpy as np
import jax
jax.config.update('jax_enable_x64', True)
import jax.numpy as jnp
from xi_load import load

E, polys = load()
STATE = ['k0', 'k1', 'P0', 'P1', 'P2', 'T0', 'T1']
CONST = ['nu', 'b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'j2']
VARS = ['L', 'nui', 'Ti'] + STATE + CONST

def to_arrays(p, extra_zero=('P3',)):
    d = p.to_dict()
    co = np.array([float(c.p) / float(c.q) for c in d.values()])
    ex = np.zeros((len(d), len(VARS)), dtype=np.int64)
    for r, m in enumerate(d.keys()):
        for i, e in enumerate(m):
            if e:
                nm = E.names[i]
                assert nm in VARS, nm
                ex[r, VARS.index(nm)] = e
    return jnp.array(co), jnp.array(ex)

# C3hat = S*P3 + Cb
iP3 = E.idx['P3']
C3 = polys['C3hat']
lead, rest = {}, {}
for m, c in C3.to_dict().items():
    if m[iP3] == 1:
        mm = list(m); mm[iP3] = 0; lead[tuple(mm)] = c
    else:
        assert m[iP3] == 0
        rest[m] = c
S_poly = E.ctx.from_dict(lead); Cb_poly = E.ctx.from_dict(rest)
ARR = {'T2': to_arrays(polys['T2expr']), 'S': to_arrays(S_poly), 'Cb': to_arrays(Cb_poly), 'Xi': to_arrays(polys['Xihat'])}
MAXDEG = int(max(int(a[1].max()) for a in ARR.values()))

def peval(arr, x):
    co, ex = arr
    tab = x[:, None] ** jnp.arange(MAXDEG + 1)[None, :]          # [nvars, maxdeg+1]
    fac = jnp.take_along_axis(tab.T, ex, axis=0) if False else tab[jnp.arange(len(VARS))[None, :], ex]
    return jnp.sum(co * jnp.prod(fac, axis=1))

def full(y, c):
    k0, T0, nu = y[0], y[5], c[0]
    return jnp.concatenate([jnp.array([1.0 / k0, 1.0 / nu, 1.0 / T0]), y, c])

def rhs(y, c):
    x = full(y, c)
    k0, k1, P0, P1, P2, T0, T1 = y
    nu = c[0]
    L = 1.0 / k0
    pin = 2 * P0 * k1 - (P0 * P0 - P1 + nu * nu) * k0 + nu * nu * L ** 3 - 2 * nu * T0 * L
    P3 = -peval(ARR['Cb'], x) / peval(ARR['S'], x)
    T2 = peval(ARR['T2'], x)
    return jnp.array([k1, pin, P1, P2, P3, T1, T2])

def xi(y, c):
    return peval(ARR['Xi'], full(y, c))

def rk4(y, c, h, n):
    def step(y, _):
        k1 = rhs(y, c); k2 = rhs(y + 0.5 * h * k1, c); k3 = rhs(y + 0.5 * h * k2, c); k4 = rhs(y + h * k3, c)
        yn = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        return yn, yn
    _, ys = jax.lax.scan(step, y, None, length=n)
    return ys

def residual(y, c, delta=0.4, nstep=64, every=8):
    """Xi-hat sampled along the orbit on [-delta, delta] (including t = 0)."""
    h = delta / nstep
    yf = rk4(y, c, h, nstep)[every - 1::every]
    yb = rk4(y, c, -h, nstep)[every - 1::every]
    pts = jnp.concatenate([yb[::-1], y[None, :], yf])
    return jax.vmap(lambda p: xi(p, c))(pts)

if __name__ == '__main__':
    # check at X28's helical control: kappa = nu = 1, tau = -1, sigma = 0: P = 0, T = tau + nu = 0 (degenerate, T = 0)
    # use another helix: kappa = 3/2, sigma = 1/3, nu = 2/5
    from helix_lin import helix_point
    from fractions import Fraction as Fr
    free = {'b11': Fr(2), 'b02': Fr(1, 4), 'c21': Fr(4), 'c12': Fr(2, 3), 'c03': Fr(-2)}
    vals = helix_point(Fr(3, 2), Fr(1, 3), Fr(2, 5), free)
    f = lambda n: float(vals[n].p) / float(vals[n].q)
    kap, sig, nu, tau = f('k0'), f('s'), f('nu'), f('t0')
    y = jnp.array([kap, 0.0, -nu * sig, 0.0, 0.0, tau + nu / kap ** 2, 0.0])
    c = jnp.array([f(n) for n in CONST])
    print('helix: rhs =', np.array(rhs(y, c)))
    print('helix: xi =', float(xi(y, c)))
    yp = y + 1e-3 * jnp.array([1.0, 0.5, -0.3, 0.2, 0.1, -0.4, 0.7])
    r = residual(yp, c)
    print('perturbed: residual', np.array(r))
