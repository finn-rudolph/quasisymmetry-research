"""Numerical baseline: how quasisymmetric are the best known optimised equilibria?

Loads DESC's bundled precise-QA / precise-QH (Landreman & Paul 2022, vacuum), a finite-beta
QA and NCSX, and reports the normalised force error and the largest symmetry-breaking
Boozer harmonic of |B| relative to B00 on two surfaces.  These are numerical equilibria:
neither force balance nor the symmetry is exact.

Run:  .venv-desc/bin/python src/desc_baseline.py
"""
import warnings
import numpy as np

warnings.filterwarnings("ignore")
from desc.examples import get
from desc.grid import LinearGrid, QuadratureGrid
from desc.vmec_utils import ptolemy_identity_rev

CASES = ["precise_QA", "precise_QH", "reactor_QA", "NCSX"]


def breaking(eq, rho):
    """max |B_mn| over symmetry-breaking helical harmonics cos/sin(m theta_B - n NFP zeta_B), over B00.
    The helicity (M, N) is taken from the largest non-(0,0) harmonic."""
    g = LinearGrid(rho=np.array([rho]), M=3 * eq.M, N=3 * eq.N, NFP=eq.NFP, sym=False)
    d = eq.compute(["|B|_mn_B", "B modes"], grid=g, M_booz=2 * eq.M, N_booz=2 * eq.N)
    modes = np.asarray(d["B modes"])
    coef = np.asarray(d["|B|_mn_B"]).reshape(-1, modes.shape[0])
    m, n, s, c = ptolemy_identity_rev(modes[:, 1], modes[:, 2], coef)
    amp = np.sqrt(np.asarray(s) ** 2 + np.asarray(c) ** 2)[0]
    m, n = np.asarray(m), np.asarray(n)
    b00 = amp[(m == 0) & (n == 0)][0]
    rest = np.where((m == 0) & (n == 0), 0.0, amp)
    M, N = m[np.argmax(rest)], n[np.argmax(rest)]
    symmetric = (m * N == n * M)
    return (int(M), int(N)), float(amp[~symmetric].max() / b00), float(rest.max() / b00)


if __name__ == "__main__":
    for name in CASES:
        eq = get(name)
        if hasattr(eq, "__len__"):
            eq = eq[-1]
        qg = QuadratureGrid(eq.L_grid, eq.M_grid, eq.N_grid, eq.NFP)
        d = eq.compute(["<|F|>_vol", "<|grad(|B|^2)|/2mu0>_vol", "<beta>_vol"], grid=qg)
        ferr = float(d["<|F|>_vol"] / d["<|grad(|B|^2)|/2mu0>_vol"])
        line = f"{name:11s} NFP={eq.NFP} beta={float(d['<beta>_vol']):.4f}  force error={ferr:.1e}"
        for rho in (0.5, 1.0):
            hel, brk, big = breaking(eq, rho)
            line += f" | rho={rho}: helicity (M,N/NFP)={hel}, symmetric mode {big:.2e}, breaking {brk:.2e}"
        print(line, flush=True)
