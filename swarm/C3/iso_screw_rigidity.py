"""Numerical cross-check of the local content of Theorem B (and of the open branch Omega_T != 0):
count first-order ISODYNAMIC deformations of screw-pinch seeds (curved lines) against those that keep a
helical Killing symmetry, with the jet machinery of src/piso.py. d_iso == d_sym means: no non-symmetric
isodynamic deformation (formal, float64 ranks)."""
import sys
import jax.numpy as jnp
from piso import SystemIso, report

N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
which = sys.argv[2] if len(sys.argv) > 2 else "uniform"
S = SystemIso(N, 0.3)
A = S.A
x0 = (0.9, 0.35, 0.2)
X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
R2 = A.mul(X, X) + A.mul(Y, Y)
if which == "uniform":            # B = (-jY/2, jX/2, b0)
    j, b0 = 1.2, 0.8
    psi = (-(j**2) / 4 * R2).at[0].set(0.0)
    B = [-(j / 2) * Y, (j / 2) * X, A.const(b0)]
else:                              # B_theta = r (1 + q r^2), B_z = b0 + c r^2 : non-uniform current and shear
    q, b0, c = 0.3, 0.8, -0.25
    g = A.const(1.0) + q * R2                      # B_theta / r
    Bz = A.const(b0) + c * R2
    # p'(r)/r = -(2 g^2 + 2 q r^2 g ... ) computed from radial force balance:
    # d/dr (p + B^2/2) = -B_theta^2 / r  with B_theta = r g
    # (p + B^2/2) as a polynomial in r^2 =: w :  d/dw (p + B^2/2) = -g^2/2
    # p = -int g^2/2 dw - (w g^2 + Bz^2)/2
    w = R2
    g2 = A.mul(g, g)
    intg2 = w + q * A.mul(w, w) + (q**2 / 3) * A.mul(A.mul(w, w), w)   # int (1+qw)^2 dw
    psi = (-0.5 * intg2 - 0.5 * (A.mul(w, g2) + A.mul(Bz, Bz))).at[0].set(0.0)
    B = [-A.mul(g, Y), A.mul(g, X), Bz]
y0 = S.pack(B, psi, jnp.zeros(S.npf))
kvs = [jnp.asarray([-al * x0[1], al * x0[0], be, 0.0, 0.0, al])
       for al, be in [(1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (2, 1), (1, 0.37), (1, -2.3)]]
report(S, y0, kvs, "screw pinch (%s)" % which)
