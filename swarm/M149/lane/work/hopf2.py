"""At helices with a centre plane on which d(Xi4) vanishes: the linearised level-5 obstruction (float)."""
import sys; sys.path.insert(0, 'work')
import numpy as np, num, hopf_lib as H
from num import ALL, IDX5
from scipy.optimize import least_squares
np.set_printoptions(linewidth=220, precision=6, suppress=True)
rng = np.random.default_rng(int(sys.argv[1]))
n = 0
for st in range(40):
    z0 = np.array([rng.uniform(0.5, 2), rng.normal() * 0.4, rng.normal() * 0.4, *rng.normal(size=4)])
    s1 = least_squares(H.res, z0, args=(False,), xtol=1e-13, ftol=1e-13)
    r = H.analyse(s1.x)
    if r is None or abs(r[0].real) > 1e-8 or s1.x[0] <= 0: continue
    s2 = least_squares(H.res, s1.x, args=(True,), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=600)
    r2 = H.analyse(s2.x)
    if r2 is None or s2.x[0] <= 0: continue
    lam, alpha, x, tau, ev = r2
    hF = x[ALL.index("hF")].real
    if abs(lam.real) > 1e-7 or abs(alpha) > 1e-6 or hF >= 0 or abs(s2.x[1] + 1j * s2.x[2]) < 0.15: continue
    n += 1
    print(f"--- helix: omega=1 t={s2.x[0]:.8f} q={s2.x[1]:.8f}{s2.x[2]:+.8f}i omF={s2.x[3]:.8f} omG={s2.x[4]:.8f} lFG={s2.x[5]:.8f} lGG={s2.x[6]:.8f}")
    print(f"    tau={tau:.6f} hF={hF:.6f} hFF={x[ALL.index('hFF')].real:.6f} lFF={x[ALL.index('lFF')].real:.6f}; eigenvalues of dD: {np.sort_complex(ev)}")
    print(f"    centre pair +-i nu, nu={lam.imag:.6f} (Re={lam.real:.1e}); normalised |d Xi4 . v| = {abs(alpha):.1e}")
    # centre eigenvector
    J = np.array([num.chartgrad(f, x) for f in num.FIELD]); w, vec = np.linalg.eig(J)
    k = np.argmin(abs(w - lam)); v = vec[:, k] / np.linalg.norm(vec[:, k])
    # level 5: real 2-parameter family of constants at the helix, and d R_i . v affine in them
    ih = ALL.index('hFFF'); x[ih] = 0; x[ih] = num.ROWS[0](x)
    print(f"    hFFF={x[ih].real:.6f} (imag {x[ih].imag:.1e})")
    M, N = num.affine5(x)
    A = np.vstack([M.real, M.imag]); b = -np.concatenate([N.real, N.imag])
    c0, _, rk, sv = np.linalg.lstsq(A, b, rcond=1e-9)
    if rk != 3:
        print('    (level-5 rank', rk, '- skipped)'); continue
    _, _, Vt = np.linalg.svd(A); Kr = Vt[rk:].T                     # kernel basis (5 x (5-rk))
    def dRv(c5):
        y = x.copy(); y[IDX5] = c5
        return np.array([num.chartgrad(num.ROWS[i], y) @ v for i in range(1, 8)])
    base = dRv(c0); cols = [dRv(c0 + Kr[:, j]) - base for j in range(Kr.shape[1])]
    Bm = np.array(cols).T                                           # 7 x 2 complex, real unknowns
    Ar = np.vstack([Bm.real, Bm.imag]); br = -np.concatenate([base.real, base.imag])
    s, *_ = np.linalg.lstsq(Ar, br, rcond=None)
    resid = Ar @ s - br
    print(f"    level 5: rank {rk} (kernel dim {Kr.shape[1]}); |rows at helix| = {abs(M @ c0 + N).max():.1e}; "
          f"min over the family of |dR_i . v|, i=1..7: {np.linalg.norm(resid):.4e}  (unminimised: {np.linalg.norm(br):.4e})", flush=True)
    if n >= 2: break
