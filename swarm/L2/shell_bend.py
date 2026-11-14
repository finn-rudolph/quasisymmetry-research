"""L2 (pivot, report lead 8): first-order bending of the twisted elliptic pinch on a SHELL (no axis), (W) only.

Closed-line coordinates (rho, th, s): th = poloidal angle along the closed lines, s = arclength of a curve c(s),
X = c(s) + x_t t + x_1 n1 + x_2 n2 in a Bishop frame of c with curvature eps*kap (planar circle: dn1/ds = -eps kap t,
dt/ds = eps kap n1, n2 const). Zeroth order: straight twisted pinch (x_1, x_2) = R_alpha(s) (a rho cos th, b rho sin th),
B = lam X_th, lam = 1, p' = -rho (a^2 + b^2). Equations (original form, W gauge):
  Q1 = d_s E,  Q2 = d_th g_ths - d_s E,  Q3 = d_th Jac,  Q4 = -[d_rho(lam E) - d_th(lam g_rho th)] lam - p'.
First order in eps: solve  J [Y, dlam] = - dR/deps  in least squares on a Chebyshev(rho in [r1, r2]) x Fourier(th) x
Fourier(s, period P) collocation grid, NO boundary conditions (shell). A residual at round-off/spectral level means
the bending is solvable at first order; a resolved floor means an obstruction (as A04's curvature lock at an axis).
usage: shell_bend.py Nr Nth Ns alpha1 [m] [r1 r2]    alpha(s) = alpha1 sin(2 pi m s/P)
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


def residual(eps, Y, dlam):
    x = X0 + eps * Y
    lam = 1.0 + eps * dlam[:, None, None]
    xr, xt = dr(x), dt(x)
    d = ds_(x)
    k1, k2 = eps * K1, eps * K2
    xs = jnp.stack([1.0 + d[0] - k1 * x[1] - k2 * x[2], d[1] + k1 * x[0], d[2] + k2 * x[0]])
    dot = lambda u, v: jnp.sum(u * v, axis=0)
    E, gts, grt = dot(xt, xt), dot(xt, xs), dot(xr, xt)
    Jac = dot(xr, jnp.cross(xt, xs, axis=0))
    pprime = -rho_g * (a**2 + b**2)               # p fixed (defines rho); lam carries the first-order change
    Q1 = ds_(E)
    Q2 = dt(lam * gts) - ds_(lam * E)
    Q3 = dt(lam * Jac)
    Q4 = -lam * (dr(lam * E) - dt(lam * grt)) - pprime
    return jnp.concatenate([q.ravel() for q in (Q1, Q2, Q3, Q4)])


n = 3 * Nr * Nt * Ns
Y0 = jnp.zeros((3, Nr, Nt, Ns)); l0 = jnp.zeros(Nr)
r0 = residual(0.0, Y0, l0)
lin = lambda v: jax.jvp(lambda e: residual(e, v[:n].reshape(3, Nr, Nt, Ns), v[n:]), (0.0,), (1.0,))[1]
v0 = jnp.zeros(n + Nr)
rhs = -np.asarray(lin(v0))                         # curvature source (lin is affine in v)
Jm = np.asarray(jax.jacfwd(lin)(v0))
sol, *_ = np.linalg.lstsq(Jm, rhs, rcond=1e-11)
res = Jm @ sol - rhs
nb = Nr * Nt * Ns
parts = [np.linalg.norm(res[i * nb:(i + 1) * nb]) for i in range(4)]
print(f'lock={LOCK} Nr={Nr} Nth={Nt} Ns={Ns} alpha1={al1} m={m} shell [{r1},{r2}]: |R(0)| = {float(jnp.linalg.norm(r0)):.1e}, '
      f'|source| = {np.linalg.norm(rhs):.2e}, first-order residual = {np.linalg.norm(res):.3e} '
      f'(Q1 {parts[0]:.1e}, Q2 {parts[1]:.1e}, Q3 {parts[2]:.1e}, Q4 {parts[3]:.1e}), |Y| = {np.linalg.norm(sol):.2e}')
