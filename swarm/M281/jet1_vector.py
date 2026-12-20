"""Where does the near-kernel of the 1-jet system live on the torus?  (M281)
Smallest right singular vector of J^1 at E=1.3, F0=1.8, psi0=0.03, n=2, M=64; print |W0| and |W1| (cylindrical
components summed) on a theta grid (theta = 0 outboard midplane, pi inboard)."""
import sys
import numpy as np
import scipy.linalg as sla
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from jetk import jet_matrix
n, M = int(sys.argv[1]) if len(sys.argv) > 1 else 2, 64
for (E, F0, psi0) in ((1.3, 1.8, 0.03), (1.0, 2.4, 0.03)):
    A = jet_matrix(n, M, 1, psi0, E, F0)
    U, sv, Vh = sla.svd(A, full_matrices=False)
    v = Vh[-1].conj()
    ms = np.arange(-M, M + 1)
    th = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    Em = np.exp(1j * np.outer(th, ms))
    Nm = 2 * M + 1
    # coefficient layout: component c (3) x jet order i (2) x m; column index = c*(2*Nm) + i*Nm + m
    W = np.zeros((2, 3, th.size), dtype=complex)
    for c in range(3):
        for i in range(2):
            W[i, c] = Em @ v[c * 2 * Nm + i * Nm: c * 2 * Nm + (i + 1) * Nm]
    a0 = np.sqrt((abs(W[0])**2).sum(0)); a1 = np.sqrt((abs(W[1])**2).sum(0))
    spec = np.sqrt(sum(abs(v[c * 2 * Nm: c * 2 * Nm + Nm])**2 for c in range(3)))
    print(f"E={E} F0={F0} psi0={psi0} n={n}: sv_min={sv[-1]:.2e}; dominant |m| of W0: "
          f"{ms[np.argsort(spec)[::-1][:4]]}")
    print("  theta/pi  " + " ".join(f"{t/np.pi:5.2f}" for t in th[::2]))
    print("  |W0|/max  " + " ".join(f"{x:5.2f}" for x in (a0 / a0.max())[::2]))
    print("  |W1|/max  " + " ".join(f"{x:5.2f}" for x in (a1 / a1.max())[::2]))
