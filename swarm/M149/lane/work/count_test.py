"""Float test of the count in result.md §2: on the set Z of real chart points with all rows = 0 (constants hFFF and the
five level-5 constants solved), are D R0, D R3 (complex), D R5 four independent real conditions?
(i) rank of their Jacobian w.r.t. the 14 remaining real parameters; (ii) solve D R0 = D R3 = 0 by Newton in three
parameters and look at D R5."""
import sys; sys.path.insert(0, 'work')
import numpy as np, num
from num import ALL, CONST, IDX5
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
ih = ALL.index("hFFF")
names = ("hF", "hFF", "omF", "omG", "lFF", "lFG", "lGG")
def build(z):
    t, x, cR, cI, uR, uI, eI = z[:7]; om = 1.0
    c = cR + 1j * cI
    cs = dict.fromkeys(CONST, 0.0); cs["dl"] = -2j * om
    for k, nm in enumerate(names): cs[nm] = z[7 + k]
    X = num.pack([t, c, np.conj(c), x + 1j * om * t, uR + 1j * uI, uR - 1j * uI, 1j * eI], cs)
    X[ih] = num.ROWS[0](X)
    M, N = num.affine5(X)
    A = np.vstack([M.real, M.imag]); b = -np.concatenate([N.real, N.imag])
    c5, res, rk, sv = np.linalg.lstsq(A, b, rcond=None)
    X[IDX5] = c5
    return X, np.linalg.norm(A @ c5 - b) / np.linalg.norm(b)
def F(z):
    X, rel = build(z)
    Dv = num.Dvec(X)
    d = [num.chartgrad(num.ROWS[i], X) @ Dv for i in (0, 3, 5, 1)]
    s = [np.abs(num.chartgrad(num.ROWS[i], X) * Dv).max() for i in (0, 3, 5, 1)]
    return np.array([d[0].real / s[0], d[1].real / s[1], d[1].imag / s[1], d[2].real / s[2]]), rel, abs(d[3]) / s[3]
z = np.concatenate([[rng.uniform(0.6, 1.4), rng.normal() * 0.5], rng.normal(size=5) * 0.5, rng.normal(size=7)])
f0, rel, dr1 = F(z)
print("random real point of Z: relative residual of the 7 rows after solving 5 constants: %.1e; |D R1| rel: %.1e" % (rel, dr1))
print("  (D R0, Re D R3, Im D R3, D R5), each relative to its term size:", f0)
J = np.zeros((4, 14)); h = 1e-6
for j in range(14):
    zp = z.copy(); zp[j] += h; J[:, j] = (F(zp)[0] - f0) / h
print("  singular values of the 4 x 14 Jacobian:", np.linalg.svd(J, compute_uv=False))
idx = [8, 11, 6]                                   # Newton in hFF, lFF, eta_I for D R0 = D R3 = 0
for it in range(25):
    f, rel, dr1 = F(z)
    if np.abs(f[:3]).max() < 1e-10: break
    Jn = np.zeros((3, 3))
    for k, j in enumerate(idx):
        zp = z.copy(); zp[j] += h; Jn[:, k] = (F(zp)[0][:3] - f[:3]) / h
    step = np.linalg.solve(Jn, -f[:3]); lam = 1.0
    while lam > 1e-3:
        zn = z.copy(); zn[idx] += lam * step
        if np.abs(F(zn)[0][:3]).max() < np.abs(f[:3]).max(): break
        lam /= 2
    z = zn
f, rel, dr1 = F(z)
X, _ = build(z)
print("after Newton: (D R0, Re D R3, Im D R3) = %s ; D R5 (relative) = %.3e ; rows residual %.1e ; |D| = %.2f ; t'/(2t) = %.3f"
      % (np.array2string(f[:3], precision=1), f[3], rel, abs(num.Dvec(X)).max(), 2 * z[2] - z[1]))
