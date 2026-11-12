"""Quasisymmetry test of the closed-form equilibria with an arbitrary number of field periods N
(Issan, Jose, Landreman, Citrin & Tracey, arXiv:2611.07672; refs/equilibria_arbitrary_field_periods.tex).

The three families are given in field-aligned coordinates q = (rho, zeta, eta) with B = dx/dzeta,
psi = (H(rho, eta) - H(rho_a, 0)) / 2 and p = p0 - 2 psi.  Cartesian derivatives are obtained from the
coordinate map by automatic differentiation (grad f = Jac^{-T} df/dq), so the force residual of the
exact solution comes out at round-off and the quasisymmetry residuals of qsdiag can be reused.

Result: force balance holds to round-off, but none of the families is quasisymmetric (two-term residual
0.6 - 1.0 everywhere in the scan).

Run:  .venv/bin/python src/test_nfp_families_qs.py [--scan]     (about 40 s; the scan adds several minutes)
"""
import functools
import sys
import numpy as np
import jax
import jax.numpy as jnp
from scipy.optimize import brentq
from qsdiag import force_residual, qs_surface_metrics

jax.config.update("jax_enable_x64", True)


def family(N, k, rho_a, s, xp, rho0=1.0):
    """k = 1, 0, -1 for families 1, 2, 3; xp = numpy (host) or jax.numpy (traced rho_a, s)."""
    m1, m2, m3 = 1 + (k - 1) * N, 1 + k * N, 1 + (k + 1) * N
    sg = float(np.sign(m1))
    C1 = lambda r: sg * rho0 / m1**2 * (r / rho0) ** m1
    C3 = lambda r: rho0 / m3**2 * (rho0 / r) ** m3
    C5 = lambda r: 2 * rho0 / (N * np.sqrt(abs(m1) * m3)) * (rho0 / r) ** N
    Dp = lambda r: m1 * (m1 + m2) * C1(r) + m3 * (m3 + m2) * C3(r)
    Dm = lambda r: m1 * (m1 + m2) * C1(r) - m3 * (m3 + m2) * C3(r)
    arg = ((m1 * C1(rho_a) + m3 * C3(rho_a)) * (m1**2 * C1(rho_a) - m3**2 * C3(rho_a)) * Dm(rho_a)
           / (m2**3 * Dp(rho_a)))
    C2a = s * xp.sqrt(xp.maximum(arg, 0.0))       # arg = 0 (C2 = 0) at rho_a = rho0 in family 1
    C2 = lambda r: C2a * (rho_a / r) ** N * Dm(rho_a) / Dm(r)
    C4 = lambda r: N**2 * C5(r) / Dp(r)

    def X(q):
        r, zt, eta = q[0], q[1], q[2]
        c2, c4 = C2(r), C4(r)
        x = C1(r) * xp.cos(m1 * zt) + c2 * xp.cos(m2 * zt) - eta * c4 * xp.sin(m2 * zt) - C3(r) * xp.cos(m3 * zt)
        y = C1(r) * xp.sin(m1 * zt) + c2 * xp.sin(m2 * zt) + eta * c4 * xp.cos(m2 * zt) - C3(r) * xp.sin(m3 * zt)
        return xp.array([x, y, eta + C5(r) * xp.sin(N * zt)])

    H = lambda r, eta: (m1 * C1(r) + m3 * C3(r)) ** 2 + m2**2 * (C2(r) ** 2 + eta**2 * C4(r) ** 2)
    Ha = H(rho_a, 0.0)
    return dict(X=X, psi=lambda q: 0.5 * (H(q[0], q[2]) - Ha), H0=lambda r: H(r, 0.0) - Ha,
                etaC=lambda r: m2 * C4(r), arg=arg, Dm=Dm, Dp=Dp)


@functools.lru_cache(maxsize=None)
def diag_fn(N, k):
    """Same quantities as qsdiag.make_diag, for a field given through a coordinate map with B = dX/dq_1.
    Compiled once per (N, k); the axis parameter and the sign enter as traced arguments."""

    def one(q, par):
        fam = family(N, k, par[0], par[1], jnp)
        X, psi = fam["X"], fam["psi"]
        Jac = jax.jacfwd(X)
        Bq = lambda q: Jac(q)[:, 1]
        modB = lambda q: jnp.linalg.norm(Bq(q))
        cgrad = lambda f: (lambda q: jnp.linalg.solve(Jac(q).T, jax.grad(f)(q)))  # Cartesian gradient
        BgB = lambda q: jnp.dot(Bq(q), cgrad(modB)(q))
        Jq = Jac(q)
        B = Jq[:, 1]
        dB = jnp.linalg.solve(Jq.T, jax.jacfwd(Bq)(q).T).T                        # dB[i, j] = d_j B_i
        J = jnp.array([dB[2, 1] - dB[1, 2], dB[0, 2] - dB[2, 0], dB[1, 0] - dB[0, 1]])
        gpsi, gB, gBB = cgrad(psi)(q), cgrad(modB)(q), cgrad(BgB)(q)
        return dict(B=B, J=J, div=jnp.trace(dB), JxB=jnp.cross(J, B), gpsi=gpsi, modB=jnp.linalg.norm(B),
                    JdotB=jnp.dot(J, B), BgB=jnp.dot(B, gB), BxpsigB=jnp.dot(jnp.cross(B, gpsi), gB),
                    triple=jnp.dot(jnp.cross(gpsi, gB), gBB),
                    triple_scale=jnp.linalg.norm(gpsi) * jnp.linalg.norm(gB) * jnp.linalg.norm(gBB),
                    detJ=jnp.linalg.det(Jq), psi=psi(q))

    return jax.jit(jax.vmap(one, in_axes=(0, None)))


def surface_points(fam, rho_a, psi0, nth=24, nzeta=48):
    """Points of the flux surface psi = psi0: r(rho) = sqrt(2 psi0) cos(theta), m2 eta C4 = sqrt(2 psi0) sin(theta)."""
    H0 = fam["H0"]
    pts = []
    for th in (np.arange(nth) + 0.37) * 2 * np.pi / nth:
        target, side = 2 * psi0 * np.cos(th) ** 2, np.sign(np.cos(th))
        step, r0, r1 = 2e-3 * rho_a, rho_a, rho_a
        for _ in range(1500):                       # walk away from the axis until H0 exceeds the target
            r0, r1 = r1, r1 + side * step
            if r1 <= 0.05 * rho_a or fam["Dm"](r1) * fam["Dm"](rho_a) <= 0 or fam["Dp"](r1) * fam["Dp"](rho_a) <= 0:
                return None                         # left the domain where the map is regular
            if H0(r1) >= target:
                break
        else:
            return None
        rho = brentq(lambda r: H0(r) - target, r0, r1, xtol=1e-15, rtol=1e-15) if H0(r0) < target else r0
        eta = np.sqrt(2 * psi0) * np.sin(th) / fam["etaC"](rho)
        for zt in (np.arange(nzeta) + 0.21) * 2 * np.pi / nzeta:
            pts.append((rho, zt, eta))
    return np.asarray(pts)


def test(N, k, rho_a, s, psi0):
    fam = family(N, k, rho_a, s, np)
    if not fam["arg"] > -1e-13:
        return None
    q = surface_points(fam, rho_a, psi0)
    if q is None:
        return None
    d = diag_fn(N, k)(jnp.asarray(q), jnp.asarray([rho_a, float(s)]))
    if not bool(jnp.all(jnp.isfinite(d["JxB"]))) or float(jnp.min(jnp.abs(d["detJ"]))) < 1e-9:
        return None
    m = qs_surface_metrics(d)
    m["force"] = force_residual(d, -2.0)
    m["div"] = float(jnp.max(jnp.abs(d["div"])))
    m["dpsi"] = float(jnp.ptp(d["psi"]))
    return m


if __name__ == "__main__":
    cases = [  # (family index, N, rho_a, s, psi0); most are the examples plotted in the paper
        (1, 1, 1.0, 1, 0.02), (1, 2, 1.0, 1, 0.02), (1, 3, 1.0, 1, 0.02), (1, 5, 1.0, 1, 0.02), (1, 3, 1.3, -1, 0.01),
        (2, 2, 1.0, 1, 0.005), (2, 3, 0.9, 1, 0.003), (2, 3, 1.12, 1, 0.005), (2, 5, 1.04, 1, 0.005),
        (3, 3, 0.97, 1, 0.05), (3, 5, 0.88, 1, 0.05), (3, 4, 0.9, -1, 0.02),
    ]
    print("== examples: force balance must hold to round-off; quasisymmetry residuals are 0 only for exact QS ==",
          flush=True)
    for f, N, ra, s, psi0 in cases:
        m = test(N, 2 - f, ra, s, psi0)
        if m is None:
            print(f"family {f} N={N} rho_a={ra} s={s:+d}: outside the admissible range", flush=True)
            continue
        print(f"family {f} N={N} rho_a={ra:<5} s={s:+d} psi={psi0:<6} div={m['div']:.1e} force={m['force']:.1e} "
              f"dpsi={m['dpsi']:.1e} | Bvar={m['Bvar']:.3f} two-term={m['two_term']:.3e} "
              f"current={m['current']:.3e} triple={m['triple']:.3e}", flush=True)

    if "--scan" not in sys.argv:
        sys.exit()
    print("== scan over the axis parameter rho_a (41 values in [0.5, 2]), both signs s, psi = 2e-3 ==", flush=True)
    for f in (1, 2, 3):
        for N in range(max(1, f), 6):
            best, count = None, 0
            for ra in np.geomspace(0.5, 2.0, 41):
                for s in (1, -1):
                    m = test(N, 2 - f, float(ra), s, 2e-3)
                    if m is None or m["force"] > 1e-8:
                        continue
                    count += 1
                    if best is None or m["two_term"] < best[0]:
                        best = (m["two_term"], m["current"], float(ra), s, m["Bvar"])
            if best:
                print(f"family {f} N={N}: {count:3d} admissible cases, smallest two-term residual {best[0]:.3e} "
                      f"(current {best[1]:.3e}) at rho_a={best[2]:.3f} s={best[3]:+d} Bvar={best[4]:.3f}", flush=True)
            else:
                print(f"family {f} N={N}: no admissible case in the scan", flush=True)
