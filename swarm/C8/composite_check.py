"""Composite with a field-free gap: inner solid torus (axis A1 = z-axis) + outer shell (axis A2 tilted/shifted).

Pieces are the numerical free-boundary solutions of torus_fb.py and shell_fb.py (B Lipschitz, zero outside).
Checks per piece on three flux surfaces with qsdiag: div B, force residual, two-term / current / triple QS
residuals, Bvar (non-isodynamic); then nesting of the two pieces in R^3 and the absence of a common symmetry.

usage: composite_check.py torus.npz shell.npz [tilt_deg] [shift]
"""
import sys, json
import numpy as np
import jax, jax.numpy as jnp
from qsdiag import make_diag, force_residual, qs_surface_metrics

jax.config.update("jax_enable_x64", True)
T = np.load(sys.argv[1]); S = np.load(sys.argv[2])
tilt = np.deg2rad(float(sys.argv[3]) if len(sys.argv) > 3 else 1.5)
shift = float(sys.argv[4]) if len(sys.argv) > 4 else 0.01
Q = jnp.array([[1, 0, 0], [0, np.cos(tilt), -np.sin(tilt)], [0, np.sin(tilt), np.cos(tilt)]])   # x' = Q (x - x0)
x0 = jnp.array([shift, 0.0, 0.0])


def cheb(x, n):
    Tn = [jnp.ones_like(x), x]
    for _ in range(2, n + 1):
        Tn.append(2 * x * Tn[-1] - Tn[-2])
    return jnp.stack(Tn[: n + 1])


# ---------- piece 1: solid torus, psi(R,Z) Chebyshev on a box, F^2 = 2 psi, p' = -beta + b psi
N1, L1, b1, beta1 = int(T["N"]), float(T["L"]), float(T["b"]), float(T["beta"])
C1 = jnp.asarray(T["C"]).reshape(N1 + 1, N1 // 2 + 1); rho1 = np.asarray(T["rho_m"])


def psi1(R, Z):
    return cheb((R - 1.0) / L1, N1) @ C1 @ cheb(Z / L1, N1)[::2]


# ---------- piece 2: shell, psi(r,theta) about (1,0), F^2 = k2 psi(1-psi), p' = P0 + P1 psi
N2, M2, r1, r2 = int(S["Nr"]), int(S["M"]), float(S["r1"]), float(S["r2"])
F2 = jnp.asarray(S["F"]).reshape(M2 + 1, N2 + 1); k2, P0, P1 = float(S["k2"]), float(S["P0"]), float(S["P1"])
rin, rout = np.asarray(S["rin"]), np.asarray(S["rout"])
sigma = float(S["sigma"]) if "sigma" in S.files else 0.0


def psi2(R, Z):
    r = jnp.sqrt((R - 1.0) ** 2 + Z**2); th = jnp.arctan2(Z, R - 1.0)
    return jnp.cos(th * jnp.arange(M2 + 1)) @ F2 @ cheb((2 * r - r1 - r2) / (r2 - r1), N2)


def axisym_field(psi, Ffun):
    """B = grad psi x grad phi + F(psi) grad phi in Cartesian components, for the z-axis."""
    def Bf(x):
        R = jnp.sqrt(x[0] ** 2 + x[1] ** 2)
        pR, pZ = jax.grad(psi, argnums=(0, 1))(R, x[2])
        eR = jnp.array([x[0], x[1], 0.0]) / R; ephi = jnp.array([-x[1], x[0], 0.0]) / R; ez = jnp.array([0.0, 0.0, 1.0])
        # grad psi x grad phi = (pR eR + pZ ez) x ephi / R = (pR ez - pZ eR)/R
        return (pR * ez - pZ * eR) / R + Ffun(psi(R, x[2])) * ephi / R
    return Bf


B1 = axisym_field(psi1, lambda s: jnp.sqrt(2 * s))
psi1x = lambda x: psi1(jnp.sqrt(x[0] ** 2 + x[1] ** 2), x[2])
B2loc = axisym_field(psi2, lambda s: jnp.sqrt(k2 * s * (1 - s) * (1 + sigma * (2 * s - 1))))
B2 = lambda x: Q.T @ B2loc(Q @ (x - x0))
psi2x = lambda x: (lambda y: psi2(jnp.sqrt(y[0] ** 2 + y[1] ** 2), y[2]))(Q @ (x - x0))


def curve(rm, th):
    return np.cos(np.outer(th, np.arange(rm.size))) @ rm


def level_points(psi, c, r_lo, r_hi, center, nth=40, nphi=24):
    """points with psi = c on rays from `center` in the (R,Z) plane (bisection), swept in phi."""
    th = 2 * np.pi * (np.arange(nth) + 0.5) / nth
    lo, hi = r_lo(th), r_hi(th)
    f = jax.jit(jax.vmap(lambda r_, t_: psi(center + r_ * jnp.cos(t_), r_ * jnp.sin(t_)) - c))
    slo = np.sign(np.asarray(f(jnp.asarray(lo), jnp.asarray(th))))
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        sm = np.sign(np.asarray(f(jnp.asarray(mid), jnp.asarray(th))))
        lo = np.where(sm == slo, mid, lo); hi = np.where(sm == slo, hi, mid)
    r = 0.5 * (lo + hi)
    R, Z = center + r * np.cos(th), r * np.sin(th)
    phi = 2 * np.pi * np.arange(nphi) / nphi
    return np.stack([np.outer(R, np.cos(phi)).ravel(), np.outer(R, np.sin(phi)).ravel(),
                     np.outer(Z, np.ones(nphi)).ravel()], axis=1)


out = {"tilt_deg": float(np.rad2deg(tilt)), "shift": shift}
# magnetic axis of piece 1 (max of psi1 on the midplane)
Rg = np.linspace(1 - 0.3 * rho1[0], 1 + 0.3 * rho1[0], 2001)
pm = np.asarray(jax.vmap(lambda R_: psi1(R_, 0.0))(jnp.asarray(Rg)))
Rax, pmax = Rg[np.argmax(pm)], pm.max()
out["torus"] = {"R_axis": float(Rax), "psi_max": float(pmax), "minor_radius": float(rho1[0]), "surfaces": []}
d1 = make_diag(B1, psi1x)
for frac in (0.8, 0.4, 0.05):
    c = frac * pmax
    pts = level_points(psi1, c, lambda th: 1e-6 + 0 * th, lambda th: curve(rho1, np.where(th > np.pi, 2 * np.pi - th, th)) * 1.0
                       - (Rax - 1.0) * np.cos(th), Rax)
    d = d1(jnp.asarray(pts)); m = qs_surface_metrics(d)
    out["torus"]["surfaces"].append(dict(psi_frac=frac, div=float(jnp.max(jnp.abs(d["div"]))),
        force=force_residual(d, -beta1 + b1 * c), Bgradpsi=float(jnp.max(jnp.abs(d["Bgpsi"]))),
        two_term=m["two_term"], current=m["current"], triple=m["triple"], Bvar=m["Bvar"],
        Bmax=float(jnp.max(d["modB"]))))
out["shell"] = {"surfaces": []}
d2 = make_diag(B2, psi2x)
for c in (0.1, 0.5, 0.9):
    pts_loc = level_points(psi2, c, lambda th: curve(rin, np.where(th > np.pi, 2 * np.pi - th, th)),
                           lambda th: curve(rout, np.where(th > np.pi, 2 * np.pi - th, th)), 1.0)
    pts = pts_loc @ np.asarray(Q) + np.asarray(x0)          # x = Q^T x' + x0
    d = d2(jnp.asarray(pts)); m = qs_surface_metrics(d)
    out["shell"]["surfaces"].append(dict(psi=c, div=float(jnp.max(jnp.abs(d["div"]))),
        force=force_residual(d, P0 + P1 * c), Bgradpsi=float(jnp.max(jnp.abs(d["Bgpsi"]))),
        two_term=m["two_term"], current=m["current"], triple=m["triple"], Bvar=m["Bvar"],
        Bmax=float(jnp.max(d["modB"]))))
# nesting: every point of the boundary torus of piece 1 must lie strictly inside Gamma_in of piece 2
th = np.linspace(0, 2 * np.pi, 181); ph = np.linspace(0, 2 * np.pi, 241)
rb = curve(rho1, np.where(th > np.pi, 2 * np.pi - th, th))
Rb, Zb = 1 + rb * np.cos(th), rb * np.sin(th)
X = np.stack([np.outer(Rb, np.cos(ph)).ravel(), np.outer(Rb, np.sin(ph)).ravel(), np.outer(Zb, np.ones(ph.size)).ravel()], 1)
Y = (X - np.asarray(x0)) @ np.asarray(Q).T
r_loc = np.sqrt((np.hypot(Y[:, 0], Y[:, 1]) - 1) ** 2 + Y[:, 2] ** 2); t_loc = np.arctan2(Y[:, 2], np.hypot(Y[:, 0], Y[:, 1]) - 1)
gap = curve(rin, np.abs(t_loc)) - r_loc
out["gap_min"], out["gap_max"] = float(gap.min()), float(gap.max())
# no common symmetry: Lie derivative of B2 along the rotation about A1 (z-axis), at shell points
xi = lambda x: jnp.array([-x[1], x[0], 0.0])
lie = jax.vmap(lambda x: jax.jvp(B2, (x,), (xi(x),))[1] - jax.jvp(xi, (x,), (B2(x),))[1])(jnp.asarray(pts))
out["Lie_xi1_B2_rel"] = float(jnp.max(jnp.linalg.norm(lie, axis=1)) / jnp.max(jnp.linalg.norm(jax.vmap(B2)(jnp.asarray(pts)), axis=1)))
print(json.dumps(out, indent=1))
out["sigma"] = sigma
json.dump(out, open(sys.argv[5] if len(sys.argv) > 5 else "swarm/C8/composite_check.json", "w"), indent=1)
