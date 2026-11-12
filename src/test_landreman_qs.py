"""Step 1: verify Landreman's exact families and test them for quasisymmetry.

Run:  .venv/bin/python src/test_landreman_qs.py
"""
import itertools
import jax
import jax.numpy as jnp
import numpy as np
from qsdiag import make_diag, force_residual, qs_surface_metrics
from fields import family1, family2


def surf_points(fam, label, n=48):
    ang = jnp.linspace(0, 2 * jnp.pi, n, endpoint=False) + 0.1
    A, Z = jnp.meshgrid(ang, ang, indexing="ij")
    return fam["surface"](label, A.ravel(), Z.ravel())


def report(name, fam, label):
    d = make_diag(fam["B"], fam["psi"])(surf_points(fam, label))
    psi_spread = float(jnp.ptp(jnp.array([fam["psi"](x) for x in surf_points(fam, label, 6)])))
    m = qs_surface_metrics(d)
    print(f"{name:34s} div={float(jnp.max(jnp.abs(d['div']))):.1e} "
          f"force={force_residual(d, fam['dpdpsi']):.1e} dpsi={psi_spread:.1e} | "
          f"Bvar={m['Bvar']:.3f} QS two-term={m['two_term']:.3e} current={m['current']:.3e} "
          f"triple={m['triple']:.3e}")
    return m


if __name__ == "__main__":
    print("== family 1 (iota = 2) ==")
    for eps in [0.0, 0.01, 0.1, 0.5]:
        for psi0 in [0.002, 0.02]:
            if psi0 < (1 - eps) ** 2 / 4:
                report(f"eps={eps} psi={psi0}", family1(eps), psi0)
    print("== family 2 (sheared) ==")
    for eps, S, lam in [(0.0, 1.0, 2.0), (0.01, 1.0, 2.0), (0.5, 1.0, 2.0), (2.0, 1.0, 2.0), (2.0, 1.0, 0.5)]:
        for k in [0.05, 0.3]:
            report(f"eps={eps} S={S} lam={lam} k={k}", family2(eps, S, lam), k)
    print("== family 2: scan of 9^3 parameter triples for a quasisymmetric member (two-term residual, k=0.3) ==")

    @jax.jit
    def two_term(eps, S, lam):
        fam = family2(eps, S, lam)
        d = make_diag(fam["B"], fam["psi"])(surf_points(fam, 0.3, 24))
        y, x = d["BxpsigB"], d["BgB"]
        F = jnp.dot(x, y) / jnp.dot(x, x)
        return jnp.linalg.norm(y - F * x) / jnp.linalg.norm(y)

    rows = sorted((float(two_term(eps, S, lam)), eps, S, lam)
                  for eps, S, lam in itertools.product(np.geomspace(0.05, 4, 9), np.linspace(0.6, 3.0, 9),
                                                       np.geomspace(0.25, 8, 9)))
    for row in rows[:4]:
        print("   two-term=%.3e  eps=%.3f S=%.3f lam=%.3f" % row)
    print("   largest in scan: %.3e;  smallest eps on the grid is 0.05 (the residual vanishes only as eps -> 0)" % rows[-1][0])
