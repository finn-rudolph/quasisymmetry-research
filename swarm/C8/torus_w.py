"""Regularity ladder for the compactly supported, non-isodynamic, axisymmetric torus (NOTES R11).

psi = h(w), w > 0 inside the free boundary Gamma, w = 0 on Gamma with grad w != 0, and
    B = h'(w) [ grad w x grad phi + sqrt(g/2) grad phi ],     p = p_out - int_0^w pi(s) d( h'(s)^2 / 2 ),
where w solves the DEGENERATE elliptic problem (one boundary condition, w smooth up to Gamma)
    mu(w) Delta* w + |grad w|^2 = R^2 pi(w) - g/2,   mu = h'/h'',   pi(w) = (beta - b w^2)/2,  g = 1.
   h = w^n       : mu = w/(n-1),  B ~ dist^(n-1)        (C^(n-2,1) across Gamma; n = 2 is the Lipschitz case)
   h' = exp(-w0/w): mu = w^2/w0,   B ~ exp(-w0/(c dist))  (C^infinity, flat on Gamma)
Unknowns: Chebyshev coefficients of w on a box, Gamma: r = rho(theta) about (1,0) with rho_1 = 0, and beta.
Stages are solved by continuation (homotopy in mu).

usage: torus_w.py aspect degree M stage [stage ...]     stage = pow:<n> | flat:<w0>
"""
import sys, json
import numpy as np
import jax, jax.numpy as jnp
from scipy.special import j0, jn_zeros
from qsdiag import make_diag, force_residual, qs_surface_metrics

jax.config.update("jax_enable_x64", True)
A, N, M = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
stages = sys.argv[4:]
j11 = jn_zeros(1, 1)[0]
b = (j11 * A) ** 2
a0 = 1.0 / A
L = 1.35 * a0
nz = N // 2 + 1
ncoef = (N + 1) * nz
GH = np.sqrt(0.5)                      # sqrt(g/2), g = 1


def parse(st):
    kind, val = st.split(":")
    return kind, float(val)


def mu_fun(st, w):
    kind, val = parse(st)
    return w / (val - 1.0) if kind == "pow" else w * w / val


def hp_fun(st, w):                     # h'(w), h''(w)
    kind, val = parse(st)
    if kind == "pow":
        return val * w ** (val - 1), val * (val - 1) * w ** (val - 2)
    e = jnp.exp(-val / w)
    return e, val / w**2 * e


def cheb(x, n):
    T = [jnp.ones_like(x), x]
    for _ in range(2, n + 1):
        T.append(2 * x * T[-1] - T[-2])
    return jnp.stack(T[: n + 1])


def w_fun(C, R, Z):
    return cheb((R - 1.0) / L, N) @ C.reshape(N + 1, nz) @ cheb(Z / L, N)[::2]


def pde(C, beta, R, Z, mu):
    g = jax.grad(w_fun, argnums=(1, 2))
    wR = lambda R_, Z_: g(C, R_, Z_)[0]
    wZ = lambda R_, Z_: g(C, R_, Z_)[1]
    w = w_fun(C, R, Z)
    lap = jax.grad(wR, 0)(R, Z) - wR(R, Z) / R + jax.grad(wZ, 1)(R, Z)
    return mu(w) * lap + wR(R, Z) ** 2 + wZ(R, Z) ** 2 - 0.5 * R**2 * (beta - b * w**2) + 0.5


def unpack(u):
    return u[:ncoef], jnp.concatenate([u[ncoef:ncoef + 1], jnp.zeros(1), u[ncoef + 1:ncoef + M]]), u[-1]


def rho_of(rho_m, th):
    return jnp.cos(jnp.outer(th, jnp.arange(M + 1))) @ rho_m


def residual(u, mu, s_pts, th_pts, th_b):
    C, rho_m, beta = unpack(u)
    rho = rho_of(rho_m, th_pts)
    R = 1.0 + jnp.outer(s_pts, rho * jnp.cos(th_pts)).ravel()
    Z = jnp.outer(s_pts, rho * jnp.sin(th_pts)).ravel()
    r_pde = jax.vmap(lambda R_, Z_: pde(C, beta, R_, Z_, mu))(R, Z)
    rb = rho_of(rho_m, th_b)
    val = jax.vmap(lambda R_, Z_: w_fun(C, R_, Z_))(1.0 + rb * jnp.cos(th_b), rb * jnp.sin(th_b))
    return jnp.concatenate([r_pde, jnp.sqrt(b) * val])


def jac_chunked(fun, u, chunk=40):
    push = jax.jit(jax.vmap(lambda t: jax.jvp(fun, (u,), (t,))[1]))
    eye = np.eye(u.size)
    return np.concatenate([np.asarray(push(jnp.asarray(eye[i:i + chunk]))) for i in range(0, u.size, chunk)], 0).T


def solve(u, mu, grids, iters=12, tol=1e-12, label=""):
    f = jax.jit(lambda u_: residual(u_, mu, *grids))
    nrm = lambda r_: np.linalg.norm(r_) / np.sqrt(r_.size)
    r = np.asarray(f(u))
    for it in range(iters):
        Jm = jac_chunked(lambda u_: residual(u_, mu, *grids), u)
        du = np.linalg.lstsq(Jm, -r, rcond=1e-13)[0]
        step = 1.0
        while step > 1e-3:
            rn = np.asarray(f(u + step * jnp.asarray(du)))
            if nrm(rn) < nrm(r):
                break
            step *= 0.5
        gain = nrm(r) / max(nrm(rn), 1e-300)
        u = u + step * jnp.asarray(du); r = rn
        print(f"  {label} it {it} rms {nrm(r):.2e} step {step:.3f}", flush=True)
        if nrm(r) < tol or gain < 1.05:
            break
    return u


def diagnostics(u, st):
    C, rho_m, beta = unpack(u)
    mu = lambda w: mu_fun(st, w)
    thf = jnp.asarray(np.linspace(0, np.pi, 301))
    rb = rho_of(rho_m, thf)
    Rb, Zb = 1.0 + rb * jnp.cos(thf), rb * jnp.sin(thf)
    wb = jax.vmap(lambda R_, Z_: w_fun(C, R_, Z_))(Rb, Zb)
    gR, gZ = jax.vmap(lambda R_, Z_: jax.grad(w_fun, argnums=(1, 2))(C, R_, Z_))(Rb, Zb)
    sf = jnp.asarray(np.linspace(0.02, 0.999, 50))
    Rf = 1.0 + jnp.outer(sf, rb * jnp.cos(thf)).ravel(); Zf = jnp.outer(sf, rb * jnp.sin(thf)).ravel()
    rp = jax.vmap(lambda R_, Z_: pde(C, beta, R_, Z_, mu))(Rf, Zf)
    wf = jax.vmap(lambda R_, Z_: w_fun(C, R_, Z_))(Rf, Zf)
    wmax = float(jnp.max(wf))
    out = dict(stage=st, aspect=A, degree=N, M=M, beta=float(beta), rho_m=[float(x) for x in rho_m[:6]],
               w_max=wmax, w_min_inside=float(jnp.min(wf)), bc_w_rel=float(jnp.max(jnp.abs(wb)) / wmax),
               pde_res_max=float(jnp.max(jnp.abs(rp))),
               bernoulli_res=float(jnp.max(jnp.abs(gR**2 + gZ**2 - 0.5 * Rb**2 * beta + 0.5))),
               gradw_boundary_min=float(jnp.min(jnp.sqrt(gR**2 + gZ**2))))

    # 3D field and qsdiag on surfaces w = const (label w, dp/dw = -pi h' h'')
    def Bf(x):
        R = jnp.sqrt(x[0] ** 2 + x[1] ** 2)
        w = w_fun(C, R, x[2]); wR, wZ = jax.grad(w_fun, argnums=(1, 2))(C, R, x[2])
        eR = jnp.array([x[0], x[1], 0.0]) / R; ephi = jnp.array([-x[1], x[0], 0.0]) / R; ez = jnp.array([0.0, 0.0, 1.0])
        return hp_fun(st, w)[0] * ((wR * ez - wZ * eR) / R + GH * ephi / R)
    wx = lambda x: w_fun(C, jnp.sqrt(x[0] ** 2 + x[1] ** 2), x[2])
    diag = make_diag(Bf, wx)
    Rg = np.linspace(1 - 0.3 * a0, 1 + 0.3 * a0, 1201)
    Rax = Rg[int(np.argmax(np.asarray(jax.vmap(lambda R_: w_fun(C, R_, 0.0))(jnp.asarray(Rg)))))]
    th = 2 * np.pi * (np.arange(36) + 0.5) / 36
    rmax = np.asarray(rho_of(rho_m, jnp.asarray(np.where(th > np.pi, 2 * np.pi - th, th)))) - (Rax - 1.0) * np.cos(th)
    fl = jax.jit(jax.vmap(lambda r_, t_, c_: w_fun(C, Rax + r_ * jnp.cos(t_), r_ * jnp.sin(t_)) - c_))
    out["surfaces"] = []
    for frac in (0.7, 0.3, 0.05):
        c = frac * wmax
        lo, hi = np.full(th.size, 1e-7), rmax.copy()
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            pos = np.asarray(fl(jnp.asarray(mid), jnp.asarray(th), jnp.full(th.size, c))) > 0
            lo = np.where(pos, mid, lo); hi = np.where(pos, hi, mid)
        r = 0.5 * (lo + hi); R, Z = Rax + r * np.cos(th), r * np.sin(th)
        phi = 2 * np.pi * np.arange(16) / 16
        pts = np.stack([np.outer(R, np.cos(phi)).ravel(), np.outer(R, np.sin(phi)).ravel(), np.outer(Z, np.ones(16)).ravel()], 1)
        d = diag(jnp.asarray(pts)); m = qs_surface_metrics(d)
        hp, hpp = hp_fun(st, c)
        out["surfaces"].append(dict(w_frac=frac, div=float(jnp.max(jnp.abs(d["div"])) / jnp.max(d["modB"]) * a0),
            force=force_residual(d, float(-0.5 * (beta - b * c**2) * hp * hpp)), two_term=m["two_term"],
            current=m["current"], Bvar=m["Bvar"], Bmax=float(jnp.max(d["modB"]))))
    return out


def main():
    ns, nth, nb = N + 6, 2 * N + 4, 3 * N
    s_pts = jnp.asarray(0.5 * (1 - np.cos(np.pi * (np.arange(ns) + 0.5) / ns)))        # inside Gamma only
    th_pts = jnp.asarray(np.pi * (np.arange(nth) + 0.5) / nth)
    th_b = jnp.asarray(np.pi * (np.arange(nb) + 0.5) / nb)
    grids = (s_pts, th_pts, th_b)
    # start: planar n = 2 solution, w = signed sqrt(psi0), psi0 = (4/ke^2)(1 - J0(ke r)/J0(j11))
    ke = np.sqrt(b)
    xs = np.cos(np.pi * (np.arange(60) + 0.5) / 60)
    X, Zg = np.meshgrid(xs, xs, indexing="ij")
    rr = L * np.sqrt(X**2 + Zg**2)
    w0 = np.sign(a0 - rr) * np.sqrt(np.maximum(4.0 / ke**2 * (1 - j0(ke * rr) / j0(j11)), 0.0))
    Vx = np.polynomial.chebyshev.chebvander(xs, N); Vz = Vx[:, ::2]
    msk = (rr < 1.25 * a0).ravel()
    Vand = np.einsum("ik,jl->ijkl", Vx, Vz).reshape(3600, ncoef)
    C0 = np.linalg.lstsq(Vand[msk], w0.ravel()[msk], rcond=1e-10)[0]
    u = jnp.asarray(np.concatenate([C0, [a0], np.zeros(M - 1), [5.0]]))
    prev = "pow:2"
    results = []
    for st in stages:
        nsub = 1 if st == prev else 4
        for k in range(1, nsub + 1):
            t = k / nsub
            mu = (lambda w, t=t, p=prev, s=st: (1 - t) * mu_fun(p, w) + t * mu_fun(s, w))
            u = solve(u, mu, grids, label=f"{st} t={t:.2f}")
        prev = st
        out = diagnostics(u, st)
        results.append(out)
        print(json.dumps(out), flush=True)
        C, rho_m, beta = unpack(u)
        np.savez(f"swarm/C8/torusw_A{A:g}_N{N}_{st.replace(':', '')}.npz", C=np.asarray(C), rho_m=np.asarray(rho_m),
                 beta=float(beta), b=b, L=L, N=N, M=M)
    with open(f"swarm/C8/torusw_A{A:g}_N{N}.json", "w") as fh:
        json.dump(results, fh, indent=1)


if __name__ == "__main__":
    main()
