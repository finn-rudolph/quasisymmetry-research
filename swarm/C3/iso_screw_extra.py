"""Which of the first-order isodynamic deformations of a screw pinch change Omega_T ?
G(y) := (curl t).grad(t.curl t), t = B/|B|  (= Omega_T up to the factor of the T-normalisation; zero iff
Omega = t.curl t is constant on the Bernoulli/pressure leaves, the hypothesis of branch I of Theorem B).
rank of dG restricted to the kernel of the linearised isodynamic system = number of independent directions
that leave branch I. Symmetric directions (profiles, rigid motions) have dG = 0."""
import sys
import numpy as np
import jax, jax.numpy as jnp
from piso import SystemIso
from prigidity import kernel

N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
S = SystemIso(N, 0.3); A = S.A
x0 = (0.9, 0.35, 0.2); j, b0 = 1.2, 0.8
X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
psi = (-(j**2) / 4 * (A.mul(X, X) + A.mul(Y, Y))).at[0].set(0.0)
y0 = S.pack([-(j / 2) * Y, (j / 2) * X, A.const(b0)], psi, jnp.zeros(S.npf))

def G(y):
    B, psi, c = S.unpack(y)
    binv = A.inv(A.sqrt(A.dot(B, B)))
    t = [A.mul(B[i], binv) for i in range(3)]
    w = A.curl(t)
    Om = A.dot(t, w)
    return A.dot(w, A.grad(Om))

print("G at seed (max abs):", float(jnp.max(jnp.abs(G(y0)))))
Jq = np.asarray(S.J_qs(y0))
Zq, r, gap, dq = kernel(Jq)
Zphys = Zq * dq[:, None]
dG = np.asarray(jax.jacfwd(G)(y0))                       # [n, ny]
for Kg in (1, 2, 3):
    rows = np.arange(A.nd[Kg])                            # coefficients of G up to degree Kg (exact up to N-2)
    M = dG[rows] @ Zphys
    sv = np.linalg.svd(M, compute_uv=False)
    print("deg <= %d of dG on the kernel (dim %d): singular values" % (Kg, Zq.shape[1]), np.array2string(sv[:6], precision=3))
