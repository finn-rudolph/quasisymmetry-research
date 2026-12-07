"""Float test (complex chart points, independent bars): on the common zero set of R0..R7, are D(R_i) zero?
Random complex point; constants hFFF and the five level-5 constants solved linearly (R0, R3..R7); the remaining two
conditions (R1 = R2 = 0) solved by Newton in (u, v).  Then D R_i = grad(R_i) . D at fixed constants.
Run: python3 -u work/bianchi_test.py SEED NTRIALS      (about 1 minute per trial)
"""
import sys; sys.path.insert(0, 'work')
import numpy as np, num
from num import ALL, IDX5
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
iu, iv, ih = ALL.index("u"), ALL.index("v"), ALL.index("hFFF")
def E(x):
    M, N = num.affine5(x)
    ph = np.linalg.solve(M[2:], -N[2:])
    return (M[:2] @ ph + N[:2]), ph
for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 3):
    x = rng.normal(size=21) + 1j * rng.normal(size=21); x[IDX5] = 0
    x[ih] = 0; x[ih] = num.ROWS[0](x)                  # R0 = Xi4 - hFFF = 0   (u, v change below: redo after Newton)
    for it in range(40):
        x[ih] = 0; x[ih] = num.ROWS[0](x)
        e, ph = E(x)
        if abs(e).max() < 1e-11: break
        J = np.zeros((2, 2), dtype=complex); h = 1e-6
        for k, j in enumerate((iu, iv)):
            xp = x.copy(); xp[j] += h; xp[ih] = 0; xp[ih] = num.ROWS[0](xp)
            J[:, k] = (E(xp)[0] - e) / h
        step = np.linalg.solve(J, -e); lam = 1.0
        while lam > 1e-4:
            xn = x.copy(); xn[[iu, iv]] += lam * step; xn[ih] = 0; xn[ih] = num.ROWS[0](xn)
            if abs(E(xn)[0]).max() < abs(e).max(): break
            lam /= 2
        x = xn
    x[ih] = 0; x[ih] = num.ROWS[0](x)
    e, ph = E(x); x[IDX5] = ph
    Dv = num.Dvec(x)
    G = np.array([num.chartgrad(r, x) for r in num.ROWS])
    dr = G @ Dv; sc = np.abs(G * Dv[None, :]).max(axis=1)
    print(f"trial {trial}: max|R_i| = {abs(num.rows(x)).max():.1e}, |D| = {abs(Dv).max():.2f}")
    print("   |D R_i| / (size of its terms), i = 0..7:", np.array2string(np.abs(dr) / sc, precision=1), flush=True)
