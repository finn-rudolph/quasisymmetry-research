"""Periodic solutions of the linearisation of (S') at real helices (float exploration, omega = 1).

At a real stationary chart point P* (helix) the linearised system is w' = J w, J = dD(P*), together with
dR_i(P*) w = 0 for i = 0, 1, 2, 5 (the other rows follow by the linearised identities (A1), (A2)).  A periodic
solution is w = Re(e^{i nu s} v), J v = i nu v, nu > 0 real.  Conditions on the helix z = (t, cR, cI, omF, omG, lFG,
lGG):  (1) Re(lambda) = 0;  (2) dR_0 . v = 0 (complex);  (3) for some real level-5 constants with R_1 = R_2 = R_5 = 0
at the helix (a real 2-parameter family): dR_1 . v = dR_2 . v = dR_5 . v = 0.

    python3 -u work/linper.py SEED NSTARTS       # searches for helices satisfying (1)-(3)
"""
import sys; sys.path.insert(0, 'work')
import numpy as np, num, hopf_lib as H
from num import ALL, IDX5, NV
from scipy.optimize import least_squares
np.set_printoptions(linewidth=220, precision=6, suppress=True)


class FP:
    def __init__(self, E, c):
        self.E, self.c = E, c.astype(complex)
        if len(c):
            self.lo = E.min(axis=0); self.hi = E.max(axis=0)
            self.used = [j for j in range(NV) if self.lo[j] != 0 or self.hi[j] != 0]
            self.idx = [E[:, j] - self.lo[j] for j in self.used]

    def __call__(self, x):
        if not len(self.c):
            return 0j
        val = self.c.copy()
        for j, ix in zip(self.used, self.idx):
            tab = x[j] ** np.arange(self.lo[j], self.hi[j] + 1)
            val *= tab[ix]
        return val.sum()


def split(p):
    """row = N + sum_k M_k c_k (affine in the five level-5 constants)."""
    E, c = p.E, p.c
    deg = E[:, IDX5].sum(axis=1)
    assert deg.max() <= 1
    N = FP(E[deg == 0], c[deg == 0])
    Ms = []
    for j in IDX5:
        m = E[:, j] == 1
        E2 = E[m].copy(); E2[:, j] = 0
        Ms.append(FP(E2, c[m]))
    return N, Ms


LEVEL5 = (1, 2, 5)
SPL = {i: split(num.ROWS[i]) for i in range(1, 8)}
R0 = FP(num.ROWS[0].E, num.ROWS[0].c)
IH = ALL.index('hFFF')


def dirder(f, x, v):
    """exact directional derivative of the polynomial f along the chart vector v (analytic partials, cached)"""
    if not hasattr(f, "der"):
        f.der = []
        for j in range(7):
            if len(f.c) == 0:
                f.der.append(None); continue
            m = f.E[:, j] != 0
            if not m.any():
                f.der.append(None); continue
            E2 = f.E[m].copy(); ej = E2[:, j].copy(); E2[:, j] -= 1
            f.der.append(FP(E2, f.c[m] * ej))
    return sum(v[j] * f.der[j](x) for j in range(7) if f.der[j] is not None)


def helix(z):
    x, tau = H.stationary(z)
    x[IH] = 0; x[IH] = R0(x)
    J = np.array([num.chartgrad(f, x) for f in num.FIELD])
    ev, vec = np.linalg.eig(J)
    cand = [k for k in range(7) if ev[k].imag > 1e-3]
    if not cand:
        return None
    k = min(cand, key=lambda k: abs(ev[k].real))
    v = vec[:, k] / np.linalg.norm(vec[:, k])
    k0 = np.argmax(abs(v)); v = v * np.conj(v[k0]) / abs(v[k0])
    return x, tau, ev, ev[k], v


def level5(x, v, rows=LEVEL5):
    """returns (residual vector after minimising over the admissible real constants, rank at the helix, c5, scale)"""
    M0 = np.array([[m(x) for m in SPL[i][1]] for i in rows]); N0 = np.array([SPL[i][0](x) for i in rows])
    dM = np.array([[dirder(m, x, v) for m in SPL[i][1]] for i in rows]); dN = np.array([dirder(SPL[i][0], x, v) for i in rows])
    A = np.vstack([M0.real, M0.imag]); b = -np.concatenate([N0.real, N0.imag])
    sc = np.linalg.norm(M0, axis=1) + 1e-300; sc = np.concatenate([sc, sc])     # one scale per complex row
    c0, _, rk, sv = np.linalg.lstsq(A / sc[:, None], b / sc, rcond=1e-8)
    _, _, Vt = np.linalg.svd(A / sc[:, None]); K = Vt[rk:].T
    base = dM @ c0 + dN; cols = dM @ K
    s_row = abs(dN) + abs(dM) @ abs(c0) + 1e-300
    Ar = np.vstack([(cols / s_row[:, None]).real, (cols / s_row[:, None]).imag])
    br = -np.concatenate([(base / s_row).real, (base / s_row).imag])
    s, *_ = np.linalg.lstsq(Ar, br, rcond=None)
    return Ar @ s - br, rk, c0 + K @ s, np.linalg.norm(br), abs(M0 @ c0 + N0).max() / abs(N0).max()


def resid(z, stage):
    r = helix(z)
    if r is None:
        return np.full({1: 1, 2: 3, 3: 9}[stage], 10.0)
    x, tau, ev, lam, v = r
    out = [lam.real]
    if stage >= 2:
        g = num.chartgrad(num.ROWS[0], x)
        al = dirder(R0, x, v) / np.linalg.norm(g)
        out += [al.real, al.imag]
    if stage >= 3:
        r5, rk, c5, nb, cons = level5(x, v)
        if rk != 3:
            return np.full(9, 10.0)
        out += list(r5)
    return np.array(out)


def report(z, tag=""):
    x, tau, ev, lam, v = helix(z)
    hF = x[ALL.index('hF')].real
    print(f"{tag} omega=1 t={z[0]:.10f} q={z[1]:.10f}{z[2]:+.10f}i omF={z[3]:.10f} omG={z[4]:.10f} lFG={z[5]:.10f} lGG={z[6]:.10f}")
    print(f"    tau={tau:.8f} hF={hF:.8f} hFF={x[ALL.index('hFF')].real:.8f} lFF={x[ALL.index('lFF')].real:.8f} hFFF={x[IH].real:.8f}")
    print(f"    eigenvalues of dD: {np.sort_complex(ev)}")
    g = num.chartgrad(num.ROWS[0], x)
    print(f"    centre: lambda={lam:.3e}; |dR0.v|/|dR0| = {abs(dirder(R0, x, v)) / np.linalg.norm(g):.2e}")
    r5, rk, c5, nb, cons = level5(x, v)
    print(f"    level 5 (rows 1,2,5): rank at helix {rk}, relative residual at helix {cons:.1e}; scaled |dR.v| minimised over the family: {np.linalg.norm(r5):.3e} (unminimised {nb:.3e})")
    r7, rk7, c7, nb7, cons7 = level5(x, v, rows=tuple(range(1, 8)))
    print(f"    level 5 (all rows 1..7): rank {rk7}, residual at helix {cons7:.1e}; minimised scaled |dR.v| = {np.linalg.norm(r7):.3e}")
    print(f"    constants (hFFFF, mFFF, mFFG, mFGG, mGGG) = {c5}", flush=True)
    return hF, np.linalg.norm(r5)


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1])); nst = int(sys.argv[2])
    import time
    t0 = time.time()
    found = 0
    for st in range(nst):
        z0 = np.array([rng.uniform(0.5, 2.5), rng.normal() * 0.6, rng.normal() * 0.6, *(rng.normal(size=4) * 1.5)])
        try:
            s1 = least_squares(resid, z0, args=(1,), xtol=1e-12, ftol=1e-12)
            if abs(s1.fun[0]) > 1e-7 or s1.x[0] <= 0: continue
            s2 = least_squares(resid, s1.x, args=(2,), xtol=1e-13, ftol=1e-13, gtol=1e-13, max_nfev=300)
            if np.linalg.norm(s2.fun) > 1e-6 or s2.x[0] <= 0: continue
            s3 = least_squares(resid, s2.x, args=(3,), xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=400)
        except Exception as e:
            print("start", st, "failed:", repr(e)[:80]); continue
        nr = np.linalg.norm(s3.fun)
        ok = nr < 1e-7 and s3.x[0] > 0
        print(f"start {st}: stage-3 residual {nr:.3e} (stage-2 start had {np.linalg.norm(resid(s2.x, 3)):.3e}); t={s3.x[0]:.4f} |q|={abs(s3.x[1] + 1j * s3.x[2]):.4f}  [{time.time() - t0:.0f}s]", flush=True)
        if ok:
            found += 1
            report(s3.x, tag=f"*** candidate {found}:")
    print("done; candidates:", found)
