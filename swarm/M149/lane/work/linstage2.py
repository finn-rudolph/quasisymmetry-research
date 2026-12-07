"""Staged search, with box constraints, for failures of the linear test (float): zeros of G[:m], m = 4,5,6,7 (see work/lincont.py),
starting from helices with Re(lambda) = 0 and dR0.v = 0.    python3 -u work/linstage2.py SEED NSTARTS"""
import sys; sys.path.insert(0, 'work')
import time
import numpy as np, linper as LP, lincont as LC
from scipy.optimize import least_squares
rng = np.random.default_rng(int(sys.argv[1])); nst = int(sys.argv[2]); t0 = time.time()
stats = {m: [0, 0] for m in (4, 5, 6, 7)}
LO = np.array([0.1, -4, -4, -8, -8, -8, -8.0]); HI = np.array([6, 4, 4, 8, 8, 8, 8.0])
for st in range(nst):
    z0 = np.array([rng.uniform(0.5, 2.5), rng.normal() * 0.6, rng.normal() * 0.6, *(rng.normal(size=4) * 1.5)])
    try:
        s1 = least_squares(LP.resid, z0, args=(1,), xtol=1e-12, ftol=1e-12)
        if abs(s1.fun[0]) > 1e-7 or s1.x[0] <= 0: continue
        s2 = least_squares(LP.resid, s1.x, args=(2,), xtol=1e-13, ftol=1e-13, gtol=1e-13, max_nfev=300)
        if np.linalg.norm(s2.fun) > 1e-6 or s2.x[0] <= 0: continue
        z = s2.x; line = f"start {st}:"
        for m in (4, 5, 6, 7):
            T = LC.Tracker(7)
            s = least_squares(lambda zz: T.G(zz)[:m], np.clip(z, LO + 1e-9, HI - 1e-9), bounds=(LO, HI), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400)
            nr = np.linalg.norm(s.fun); T.G(s.x); rk, hF, lam, n5 = T.last
            ok = nr < 1e-9 and s.x[0] > 0 and rk == 3 and lam.imag > 1e-3 and np.abs(s.x).max() < 40
            stats[m][0] += 1; stats[m][1] += ok
            line += f"  m={m}: |G|={nr:.1e}{'*' if ok else ' '}(hF={hF:.2f},|r5|={n5:.3f},max|z|={np.abs(s.x).max():.1f})"
            if not ok: break
            z = s.x
            if m == 7:
                print("*** zero of G:", np.array2string(z, precision=10)); LP.report(z, "*** candidate:")
        print(line, f"[{time.time() - t0:.0f}s]", flush=True)
    except Exception as e:
        print("start", st, "failed:", repr(e)[:100], flush=True)
print("reached/zero found per stage:", stats)
