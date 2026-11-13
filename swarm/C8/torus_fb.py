"""Compactly supported, non-isodynamic, axisymmetric equilibrium in a solid torus (B Lipschitz, B = 0 outside).

Model (NOTES R6, k = 0, g = 1):   Delta* psi + b R^2 psi = beta R^2 - 1   inside Gamma,
                                  psi = 0 and grad psi = 0 on Gamma (free boundary), psi > 0 inside,
profiles p = -beta psi + b psi^2/2,  F^2 = 2 psi,  B = grad psi x grad phi + F grad phi,  B = 0 outside.
Unknowns: Chebyshev coefficients of psi on a box, Gamma: r = rho(theta) = sum rho_m cos(m theta) about (1, 0)
with rho_1 = 0 (gauge fixing R_c = 1), and beta (hoop-force balance). Gauss-Newton on collocation residuals.

usage: torus_fb.py [aspect] [degree] [M]
"""
import sys, json
import numpy as np
import jax, jax.numpy as jnp
from scipy.special import j0, jn_zeros

jax.config.update("jax_enable_x64", True)

A = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
N = int(sys.argv[2]) if len(sys.argv) > 2 else 20
M = int(sys.argv[3]) if len(sys.argv) > 3 else 8
j11 = jn_zeros(1, 1)[0]
b = (j11 * A) ** 2            # planar limit: k_e^2 = b R0^2 with R0 = 1, a = j11/k_e = 1/A
a0 = 1.0 / A
L = 1.35 * a0                 # half-width of the Chebyshev box
nz = N // 2 + 1               # even Chebyshev degrees in Z
ncoef = (N + 1) * nz


def jac_chunked(fun, u, chunk=40):
    """Dense Jacobian by forward mode in chunks of tangent vectors (keeps memory bounded)."""
    n = u.size
    push = jax.jit(jax.vmap(lambda t: jax.jvp(fun, (u,), (t,))[1]))
    eye = np.eye(n)
    cols = [np.asarray(push(jnp.asarray(eye[i:i + chunk]))) for i in range(0, n, chunk)]
    return np.concatenate(cols, axis=0).T


def cheb(x, n):
    T = [jnp.ones_like(x), x]
    for _ in range(2, n + 1):
        T.append(2 * x * T[-1] - T[-2])
    return jnp.stack(T[: n + 1])


def psi_fun(C, R, Z):
    Tx = cheb((R - 1.0) / L, N)
    Tz = cheb(Z / L, N)[::2]
    return Tx @ C.reshape(N + 1, nz) @ Tz


def pde(C, beta, R, Z):
    g = jax.grad(psi_fun, argnums=(1, 2))
    pR = lambda R_, Z_: g(C, R_, Z_)[0]
    pZ = lambda R_, Z_: g(C, R_, Z_)[1]
    pRR = jax.grad(pR, 0)(R, Z)
    pZZ = jax.grad(pZ, 1)(R, Z)
    return pRR - pR(R, Z) / R + pZZ + b * R**2 * psi_fun(C, R, Z) - beta * R**2 + 1.0


def unpack(u):
    C = u[:ncoef]
    rho_m = jnp.concatenate([u[ncoef:ncoef + 1], jnp.zeros(1), u[ncoef + 1:ncoef + M]])  # rho_1 = 0
    return C, rho_m, u[-1]


def rho_of(rho_m, th):
    return jnp.cos(jnp.outer(th, jnp.arange(M + 1))) @ rho_m


def residual(u, s_pts, th_pts, th_b):
    C, rho_m, beta = unpack(u)
    rho = rho_of(rho_m, th_pts)
    R = 1.0 + jnp.outer(s_pts, rho * jnp.cos(th_pts)).ravel()
    Z = jnp.outer(s_pts, rho * jnp.sin(th_pts)).ravel()
    r_pde = jax.vmap(lambda R_, Z_: pde(C, beta, R_, Z_))(R, Z)
    rb = rho_of(rho_m, th_b)
    Rb, Zb = 1.0 + rb * jnp.cos(th_b), rb * jnp.sin(th_b)
    val = jax.vmap(lambda R_, Z_: psi_fun(C, R_, Z_))(Rb, Zb)
    gR, gZ = jax.vmap(lambda R_, Z_: jax.grad(psi_fun, argnums=(1, 2))(C, R_, Z_))(Rb, Zb)
    return jnp.concatenate([r_pde, b * val, b * a0 * gR, b * a0 * gZ])


def main():
    ns, nth, nb = N + 6, 2 * N + 4, 3 * N
    s_pts = jnp.asarray(0.5 * (1 - np.cos(np.pi * (np.arange(ns) + 0.5) / ns)) * 1.08)   # slightly beyond Gamma
    th_pts = jnp.asarray(np.pi * (np.arange(nth) + 0.5) / nth)
    th_b = jnp.asarray(np.pi * (np.arange(nb) + 0.5) / nb)
    # initial guess: planar disc solution, c = beta - 1 = 4
    ke = np.sqrt(b)
    xs = np.cos(np.pi * (np.arange(60) + 0.5) / 60)
    X, Zg = np.meshgrid(xs, xs, indexing="ij")
    rr = L * np.sqrt(X**2 + Zg**2)
    psi0 = 4.0 / ke**2 * (1 - j0(ke * rr) / j0(j11))
    Vx = np.polynomial.chebyshev.chebvander(xs, N)
    Vz = np.polynomial.chebyshev.chebvander(xs, N)[:, ::2]
    Vand = np.einsum("ik,jl->ijkl", Vx, Vz).reshape(60 * 60, ncoef)
    C0 = np.linalg.lstsq(Vand, psi0.ravel(), rcond=None)[0]
    u = jnp.asarray(np.concatenate([C0, [a0], np.zeros(M - 1), [5.0]]))
    f = jax.jit(lambda u_: residual(u_, s_pts, th_pts, th_b))
    for it in range(int(sys.argv[4]) if len(sys.argv) > 4 else 8):
        r = np.asarray(f(u))
        Jm = jac_chunked(lambda u_: residual(u_, s_pts, th_pts, th_b), u)
        du = np.linalg.lstsq(Jm, -r, rcond=1e-13)[0]
        u = u + jnp.asarray(du)
        nr = np.linalg.norm(r) / np.sqrt(r.size)
        print(f"it {it:2d} rms residual {nr:.3e} |du| {np.linalg.norm(du):.2e}", flush=True)
        if np.linalg.norm(du) < 1e-13:
            break
    C, rho_m, beta = unpack(u)
    # independent check on a fine boundary grid and interior grid
    thf = jnp.asarray(np.linspace(0, np.pi, 401))
    rb = rho_of(rho_m, thf)
    Rb, Zb = 1.0 + rb * jnp.cos(thf), rb * jnp.sin(thf)
    val = jax.vmap(lambda R_, Z_: psi_fun(C, R_, Z_))(Rb, Zb)
    gR, gZ = jax.vmap(lambda R_, Z_: jax.grad(psi_fun, argnums=(1, 2))(C, R_, Z_))(Rb, Zb)
    sf = jnp.asarray(np.linspace(0.02, 1.0, 60))
    Rf = 1.0 + jnp.outer(sf, rb * jnp.cos(thf)).ravel()
    Zf = jnp.outer(sf, rb * jnp.sin(thf)).ravel()
    rp = jax.vmap(lambda R_, Z_: pde(C, beta, R_, Z_))(Rf, Zf)
    ps = jax.vmap(lambda R_, Z_: psi_fun(C, R_, Z_))(Rf, Zf)
    psimax = float(jnp.max(ps))
    out = dict(aspect=A, b=b, degree=N, M=M, beta=float(beta), rho_m=[float(x) for x in rho_m],
               psi_max=psimax, psi_min_inside=float(jnp.min(ps)),
               bc_psi_rel=float(jnp.max(jnp.abs(val)) / psimax),
               bc_grad_rel=float(jnp.max(jnp.sqrt(gR**2 + gZ**2)) * a0 / psimax),
               pde_res_max=float(jnp.max(jnp.abs(rp))))
    print(json.dumps(out, indent=1))
    np.savez(f"swarm/C8/torus_A{A:g}_N{N}.npz", C=np.asarray(C), rho_m=np.asarray(rho_m), beta=float(beta),
             b=b, L=L, N=N, M=M)
    with open(f"swarm/C8/torus_A{A:g}_N{N}.json", "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
