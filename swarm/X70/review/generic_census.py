"""20 random tori (random lattice, conformal factor, weight): min over ratios of s_min/s_max (0 iff a ratio passes),
min |beta_c| / max |beta_c| over the torus (astra: beta_c is nowhere zero), and resolution check N = 32 vs 48."""
import numpy as np
from torus import Torus, fourier_field

rng = np.random.default_rng(2026)
th = np.linspace(0, np.pi, 360, endpoint=False)
for k in range(20):
    s, r = rng.uniform(-0.4, 0.4), rng.uniform(0.6, 2.0)
    G = [[1.0, s], [s, r]]
    amp = rng.uniform(0.3, 1.0)
    phi = fourier_field(rng, 3, amp)
    lm = fourier_field(rng, 3, amp)
    out = []
    for N in (32, 48):
        T = Torus(N, G, phi, lambda X, Y: np.exp(lm(X, Y)))
        rat = np.array([T.sigma_ratio((np.cos(t), np.sin(t)))[0] for t in th])
        nz = []
        for t in th[::10]:
            bx, by = T.beta((np.cos(t), np.sin(t)))
            nb = np.sqrt(bx * bx + by * by)
            nz.append(nb.min() / nb.max())
        out.append((rat.min(), th[rat.argmin()], min(nz)))
    print(f"torus {k:2d} amp {amp:.2f}: min s-ratio {out[0][0]:.3e} (N=32) {out[1][0]:.3e} (N=48) at theta {out[1][1]:.3f}; "
          f"min |beta|/max |beta| {out[1][2]:.3e}")
