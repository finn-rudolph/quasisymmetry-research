"""Compactly supported, non-isodynamic, axisymmetric equilibrium in a toroidal SHELL (B Lipschitz, B = 0 on
both sides).

Model (NOTES R7, psi1 = 1):  Delta* psi + (P1 R^2 - k2) psi = -P0 R^2 - k2/2   between Gamma_in and Gamma_out,
    psi = 0, grad psi = 0 on Gamma_in;   psi = 1, grad psi = 0 on Gamma_out;   psi monotone in between,
profiles p = P0 psi + P1 psi^2/2,  F^2 = k2 psi (1 - psi),  B = grad psi x grad phi + F grad phi.
Polar coordinates (r, theta) about (R, Z) = (1, 0); Gamma_in: r = rin(theta) with rin_0 = a (given), rin_1 = 0
(gauge), Gamma_out: r = rout(theta). Given a and k2; unknown P0, P1, the two curves and psi.
psi = sum_m sum_n F_mn T_n(rhat) cos(m theta) on a fixed annulus slightly larger than the shell.

usage: shell_fb.py [a] [w] [Nr] [M] [iters]      (w = target width, sets k2 = (pi/w)^2/2)
"""
import sys, json
import numpy as np
import jax, jax.numpy as jnp
from scipy.special import j0, y0, j1, y1
from scipy.optimize import fsolve

jax.config.update("jax_enable_x64", True)

a = float(sys.argv[1]) if len(sys.argv) > 1 else 0.30
w = float(sys.argv[2]) if len(sys.argv) > 2 else 0.12
Nr = int(sys.argv[3]) if len(sys.argv) > 3 else 20
M = int(sys.argv[4]) if len(sys.argv) > 4 else 10
iters = int(sys.argv[5]) if len(sys.argv) > 5 else 10
sigma = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0   # F^2 = k2 psi (1-psi) (1 + sigma (2 psi - 1))
init = sys.argv[7] if len(sys.argv) > 7 else None           # npz of a converged run (same Nr, M) as start


def planar(a_, w_):
    """planar (cylinder) solution psi = c/ke^2 + al J0 + be Y0 on [a, a+w]; returns c, ke, al, be."""
    def eqs(v):
        c, ke, al, be = v
        b_ = a_ + w_
        return [c / ke**2 + al * j0(ke * a_) + be * y0(ke * a_), al * j1(ke * a_) + be * y1(ke * a_),
                al * j1(ke * b_) + be * y1(ke * b_), c / ke**2 + al * j0(ke * b_) + be * y0(ke * b_) - 1.0]
    ke0 = np.pi / w_
    return fsolve(eqs, [0.5 * ke0**2, ke0, 0.3, 0.3], xtol=1e-13)


def planar_k2(a_, w_):
    """hoop-force balance at leading order: int B_theta^2 r dr = 2 int B_z^2 r dr, B_z^2 = k2 psi (1 - psi)."""
    from scipy.integrate import quad
    c, ke, al, be = planar(a_, w_)
    ps = lambda r: c / ke**2 + al * j0(ke * r) + be * y0(ke * r)
    dps = lambda r: -ke * (al * j1(ke * r) + be * y1(ke * r))
    num = quad(lambda r: dps(r) ** 2 * r, a_, a_ + w_)[0]
    den = quad(lambda r: ps(r) * (1 - ps(r)) * r, a_, a_ + w_)[0]
    return num / (2 * den)


k2 = planar_k2(a, w)
r1, r2 = a - 0.25 * w, a + 1.35 * w
ncoef = (M + 1) * (Nr + 1)
nrho = (M - 1) + (M + 1)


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


def psi_fun(F, r, th):
    Tr = cheb((2 * r - r1 - r2) / (r2 - r1), Nr)
    return jnp.cos(th * jnp.arange(M + 1)) @ F.reshape(M + 1, Nr + 1) @ Tr


def pde(F, P0, P1, r, th):
    d = jax.grad(psi_fun, argnums=(1, 2))
    pr = lambda r_, t_: d(F, r_, t_)[0]
    pt = lambda r_, t_: d(F, r_, t_)[1]
    prr = jax.grad(pr, 0)(r, th)
    ptt = jax.grad(pt, 1)(r, th)
    R = 1.0 + r * jnp.cos(th)
    lap = prr + pr(r, th) / r + ptt / r**2 - (jnp.cos(th) * pr(r, th) - jnp.sin(th) * pt(r, th) / r) / R
    ps = psi_fun(F, r, th)
    G = 0.5 * k2 * ((1 - 2 * ps) * (1 + sigma * (2 * ps - 1)) + 2 * sigma * ps * (1 - ps))   # G = (F^2/2)'
    return lap + P1 * R**2 * ps + P0 * R**2 + G


def unpack(u):
    F = u[:ncoef]
    rin = jnp.concatenate([jnp.array([a, 0.0]), u[ncoef:ncoef + M - 1]])
    rout = u[ncoef + M - 1:ncoef + nrho]
    return F, rin, rout, u[-2], u[-1]


def curve(rm, th):
    return jnp.cos(jnp.outer(th, jnp.arange(M + 1))) @ rm


def residual(u, s_pts, th_pts, th_b):
    F, rin, rout, P0, P1 = unpack(u)
    ri, ro = curve(rin, th_pts), curve(rout, th_pts)
    r = (ri[None, :] + s_pts[:, None] * (ro - ri)[None, :]).ravel()
    th = jnp.tile(th_pts, s_pts.size)
    r_pde = jax.vmap(lambda r_, t_: pde(F, P0, P1, r_, t_))(r, th) / k2
    out = [r_pde]
    for rm, target in ((rin, 0.0), (rout, 1.0)):
        rb = curve(rm, th_b)
        val = jax.vmap(lambda r_, t_: psi_fun(F, r_, t_))(rb, th_b)
        gr, gt = jax.vmap(lambda r_, t_: jax.grad(psi_fun, argnums=(1, 2))(F, r_, t_))(rb, th_b)
        out += [val - target, w * gr, w * gt / rb]
    return jnp.concatenate(out)


def main():
    c, ke, al, be = planar(a, w)
    print(f"planar guess: c={c:.4f} ke={ke:.4f} (pi/w={np.pi / w:.4f}) k2={k2:.4f}")
    P1_0, P0_0 = ke**2 + k2, -(c + 0.5 * k2)
    xs = np.cos(np.pi * (np.arange(4 * Nr) + 0.5) / (4 * Nr))
    rr = 0.5 * (r1 + r2) + 0.5 * (r2 - r1) * xs
    f0 = c / ke**2 + al * j0(ke * rr) + be * y0(ke * rr)
    c0 = np.polynomial.chebyshev.chebfit(xs, f0, Nr)
    F0 = np.zeros((M + 1, Nr + 1)); F0[0] = c0
    u = jnp.asarray(np.concatenate([F0.ravel(), np.zeros(M - 1), [a + w], np.zeros(M), [P0_0, P1_0]]))
    if init:
        Z = np.load(init)
        u = jnp.asarray(np.concatenate([Z["F"].ravel(), Z["rin"][2:], Z["rout"], [float(Z["P0"]), float(Z["P1"])]]))
    ns, nth, nb = Nr + 6, 2 * M + 8, 3 * M + 6
    s_pts = jnp.asarray(-0.04 + 1.08 * 0.5 * (1 - np.cos(np.pi * (np.arange(ns) + 0.5) / ns)))
    th_pts = jnp.asarray(np.pi * (np.arange(nth) + 0.5) / nth)
    th_b = jnp.asarray(np.pi * (np.arange(nb) + 0.5) / nb)
    f = jax.jit(lambda u_: residual(u_, s_pts, th_pts, th_b))
    nrm = lambda r_: np.linalg.norm(r_) / np.sqrt(r_.size)
    r = np.asarray(f(u))
    for it in range(iters):
        Jm = jac_chunked(lambda u_: residual(u_, s_pts, th_pts, th_b), u)
        du = np.linalg.lstsq(Jm, -r, rcond=1e-13)[0]
        step = 1.0
        while step > 1e-3:                                   # backtracking line search on the residual norm
            rn = np.asarray(f(u + step * jnp.asarray(du)))
            if nrm(rn) < nrm(r):
                break
            step *= 0.5
        u = u + step * jnp.asarray(du); r = rn
        print(f"it {it:2d} rms residual {nrm(r):.3e} step {step:.3f}", flush=True)
        if nrm(r) < 1e-12:
            break
    F, rin, rout, P0, P1 = unpack(u)
    thf = jnp.asarray(np.linspace(0, np.pi, 301))
    res = {}
    for name, rm, target in (("in", rin, 0.0), ("out", rout, 1.0)):
        rb = curve(rm, thf)
        val = jax.vmap(lambda r_, t_: psi_fun(F, r_, t_))(rb, thf)
        gr, gt = jax.vmap(lambda r_, t_: jax.grad(psi_fun, argnums=(1, 2))(F, r_, t_))(rb, thf)
        res[f"bc_psi_{name}"] = float(jnp.max(jnp.abs(val - target)))
        res[f"bc_grad_{name}"] = float(jnp.max(jnp.sqrt(gr**2 + (gt / rb) ** 2)) * w)
    ri, ro = curve(rin, thf), curve(rout, thf)
    sf = jnp.asarray(np.linspace(0.0, 1.0, 50))
    r = (ri[None, :] + sf[:, None] * (ro - ri)[None, :]).ravel(); th = jnp.tile(thf, sf.size)
    rp = jax.vmap(lambda r_, t_: pde(F, P0, P1, r_, t_))(r, th) / k2
    dps = jax.vmap(lambda r_, t_: jax.grad(psi_fun, argnums=1)(F, r_, t_))(r, th).reshape(sf.size, thf.size)
    res.update(a=a, w=w, k2=k2, sigma=sigma, Nr=Nr, M=M, P0=float(P0), P1=float(P1), rin=[float(x) for x in rin],
               rout=[float(x) for x in rout], pde_res_max=float(jnp.max(jnp.abs(rp))),
               min_dpsi_dr_interior=float(jnp.min(dps[3:-3])))
    print(json.dumps(res, indent=1))
    tag = f"shell_a{a:g}_w{w:g}_N{Nr}" + (f"_s{sigma:g}" if sigma else "")
    np.savez(f"swarm/C8/{tag}.npz", F=np.asarray(F), rin=np.asarray(rin), rout=np.asarray(rout), P0=float(P0),
             P1=float(P1), k2=k2, r1=r1, r2=r2, Nr=Nr, M=M, sigma=sigma)
    with open(f"swarm/C8/{tag}.json", "w") as fh:
        json.dump(res, fh, indent=1)


if __name__ == "__main__":
    main()
