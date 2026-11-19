"""(W) profile test on the oscillator-class iota=2 families (Landreman tau0=0; Issan et al. 2610.07304 family 1).
Field-line map (u,v,zeta) -> x from refs/equilibria_without_stellarator_symmetry.tex eq. f1_xyz_map; zeta is field-line
time up to the constant Omega (dl/|B| = dzeta/Omega), so (W) <=> |B|(zeta) is the same on every line of a surface up to a
zeta-shift. Shift-invariant data: Fourier moduli |c_k| of |B|^2(zeta) and the moments mean(|B|^(2m)).
Also checks force balance / div numerically via finite differences? No: only the map; |B| = Omega |dx/dzeta|."""
import numpy as np, sys
eps, tau0 = float(sys.argv[1]), float(sys.argv[2])
a, b = np.sqrt(1+eps), np.sqrt(1-eps)
Om = np.sqrt(1-tau0**2); gam = np.arcsin(tau0); zc = -tau0/(2*Om**2); ua = -Om**2*eps/2
def X(u, v, z):
    L = np.sqrt((1+np.sqrt(1-4*(u*u+v*v)))/2)
    x = a/Om*(L*np.cos(z) + (u*np.cos(z)+v*np.sin(z))/L)
    y = b/Om*(L*np.sin(z) + (v*np.cos(z)-u*np.sin(z))/L)
    zz = zc + (v*np.cos(2*z+gam) - u*np.sin(2*z+gam))/Om**2
    return np.array([x, y, zz])
n = 512
zet = 2*np.pi*np.arange(n)/n
for r in (0.05, 0.15):
    rows = []
    for chi in 2*np.pi*np.arange(8)/8:
        u, v = ua + r*np.cos(chi), r*np.sin(chi)
        h = 1e-6
        dX = (X(u, v, zet+h) - X(u, v, zet-h))/(2*h)
        B2 = Om**2*np.sum(dX**2, axis=0)
        c = np.abs(np.fft.rfft(B2))/n
        rows.append([np.sqrt(B2.max()), np.sqrt(B2.min()), np.mean(B2), np.mean(B2**2), c[2], c[4], c[6]])
    rows = np.array(rows)
    spread = (rows.max(0)-rows.min(0))/np.abs(rows.mean(0))
    print(f"eps={eps} tau0={tau0} r={r}: relative spread over 8 lines of [Bmax, Bmin, <B^2>, <B^4>, |c2|, |c4|, |c6|] =",
          np.array2string(spread, precision=2))
