"""Item 1b: scan the parameter space of the exact vacuum families of refs/vacuum_nested_surfaces.tex for a member
with vanishing quasisymmetry residual Tnorm (see vns_jax.py), including Gardner-deformed profiles and near-degenerate
moduli.  Random sampling, then Nelder-Mead from the best samples.  The test is local (analytic field), so nesting of
the surfaces is not checked here.
Run: SW_MEM_GB=6 swarm/sw run C7 swarm/C7/vns_scan.py [nsamples]
"""
import sys
import json
import numpy as np
import jax.numpy as jnp
from scipy.optimize import minimize
import vns_jax as vj

rng = np.random.default_rng(1)
NS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
NPTS = 240


def to_par(geo, x):
    """unconstrained x -> par = (m, mg, u0, v0, delta, N, eps); N fixed outside."""
    sig = lambda t: 1 / (1 + np.exp(-t))
    m, mg = 0.002 + 0.996 * sig(x[0]), 0.002 + 0.996 * sig(x[1])
    if geo == "parab":
        u0 = 0.2 + 2.5 * sig(x[2])
        v0 = (u0 - 0.15) * np.tanh(x[3])
    else:
        Kg = float(vj.ellK(mg))
        R0, S0 = Kg * (0.1 + 0.8 * sig(x[2])), Kg * 0.8 * np.tanh(x[3])
        u0, v0 = 2 * (R0 + S0), 2 * (R0 - S0)
    return np.array([m, mg, u0, v0, x[4], 1.0, 0.25 * np.tanh(x[5])])


def objective(diag, geo, par, cloud, rad=0.05):
    L = float(vj.period(geo, par))
    q = np.stack([par[2] + rad * cloud[:, 0], par[3] + rad * cloud[:, 1], L * cloud[:, 2]], axis=1)
    v = diag(jnp.asarray(q), jnp.asarray(par))
    T, Dm, F = np.asarray(v["Tnorm"]), np.asarray(v["D"]), np.asarray(v["F"])
    ok = np.isfinite(T) & (Dm > 0) & np.isfinite(F)
    if ok.sum() < 0.8 * len(T):
        return 1.0, 0.0
    return float(np.sqrt(np.mean(T[ok] ** 2))), float(np.ptp(np.sqrt(F[ok])) / np.mean(np.sqrt(F[ok])))


if __name__ == "__main__":
    th = rng.uniform(0, 2 * np.pi, NPTS)
    rr = np.sqrt(rng.uniform(0.1, 1, NPTS))
    cloud = np.stack([rr * np.cos(th), rr * np.sin(th), rng.uniform(0, 1, NPTS)], axis=1)
    res = {}
    for geo in ("parab", "ellip"):
        diag = vj.make_diag(geo)
        for Nper in (1.0, 2.0):
            for deformed in (False, True):
                samples = []
                for _ in range(NS):
                    x = rng.normal(0, 1.5, 6)
                    if not deformed:
                        x[5] = 0.0
                    par = to_par(geo, x)
                    par[5] = Nper
                    val, bvar = objective(diag, geo, par, cloud)
                    samples.append((val, bvar, x))
                samples.sort(key=lambda t: t[0])
                vals = np.array([t[0] for t in samples])
                best = []
                for val, bvar, x in samples[:4]:
                    def fun(y):
                        yy = y.copy()
                        if not deformed:
                            yy[5] = 0.0
                        pp = to_par(geo, yy)
                        pp[5] = Nper
                        return objective(diag, geo, pp, cloud)[0]
                    o = minimize(fun, x, method="Nelder-Mead", options=dict(maxiter=600, xatol=1e-6, fatol=1e-10))
                    pp = to_par(geo, o.x if deformed else np.append(o.x[:5], 0.0))
                    pp[5] = Nper
                    best.append((float(o.fun), objective(diag, geo, pp, cloud)[1], [float(t) for t in pp]))
                best.sort(key=lambda t: t[0])
                key = f"{geo} N={int(Nper)} {'Gardner' if deformed else 'plain'}"
                res[key] = dict(sample_min=float(vals[0]), sample_median=float(np.median(vals)), polished=best)
                print(f"{key}: samples min/median rms Tnorm = {vals[0]:.3e}/{np.median(vals):.3e}; polished minima: "
                      + "; ".join(f"{b[0]:.3e} (Bvar {b[1]:.2f}, m={b[2][0]:.3f}, mg={b[2][1]:.3f}, eps={b[2][6]:.3f})"
                                  for b in best), flush=True)
    json.dump(res, open("swarm/C7/vns_scan.json", "w"), indent=1)
