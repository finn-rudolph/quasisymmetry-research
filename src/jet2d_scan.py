"""Per-mode formal rigidity of axisymmetric quasisymmetric equilibria, several seeds.

For each seed and each integer toroidal mode number n, print the complex dimension
of the space of formal first-order quasisymmetric deformations ~ exp(i n phi)
(K-jets, K = 0..4, that extend to degree N).  Rigid tilts/shifts of the symmetry
axis give exactly 2 at n = 1; anything else would be a non-symmetric deformation.
Then search the complex exponent plane (deformations ~ exp(nu phi), not
necessarily periodic) for further special exponents.

Run:  .venv/bin/python src/jet2d_scan.py
"""
import numpy as np
from scipy.optimize import minimize
from jet2d_modes import build, kernel_dims, scales

SEEDS = {
    "generic Solov'ev (sheared, finite beta)": (1.1, 0.17, 0.35, (1.3, 0.7, -0.45, 0.11, 1.9)),
    "same seed, other base circle":            (0.8, -0.3, 0.25, (1.3, 0.7, -0.45, 0.11, 1.9)),
    "Landreman iota=2 seed":                   (0.95, 0.12, 0.25, (2.0, 2.0, -0.5, 0.0, 0.0)),
    "I = const (c2 = 0)":                      (1.1, 0.17, 0.35, (1.3, 0.0, -0.45, 0.11, 1.9)),
    "weak toroidal field":                     (1.1, 0.17, 0.35, (1.3, 0.7, -0.45, 0.11, 0.3)),
}


def junk_indicator(b, sc, njunk):
    """(njunk+1)-th smallest singular value of J(nu) = A + nu A_phi, normalised by ||A|| (fixed):
    continuous in nu, zero iff the kernel exceeds the generic top-degree truncation kernel."""
    dr, dc = sc
    A = b["Aq"] * dr[:, None] * dc[None, :]
    Ap = b["Ap"] * dr[:, None] * dc[None, :]
    nA = np.linalg.norm(A, 2)

    def f(nu):
        return np.linalg.svd(A + nu * Ap, compute_uv=False)[-1 - njunk] / nA
    return f


if __name__ == "__main__":
    import sys
    N = 12
    for name, (R0, Z0, rho, params) in ({} if "--search-only" in sys.argv else SEEDS).items():
        if name.startswith("Landreman"):
            # Psi = (R^2-1)^2/4 + Z^2 - 1/4 so that I^2 = I0^2 - 2 c2 Psi = 1 - 4 Psi_0 with I0 = 0
            params = (2.0, 2.0, -0.5, 0.0, 0.0)
        b = build(N, R0, Z0, rho, params)
        print(f"\n{name}: seed residual {b['res']:.1e}", flush=True)
        for n in range(1, 9):
            dq, gap, Z = kernel_dims(b, 1j * n, [0, 1, 2, 3, 4])
            print(f"   n={n}: K-jet dims {dq}   kernel dim {Z.shape[1]}  (sv gap {gap[0]:.0e}/{gap[1]:.0e})", flush=True)

    print("\nsearch for special exponents nu in |Re nu| <= 2.5, 0 <= Im nu <= 5.5 (generic seed, N=10)", flush=True)
    R0, Z0, rho, params = SEEDS["generic Solov'ev (sheared, finite beta)"]
    b = build(10, R0, Z0, rho, params)
    sc = scales(np.abs(b["Aq"]) + np.abs(b["Ap"]))
    _, _, Zg = kernel_dims(b, 0.37 + 1.23j, [0])
    f = junk_indicator(b, sc, Zg.shape[1])
    vals = [f(v) for v in (0.37 + 1.23j, 2.2 + 3.1j, -1.7 + 4.4j, 1j, 0.0)]
    print("   truncation-junk kernel dim:", Zg.shape[1], "; indicator at generic nu: %.1e %.1e %.1e ; at nu=i: %.1e ; at nu=0: %.1e" % tuple(vals), flush=True)

    def g(v):
        if abs(v[0]) > 2.5 or v[1] < -0.2 or v[1] > 5.5:
            return 0.0 + 10 * (abs(v[0]) + abs(v[1]))
        return np.log10(f(v[0] + 1j * v[1]) + 1e-300)

    found = []
    for x in np.arange(-2, 2.01, 0.5):
        for y in np.arange(0, 5.01, 0.5):
            r = minimize(g, [x + 0.13, y + 0.07], method="Nelder-Mead",
                         options=dict(xatol=1e-9, fatol=1e-3, maxiter=150, initial_simplex=[[x + 0.13, y + 0.07], [x + 0.33, y + 0.07], [x + 0.13, y + 0.27]]))
            if r.fun < -10:
                nu = complex(r.x[0], abs(r.x[1]))
                if not any(abs(nu - m) < 1e-4 for m in found):
                    found.append(nu)
                    print("      found nu = %+.6f %+.6fi  (indicator 1e%.1f)" % (nu.real, nu.imag, r.fun), flush=True)
    print("   special exponents (Im >= 0):", [complex(np.round(m, 5)) for m in found])
