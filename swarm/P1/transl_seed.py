"""Rigidity count at a TRANSLATION-symmetric QS seed (not among the certified seeds of Theorem A), float64 jets.
B = grad A x e_z + B_z(A) e_z,  A = al x^2 + ga y^2 + de (x^3 - 3 x y^2)  (Laplace A = const),  B_z^2 = b0 + 2 be A,
p = p0 - (2(al+ga) + be) A.  QS with u ~ e_z, C != 0, |B| varies on the surfaces.
Prints d_MHS, d_QS, d_sym (K-jets of first-order deformations).  Run: swarm/sw run P1 swarm/P1/transl_seed.py N [eps]"""
import sys
import numpy as np
import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
from pjets import System
from prigidity import counts

N = int(sys.argv[1]); eps = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
S = System(N, 0.3); A = S.A
x0 = (0.45, 0.3, 0.1)
X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
al, ga, de, b0, be = 0.5, 0.9, 0.15, 1.3, 0.4
X2, Y2 = A.mul(X, X), A.mul(Y, Y)
Af = eps * (al * X2 + ga * Y2 + de * (A.mul(X2, X) - 3 * A.mul(X, Y2)))
Bz = A.sqrt(A.const(b0) + 2 * be * Af)
B = [A.d(Af, 1), -A.d(Af, 0), Bz]
psi = (-(2 * eps * (al + ga) + be) * Af).at[0].set(0.0)
y0 = S.fit_c(S.pack(B, psi, jnp.zeros(S.npf)))
print(f"N={N} eps={eps}: |F_qs|={float(jnp.linalg.norm(S.F_qs(y0))):.1e}  Killing defect K=5: {S.killing_defect(y0, 5)[0]:.1e}  C0={float(y0[S.nyc]):.3f}")
rows, info = counts(S, y0, kv0=jnp.array([0., 0., 1., 0., 0., 0.]), verbose=False)
print("  K     :", [r[0] for r in rows[1:N - 2]])
print("  d_MHS :", [r[1] for r in rows[1:N - 2]])
print("  d_QS  :", [r[2] for r in rows[1:N - 2]])
print("  d_sym :", [r[3] for r in rows[1:N - 2]], " gap", "%.1e/%.1e" % info['gap_q'])
