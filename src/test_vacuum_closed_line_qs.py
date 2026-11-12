"""Quasisymmetry test of the exact non-symmetric vacuum field of O. E. Lopez (arXiv:2610.29921,
refs/vacuum_closed_line_field.tex): curl B = 0, div B = 0, every field line closed (iota = -1), nested tori
psi = Q(lambda, beta) around a closed axis.

The field is given through the coordinate map X(lambda, beta, phi) with field-line labels (lambda, beta) and
B = X_phi / |X_phi|^2.  Because every line is closed and there is no pressure, ANY function of the labels is a
flux function, so two questions are tested:
  1. with the paper's surfaces psi = Q: the usual two-term and triple-product residuals on a surface;
  2. with any surfaces psi(lambda, beta): weak quasisymmetry needs  det d(psi, |B|, B.grad|B|)/d(lambda, beta, phi) = 0,
     i.e.  a psi_lambda + b psi_beta = 0  with  (a, b) = (f_beta g_phi - f_phi g_beta, f_phi g_lambda - f_lambda g_phi),
     f = |B|, g = B.grad|B|.  A solution psi exists only if the direction of (a, b) does not depend on phi; the
     script prints sigma_2 / sigma_1 of the matrix of (a, b) over phi (0 = collinear = possible).
Result: not quasisymmetric for the paper's surfaces nor for any other choice.

Run:  .venv/bin/python src/test_vacuum_closed_line_qs.py
"""
import jax
import jax.numpy as jnp
import numpy as np

jax.config.update("jax_enable_x64", True)
LAM0, BET0 = 3 / 20, 1 / 50


def X(q):
    lam, beta, phi = q[0], q[1], q[2]
    u, v = jnp.sqrt(lam) * jnp.cos(phi), jnp.sqrt(lam) * jnp.sin(phi)
    z0 = u + 1j * v
    N = jnp.array([1 - z0**2, 1j * (1 + z0**2), 2 * z0])
    H = 2 * z0**2 + 2j * z0**3
    n = jnp.array([2 * u, 2 * v, lam - 1]) / (1 + lam)
    kappa = 4 * lam * u * (1 - v) / (1 + lam) ** 2
    return (jnp.real(H) * jnp.real(N) + jnp.imag(H) * jnp.imag(N)) / (1 + lam) ** 2 + (beta - kappa) * n


Q = lambda q: 900 * (q[0] - LAM0) ** 2 + 100 * (q[1] - BET0) ** 2
Jac = jax.jacfwd(X)


def Bq(q):
    xp = Jac(q)[:, 2]
    return xp / jnp.dot(xp, xp)


f = lambda q: jnp.linalg.norm(Bq(q))                                   # |B|
g = lambda q: jax.grad(f)(q)[2] / jnp.sum(Jac(q)[:, 2] ** 2)            # B.grad|B| = f_phi / |X_phi|^2
cgrad = lambda fun: (lambda q: jnp.linalg.solve(Jac(q).T, jax.grad(fun)(q)))


@jax.jit
@jax.vmap
def diag(q):
    Jq, B = Jac(q), Bq(q)
    dB = jnp.linalg.solve(Jq.T, jax.jacfwd(Bq)(q).T).T                  # dB[i, j] = d_j B_i
    J = jnp.array([dB[2, 1] - dB[1, 2], dB[0, 2] - dB[2, 0], dB[1, 0] - dB[0, 1]])
    gf, gg = jax.grad(f)(q), jax.grad(g)(q)
    gpsi, gB, gBB = cgrad(Q)(q), cgrad(f)(q), cgrad(g)(q)
    return dict(div=jnp.trace(dB), curl=jnp.linalg.norm(J) / jnp.linalg.norm(dB), modB=f(q),
                BgB=g(q), BxpsigB=jnp.dot(jnp.cross(B, gpsi), gB),
                triple=jnp.dot(jnp.cross(gpsi, gB), gBB) / (jnp.linalg.norm(gpsi) * jnp.linalg.norm(gB) * jnp.linalg.norm(gBB)),
                ab=jnp.array([gf[1] * gg[2] - gf[2] * gg[1], gf[2] * gg[0] - gf[0] * gg[2]]))


if __name__ == "__main__":
    phi = (np.arange(64) + 0.3) * 2 * np.pi / 64
    print("== 1. the paper's surfaces psi = Q(lambda, beta) ==")
    for Q0 in (9 / 64, 49 / 64):
        th = (np.arange(24) + 0.4) * 2 * np.pi / 24
        lam, bet = LAM0 + np.sqrt(Q0) * np.cos(th) / 30, BET0 + np.sqrt(Q0) * np.sin(th) / 10
        q = jnp.asarray([(l, b, p) for l, b in zip(lam, bet) for p in phi])
        d = diag(q)
        y, x = d["BxpsigB"], d["BgB"]
        F = jnp.dot(x, y) / jnp.dot(x, x)
        print(f"Q={Q0:.4f}: div={float(jnp.max(jnp.abs(d['div']))):.1e} |curl|/|grad B|={float(jnp.max(d['curl'])):.1e} "
              f"Bvar={float(jnp.ptp(d['modB']) / jnp.mean(d['modB'])):.3f} "
              f"two-term={float(jnp.linalg.norm(y - F * x) / jnp.linalg.norm(y)):.3e} "
              f"triple={float(jnp.sqrt(jnp.mean(d['triple'] ** 2))):.3e}")
    print("== 2. any surfaces psi(lambda, beta): collinearity of (a, b) over phi on single field lines ==")
    for lam, bet in [(LAM0, BET0), (151 / 1040, -19 / 1300), (433 / 3120, 131 / 1300), (0.16, 0.05), (0.13, 0.0)]:
        d = diag(jnp.asarray([(lam, bet, p) for p in phi]))
        sv = np.linalg.svd(np.asarray(d["ab"]), compute_uv=False)
        print(f"line (lambda, beta)=({lam:.4f}, {bet:+.4f}): Q={float(Q(jnp.array([lam, bet, 0.0]))):.3f} "
              f"sigma2/sigma1={sv[1] / sv[0]:.3e}")
