"""Float probe: exceptional exponents sigma of the linearised level-2..4 system at a Killing datum.
gcd of 6x6 minors of M(sigma) via interpolation and root comparison."""
import numpy as np, itertools
from rigid_probe import M, env, tau
rows_all = list(range(10))   # 0-3: L2 ; 4: C3 ; 5: w11 ; 6,7: e03, conj ; 8,9: e12, conj
deg = {0: 1, 1: 1, 2: 1, 3: 1, 4: 2, 5: 3, 6: 4, 7: 4, 8: 4, 9: 4}

def minor_roots(rows):
    D = sum(deg[r] for r in rows)
    npts = D + 1
    sig = 2.0 * np.exp(2j * np.pi * np.arange(npts) / npts)
    vals = np.array([np.linalg.det(M(s)[rows, :]) for s in sig])
    # interpolate: vals = sum c_k sig^k
    V = np.vander(sig, npts, increasing=True)
    c = np.linalg.solve(V, vals)
    c[np.abs(c) < 1e-9 * np.abs(c).max()] = 0
    nz = np.nonzero(c)[0]
    if len(nz) == 0:
        return None
    c = c[:nz[-1] + 1]
    return np.roots(c[::-1])

sets = [(0, 1, 2, 3, 4, 5), (0, 1, 2, 3, 4, 8), (0, 1, 2, 3, 4, 6), (0, 1, 2, 3, 5, 8), (0, 1, 2, 3, 5, 9),
        (0, 1, 2, 3, 8, 9), (0, 1, 2, 3, 6, 7), (0, 1, 2, 3, 4, 9), (0, 1, 2, 3, 6, 9), (0, 1, 2, 4, 5, 8)]
common = None
for rows in sets:
    r = minor_roots(list(rows))
    if r is None:
        print(rows, "minor identically zero"); continue
    print(rows, "degree", len(r), "roots:", np.round(np.sort_complex(r), 4))
    if common is None:
        common = list(r)
    else:
        common = [x for x in common if np.min(np.abs(r - x)) < 1e-5 * (1 + abs(x))]
print("\ncommon roots of all computed minors:", np.round(common, 6))
for x in common:
    print("  sigma=%s  smallest singular value of M: %.2e" % (np.round(x, 6), np.linalg.svd(M(x), compute_uv=False)[-1]))
