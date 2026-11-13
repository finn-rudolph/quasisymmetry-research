"""Exact-jet validation of vqs_jets.py: a polynomial harmonic function invariant under translations along a tilted
axis a (so weak QS holds, |B| varies), built directly in the truncated Taylor algebra; and a generic polynomial.
Run: swarm/sw run C7 swarm/C7/vqs_validate2.py [N]
"""
import sys
import numpy as np
import jax.numpy as jnp
from vqs_jets import VQS

N = int(sys.argv[1]) if len(sys.argv) > 1 else 9
S = VQS(N)
A = S.A
th = 0.4
s, c0 = np.sin(th), np.cos(th)
X = [A.var(ax, 0.0) for ax in range(3)]
a_x = s * X[0] + c0 * X[2]
b_x = c0 * X[0] - s * X[2]
d_x = X[1]
mul = A.mul
re2 = mul(b_x, b_x) - mul(d_x, d_x)
re3 = mul(b_x, re2) - 2 * mul(d_x, mul(b_x, d_x))                 # Re (b + i d)^3 = b^3 - 3 b d^2
re3 = mul(mul(b_x, b_x), b_x) - 3 * mul(b_x, mul(d_x, d_x))
chi = c0 * a_x - s * b_x + 0.3 * re2 + 0.2 * re3
free = [i for i, m in enumerate(map(tuple, A.monos)) if m[2] <= 1 and sum(m) >= 2]
y = jnp.asarray(np.asarray(chi)[free])
print("reconstruction error of the harmonic parametrisation:", float(jnp.max(jnp.abs(S.chi(y) - chi))))
print(f"translation-symmetric polynomial: max|T3| = {float(jnp.max(jnp.abs(S.F(y)))):.2e}, Killing defect = "
      f"{S.killing_defect(y, N - 2):.2e}, rank defect = {S.rank_defect(y, N)[0]:.2e}")
chi2 = chi + 0.25 * (mul(mul(X[0], X[1]), X[2]))                  # xyz is harmonic; breaks the symmetry
y2 = jnp.asarray(np.asarray(chi2)[free])
print(f"same + 0.25 xyz (no symmetry): max|T3| = {float(jnp.max(jnp.abs(S.F(y2)))):.2e}, Killing defect = "
      f"{S.killing_defect(y2, N - 2):.2e}")
