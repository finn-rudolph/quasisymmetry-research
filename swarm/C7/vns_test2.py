"""Item 1 (JAX version): off-axis quasisymmetry test of the exact vacuum fields of refs/vacuum_nested_surfaces.tex.
Validation columns: div B, B.n, Frobenius of n, B.grad psi and n || grad psi (undeformed only).
QS columns: Tnorm = (n x grad F).grad G/(norms)  [F=|B|^2, G=B.grad F],  T3norm = det(grad F, grad G, grad H)/(norms),
H = B.grad G (label-free).  Both must vanish identically for (weak, non-resonant) quasisymmetry.
Run: swarm/sw run C7 swarm/C7/vns_test2.py
"""
import numpy as np
import jax.numpy as jnp
from scipy.special import ellipk, ellipkinc
from scipy.optimize import brentq
import vns_jax as vj

rng = np.random.default_rng(0)


def member(geo):
    if geo == "parab":
        mm = brentq(lambda t: ellipk(1 - t) / ellipk(t) - 2.5, 1e-12, 0.5, xtol=1e-16)
        return np.array([mm, 0.5, np.arccosh(np.sqrt(5) / np.cosh(2 * np.pi / 5)), 0.0, 0.0, 1.0, 0.0])
    uu = 2 * ellipkinc(np.pi / 4, 0.5)
    return np.array([0.25, 0.5, uu, uu, 0.0, 1.0, 0.0])


def report(geo, par, rad, label, npts=3000):
    d = vj.make_diag(geo)
    L = float(vj.period(geo, par))
    th = rng.uniform(0, 2 * np.pi, npts)
    rr = rad * np.sqrt(rng.uniform(0.05, 1, npts))
    q = np.stack([par[2] + rr * np.cos(th), par[3] + rr * np.sin(th), rng.uniform(0, L, npts)], axis=1)
    v = {k: np.asarray(x) for k, x in d(jnp.asarray(q), jnp.asarray(par)).items()}
    ok = np.isfinite(v["Tnorm"]) & (v["D"] > 0)
    a = lambda k: float(np.max(np.abs(v[k][ok])))
    Bv = np.sqrt(v["F"][ok])
    line = f"{label}: n={ok.sum()} div={a('div'):.1e} B.n={a('Bn'):.1e} frob={a('frob'):.1e} "
    if par[6] == 0:
        line += f"B.gradpsi={a('Bgradpsi'):.1e} n-vs-gradpsi={a('psi_vs_n'):.1e} "
    line += (f"A>0:{bool(np.all(v['A'][ok] > 0))} Bvar={np.ptp(Bv) / np.mean(Bv):.2f} | "
             f"rms Tnorm={np.sqrt(np.mean(v['Tnorm'][ok] ** 2)):.3e} med|Tnorm|={np.median(np.abs(v['Tnorm'][ok])):.3e}")
    print(line, flush=True)


if __name__ == "__main__":
    for geo in ("parab", "ellip"):
        p = member(geo)
        for rad in (0.02, 0.1, 0.3):
            report(geo, p, rad, f"{geo} ref r<{rad}")
        for e in (0.05, 0.1):
            p2 = p.copy()
            p2[6] = e
            report(geo, p2, 0.1, f"{geo} Gardner eps={e} r<0.1")
