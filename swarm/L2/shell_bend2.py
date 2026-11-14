"""L2 SECOND ORDER (see shell_bend.py) (pivot, report lead 8): first-order bending of the twisted elliptic pinch on a SHELL (no axis), (W) only.

Closed-line coordinates (rho, th, s): th = poloidal angle along the closed lines, s = arclength of a curve c(s),
X = c(s) + x_t t + x_1 n1 + x_2 n2 in a Bishop frame of c with curvature eps*kap (planar circle: dn1/ds = -eps kap t,
dt/ds = eps kap n1, n2 const). Zeroth order: straight twisted pinch (x_1, x_2) = R_alpha(s) (a rho cos th, b rho sin th),
B = lam X_th, lam = 1, p' = -rho (a^2 + b^2). Equations (original form, W gauge):
  Q1 = d_s E,  Q2 = d_th g_ths - d_s E,  Q3 = d_th Jac,  Q4 = -[d_rho(lam E) - d_th(lam g_rho th)] lam - p'.
First order in eps: solve  J [Y, dlam] = - dR/deps  in least squares on a Chebyshev(rho in [r1, r2]) x Fourier(th) x
Fourier(s, period P) collocation grid, NO boundary conditions (shell). A residual at round-off/spectral level means
the bending is solvable at first order; a resolved floor means an obstruction (as A04's curvature lock at an axis).
usage: shell_bend2.py Nr Nth Ns alpha1 [m] [r1 r2]    alpha(s) = alpha1 sin(2 pi m s/P)
"""
import sys
import numpy as np
import jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)

Nr, Nt, Ns = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
al1 = float(sys.argv[4]); m = int(sys.argv[5]) if len(sys.argv) > 5 else 1
r1, r2 = (float(sys.argv[6]), float(sys.argv[7])) if len(sys.argv) > 7 else (0.5, 1.0)
a, b, kap, P = 1.2, 0.8, 1.0, 2 * np.pi

# grids and differentiation matrices
k = np.arange(Nr); xc = np.cos(np.pi * k / (Nr - 1))
cc = np.ones(Nr); cc[0] = cc[-1] = 2; cc = cc * (-1) ** k
X = np.tile(xc, (Nr, 1)).T; dX = X - X.T
Dc = np.outer(cc, 1 / cc) / (dX + np.eye(Nr)); Dc = Dc - np.diag(Dc.sum(axis=1))
rho = r1 + (r2 - r1) * (xc + 1) / 2; Dr = Dc * 2 / (r2 - r1)
def fourier_D(N, L):
    h = L / N; j = np.arange(N); D = np.zeros((N, N))
    for i in range(N):
        for l in range(N):
            if i != l:
                D[i, l] = 0.5 * (-1) ** (i - l) / np.tan((i - l) * h * np.pi / L) * (2 * np.pi / L)
    return D
th = 2 * np.pi * np.arange(Nt) / Nt; Dt = fourier_D(Nt, 2 * np.pi)
ss = P * np.arange(Ns) / Ns; Ds = fourier_D(Ns, P)
Dr, Dt, Ds = map(jnp.array, (Dr, Dt, Ds))
R_, T_, S_ = np.meshgrid(rho, th, ss, indexing='ij')
import os as _os
alpha = al1 * np.sin(2 * np.pi * m * S_ / P) + float(_os.environ.get('L2_UNIF', '0')) * S_
x10 = np.cos(alpha) * a * R_ * np.cos(T_) - np.sin(alpha) * b * R_ * np.sin(T_)
x20 = np.sin(alpha) * a * R_ * np.cos(T_) + np.cos(alpha) * b * R_ * np.sin(T_)
X0 = jnp.array(np.stack([0 * R_, x10, x20]))     # components (t, n1, n2)
rho_g = jnp.array(R_)
import os
LOCK = os.environ.get('L2_LOCK', '0') == '1'      # curvature vector rotating with the ellipse (A04 lock)
KV = float(os.environ.get('L2_KVAR', '0'))
K1 = jnp.array(kap * np.cos(alpha)) if LOCK else jnp.array(kap * (1 + KV * np.cos(2 * np.pi * S_ / P)))
K2 = jnp.array(kap * np.sin(alpha)) if LOCK else 0.0

dr = lambda F: jnp.einsum('ij,...jkl->...ikl', Dr, F)
dt = lambda F: jnp.einsum('ij,...kjl->...kil', Dt, F)
ds_ = lambda F: jnp.einsum('ij,...klj->...kli', Ds, F)


def residual(eps, Y1, l1, Y2, l2):
    x = X0 + eps * Y1 + eps**2 * Y2
    lam = 1.0 + eps * l1[:, None, None] + eps**2 * l2[:, None, None]
    xr, xt = dr(x), dt(x)
    d = ds_(x)
    k1, k2 = eps * K1, eps * K2
    xs = jnp.stack([1.0 + d[0] - k1 * x[1] - k2 * x[2], d[1] + k1 * x[0], d[2] + k2 * x[0]])
    dot = lambda u, v: jnp.sum(u * v, axis=0)
    E, gts, grt = dot(xt, xt), dot(xt, xs), dot(xr, xt)
    Jac = dot(xr, jnp.cross(xt, xs, axis=0))
    pprime = -rho_g * (a**2 + b**2)
    Q1 = ds_(E)
    Q2 = dt(lam * gts) - ds_(lam * E)
    Q3 = dt(lam * Jac)
    Q4 = -lam * (dr(lam * E) - dt(lam * grt)) - pprime
    return jnp.concatenate([q.ravel() for q in (Q1, Q2, Q3, Q4)])


n = 3 * Nr * Nt * Ns
sh = (3, Nr, Nt, Ns)
Z = jnp.zeros(sh); z = jnp.zeros(Nr)
lin1 = lambda v: jax.jvp(lambda e: residual(e, v[:n].reshape(sh), v[n:], Z, z), (0.0,), (1.0,))[1]
v0 = jnp.zeros(n + Nr)
L = np.asarray(jax.jacfwd(lin1)(v0))
rhs1 = -np.asarray(lin1(v0))
U, sv, Vt = np.linalg.svd(L, full_matrices=False)
keep = sv > 1e-11 * sv[0]
v1 = Vt[keep].T @ ((U[:, keep].T @ rhs1) / sv[keep])
res1 = L @ v1 - rhs1
Nnull = Vt[~keep].T if (~keep).any() else np.zeros((n + Nr, 0))
Nnull = np.concatenate([Nnull, np.linalg.svd(L, full_matrices=True)[2][len(sv):].T], axis=1) if L.shape[1] > L.shape[0] else Nnull
Ucok = U[:, ~keep]
print(f'first order: residual {np.linalg.norm(res1):.2e}, rank {keep.sum()}/{L.shape[1]}, null dim {Nnull.shape[1]}', flush=True)

def second_source(v):
    Y1, l1 = v[:n].reshape(sh), v[n:]
    f = lambda e: residual(e, Y1, l1, Z, z)
    g = lambda e: jax.jvp(f, (e,), (1.0,))[1]
    return 0.5 * jax.jvp(g, (0.0,), (1.0,))[1]     # (1/2) d^2/de^2 at e = 0 (Y2 = 0)

S2 = np.asarray(second_source(jnp.array(v1)))
# cokernel of L (complement of its range)
Ufull = np.linalg.svd(L, full_matrices=True)[0]
rk = int(keep.sum()); Ck = Ufull[:, rk:]
v2 = Vt[keep].T @ ((U[:, keep].T @ (-S2)) / sv[keep])
res2 = L @ v2 + S2
print(f'second order with min-norm Y1: residual {np.linalg.norm(res2):.3e} (|S2| {np.linalg.norm(S2):.2e}, '
      f'cokernel part {np.linalg.norm(Ck.T @ S2):.3e}, cokernel dim {Ck.shape[1]})', flush=True)
# use the first-order null space: minimise |Ck^T S2(v1 + N c)| over c (Gauss-Newton, S2 quadratic in c)
if Nnull.shape[1] > 0 and os.environ.get('L2_NULLOPT', '1') == '1':
    Nn = jnp.array(Nnull); v1j = jnp.array(v1); Ckj = jnp.array(Ck)
    F = jax.jit(lambda c: Ckj.T @ second_source(v1j + Nn @ c))
    JF = jax.jit(jax.jacfwd(lambda c: Ckj.T @ second_source(v1j + Nn @ c)))
    c = np.zeros(Nnull.shape[1])
    for it in range(25):
        r = np.asarray(F(jnp.array(c))); Jc = np.asarray(JF(jnp.array(c)))
        step = np.linalg.lstsq(Jc, -r, rcond=1e-10)[0]
        a_ = 1.0
        while a_ > 1e-4 and np.linalg.norm(np.asarray(F(jnp.array(c + a_ * step)))) > np.linalg.norm(r):
            a_ /= 2
        c = c + a_ * step
        nr = np.linalg.norm(np.asarray(F(jnp.array(c))))
        if it % 5 == 4 or nr < 1e-11:
            print(f'   null-space GN it {it}: cokernel residual {nr:.3e} (step {a_:.2g}, |c| {np.linalg.norm(c):.2e})', flush=True)
        if nr < 1e-11 or a_ <= 1e-4:
            break
