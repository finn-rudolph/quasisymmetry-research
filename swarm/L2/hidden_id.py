"""L2: test for identities that hold only on the solution set (involutivity) at the first overdetermined order.

At a Galerkin solution x* of the tower through order 3 + Phi_4, extend by the order-4 field X_4 (linear solve),
take T = tangent space of the solution set of {orders <= 4 equations} (null space of their Jacobian) and the map
M = dPhi_5 restricted to T. Compare rank(M) with the same construction at a random point (generic rank).
A rank drop at the solution would signal an identity on the solution set (the count could then be beaten).
usage: hidden_id.py x3.npy nf     (x3 = Galerkin solution of N=3 + Phi_4 at this nf)
"""
import sys, os
import numpy as np
import jax, jax.numpy as jnp
from tower import Tower, regroup

fn, nf = sys.argv[1], int(sys.argv[2])
tw3 = Tower(3, nf)
x3 = np.load(fn)
C3, _ = tw3.unpack(jnp.array(x3)); lam3 = np.asarray(x3[tw3.offs[-1]:])
twA = Tower(4, nf, extra_phi=False)
twB = Tower(4, nf, extra_phi=True)
xA = twA.pack(regroup(twA, [np.asarray(c) for c in C3]), np.concatenate([lam3, [0.0]]))


def jac(tw, x, CH=96):
    x = jnp.array(x)
    @jax.jit
    def jchunk(V):
        _, fj = jax.linearize(tw.residual, x)
        return jax.vmap(fj)(V)
    cols = []
    for i0 in range(0, tw.nx, CH):
        i1 = min(tw.nx, i0 + CH)
        V = jnp.zeros((CH, tw.nx)).at[jnp.arange(i1 - i0), jnp.arange(i0, i1)].set(1.0)
        cols.append(np.asarray(jchunk(V))[:i1 - i0].T)
    return np.concatenate(cols, axis=1)


def phi_rows(tw, x):
    r, groups = tw.residual(jnp.array(x), with_groups=True)
    i = 0
    for name, n in groups:
        if name.startswith('phi'):
            return slice(i, i + n), np.asarray(r)[i:i + n]
        i += n


def analyse(x, label):
    rA = np.asarray(twA.residual(jnp.array(x)))
    JA = jac(twA, x)
    s = np.linalg.svd(JA, compute_uv=False)
    U, s, Vt = np.linalg.svd(JA, full_matrices=True)
    tol = 1e-9 * s[0]
    rk = int(np.sum(s > tol))
    T = Vt[rk:].T                                  # null space of the order<=4 equations
    JB = jac(twB, x)
    sl, rphi = phi_rows(twB, x)
    M = JB[sl] @ T
    sm = np.linalg.svd(M, compute_uv=False)
    rkM = int(np.sum(sm > 1e-9 * max(sm[0], 1e-300)))
    print(f'{label}: |R_A| = {np.linalg.norm(rA):.2e}, rank J_A = {rk}/{JA.shape[1]} (gap {s[rk-1]/max(s[rk],1e-300):.1e}), '
          f'dim T = {T.shape[1]}, Phi_5 rows = {M.shape[0]}, rank M = {rkM} '
          f'(sv around cut: {sm[max(rkM-2,0):rkM+2]}), |Phi_5| = {np.linalg.norm(rphi):.2e}', flush=True)
    return rkM


# 1. complete x* by the order-4 linear solve (lower orders fixed)
idx4 = np.r_[twA.offs[4]:twA.offs[5], twA.offs[-1]:twA.nx]
for it in range(3):
    JA = jac(twA, xA)
    rA = np.asarray(twA.residual(jnp.array(xA)))
    dx = np.linalg.lstsq(JA[:, idx4], -rA, rcond=1e-12)[0]
    xA[idx4] += dx
print('after order-4 solve: |R_A| =', f'{np.linalg.norm(np.asarray(twA.residual(jnp.array(xA)))):.2e}', flush=True)
r_sol = analyse(xA, 'solution point')
rng = np.random.default_rng(3)
xr = xA + 0.05 * rng.normal(size=xA.size) * (np.abs(xA) + 0.1)
r_rand = analyse(xr, 'random nearby point')
print(f'RESULT nf={nf}: rank(dPhi_5 on T) at solution {r_sol}, at random point {r_rand}')
