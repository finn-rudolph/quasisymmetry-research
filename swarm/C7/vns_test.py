"""Item 1: quasisymmetry test of the exact vacuum fields of refs/vacuum_nested_surfaces.tex OFF the axis.
Validation: div B, B.n, Frobenius integrability of n, n parallel to grad psi (undeformed), B.grad psi.
QS test: Tnorm = (n x grad F).grad G / (|n||grad F||grad G|), F=|B|^2, G=B.grad F; must vanish identically for weak QS.
Run: swarm/sw run C7 swarm/C7/vns_test.py
"""
import numpy as np
from scipy.special import ellipk, ellipkinc
from scipy.optimize import brentq
import vns_fields as vf

rng = np.random.default_rng(0)
NAMES = ["div", "Bn", "frob", "nn", "Tnorm", "F", "G", "gF", "gG", "A", "D"]


def member(geometry, name):
    if geometry == "parab":
        mm = brentq(lambda t: ellipk(1 - t) / ellipk(t) - 2.5, 1e-12, 0.5, xtol=1e-16)
        K, Kp = ellipk(mm), ellipk(1 - mm)
        return dict(m=mm, mg=0.5, u0=np.arccosh(np.sqrt(5) / np.cosh(2 * np.pi / 5)), v0=0.0, delta=0.0,
                    kappa=2 * Kp / np.pi, eps=0.0, K=K, Kp=Kp, Ktg=ellipk(0.5), L=2 * np.pi)
    mm, mgv = 0.25, 0.5
    K, Kp, Kt = ellipk(mm), ellipk(1 - mm), ellipk(1 - mgv)
    uu = 2 * ellipkinc(np.pi / 4, 0.5)
    return dict(m=mm, mg=mgv, u0=uu, v0=uu, delta=0.0, kappa=Kp / (2 * Kt), eps=0.0, K=K, Kp=Kp, Ktg=Kt, L=8 * Kt)


def pvec(p):
    return [p[k] for k in ("m", "mg", "u0", "v0", "delta", "kappa", "eps", "K", "Kp", "Ktg")]


def report(geometry, deformed, p, rad, label, npts=4000):
    ex = vf.build(geometry, deformed)
    names = NAMES + ([] if deformed else ["Bgradpsi", "psi_vs_n"])
    f = vf.numpy_funcs(ex, names)
    th = rng.uniform(0, 2 * np.pi, npts)
    rr = rad * np.sqrt(rng.uniform(0.05, 1, npts))
    uu, vv, zz = p["u0"] + rr * np.cos(th), p["v0"] + rr * np.sin(th), rng.uniform(0, p["L"], npts)
    vals = dict(zip(names, [np.asarray(x) * np.ones(npts) for x in f(uu, vv, zz, *pvec(p))]))
    ok = np.isfinite(vals["Tnorm"]) & (vals["D"] > 0)
    a = lambda k: float(np.max(np.abs(vals[k][ok])))
    scale = a("F")
    line = (f"{label}: n={ok.sum()} div={a('div') / np.sqrt(scale):.1e} B.n={a('Bn') / scale**1.5:.1e} "
            f"frob={float(np.max(np.abs(vals['frob'][ok]) / vals['nn'][ok])):.1e} ")
    if not deformed:
        line += f"B.gradpsi={a('Bgradpsi'):.1e} psi-vs-n={a('psi_vs_n'):.1e} "
    Bv = np.sqrt(vals["F"][ok])
    line += (f"A>0:{bool(np.all(vals['A'][ok] > 0))} Bvar={np.ptp(Bv) / np.mean(Bv):.2f} "
             f"QS: rms Tnorm={float(np.sqrt(np.mean(vals['Tnorm'][ok] ** 2))):.3e} "
             f"median|Tnorm|={float(np.median(np.abs(vals['Tnorm'][ok]))):.3e}")
    print(line, flush=True)


if __name__ == "__main__":
    for geo in ("parab", "ellip"):
        p = member(geo, "ref")
        for rad in (0.02, 0.1, 0.3):
            report(geo, False, p, rad, f"{geo} ref  r<{rad}")
        for e in (0.05, 0.1):
            p2 = dict(p, eps=e)
            report(geo, True, p2, 0.1, f"{geo} Gardner eps={e} r<0.1")
