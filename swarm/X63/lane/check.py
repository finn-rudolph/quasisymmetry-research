"""Check the finite-W level-3 balance against the supplied polynomial."""
from pathlib import Path
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "polys"))
from ring import V


def check_trace():
    kappa, p, q, ell, n, ell1, n1, ell2, n2 = sp.symbols(
        "kappa p q ell n ell1 n1 ell2 n2", real=True
    )
    h, h_ff, om_f, om_g = (V[name] for name in ("hF", "hFF", "omF", "omG"))
    u = 1 / kappa**2
    x, tau = p - ell, q - n
    dp = h - p**2 + q**2 - 2*q*n
    dq = -2*q*x
    du = -2*u*x
    radius_sq = ell**2 + n**2
    d_radius_sq = 2*(ell*ell1 + n*n1)
    dd_radius_sq = 2*(ell*ell2 + n*n2 + ell1**2 + n1**2)
    area = ell*n1 - n*ell1

    # Choose the parallel frame to agree with the Frenet frame at this point.
    # On its spin-two component the parallel derivative acts by d/ds + 2i tau.
    sigma = ell + sp.I*n
    dsigma = ell1 + sp.I*n1
    ddsigma = ell2 + sp.I*n2
    cov_sigma = dsigma + 2*sp.I*tau*sigma
    cov2_sigma = (ddsigma + 2*sp.I*((dq-n1)*sigma + tau*dsigma)
                  + 2*sp.I*tau*cov_sigma)
    subs = {
        V["K0"]: kappa, V["Kb0"]: kappa,
        V["g0"]: kappa*(p + sp.I*q), V["gb0"]: kappa*(p - sp.I*q),
    }
    for i, value in enumerate((sigma, cov_sigma, cov2_sigma)):
        subs[V[f"Q{i}"]] = value/2
        subs[V[f"Qb{i}"]] = sp.conjugate(value)/2

    # Lambda = 2u R' + x + 5upR.
    d_lambda = (2*u*dd_radius_sq + 2*du*d_radius_sq + dp - ell1
                + 5*(du*p + u*dp)*radius_sq + 5*u*p*d_radius_sq)
    forcing_f = p**2 + q**2 - 4*q*n
    forcing_g = 2*h*p - 4*p*q*n + 4*q**2*ell
    source = (h_ff + om_f*forcing_f + om_g*forcing_g
              - u*radius_sq*(-6*h + 15*p**2 - q**2 - 12*p*ell + 4*q*n)
              - 4*h - 5*p**2 - 3*q**2 + 3*p*ell + 16*q*n)
    expected = kappa**4 * (d_lambda + 2*u*q*area - source)
    supplied = sp.sympify((ROOT / "polys" / "C3.txt").read_text(), locals=V)
    assert sp.expand(supplied.xreplace(subs) - expected) == 0
    print("C3 equals the finite-W balance, coefficient by coefficient.")


if __name__ == "__main__":
    check_trace()
