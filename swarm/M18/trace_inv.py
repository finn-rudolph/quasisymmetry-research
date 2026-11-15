"""M18: trace the 1-parameter family (mod gauge) of invariant (stellarator-symmetric) stage-10 jets and measure the
stage-11 obstruction along it.

Gauge (invariant jets, axis e_x): rotation about e_x and chi-scaling -> B0 = (0, 0, 1); spatial scaling -> |X_2| fixed
(the level-2 block is renormalised after every corrector step by the exact weighted scaling X_l -> lam^(l-1) X_l).
Family parameter: p = u0_y (u0 = (0, p, 1)); stepped from the start value, corrector = min-norm Gauss-Newton on the
invariant stage-10 equations with chi_1 and u0_y held fixed.
Stage-11 obstruction r(p): with levels <= 8 fixed at the traced stage-10 jet, the invariant stage-11 equations are affine
in levels 9..11 (2h > 12); r = min over levels 9..11 of the apolar-weighted residual norm (exact linear least squares).
r = 0 iff the levels <= 8 extend to an invariant stage-11 jet.  Also reported: sigma, |dF x dG|, |X_2|, max coefficient.
usage: trace_inv.py jet_L10.npy step nsteps"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]; sys.argv = sys.argv[:1]
from inv_cont import masks, apolar, diagnostics
from vj import Stage

X10 = np.load(args[0]); step = float(args[1]); nsteps = int(args[2])
dirs = [int(v) for v in args[3].split(',')] if len(args) > 3 else [+1, -1]
tag = args[4] if len(args) > 4 else 'trace'
S = Stage(10, None); cm, rm = masks(S); cs, rs = apolar(S)
S11 = Stage(11, None); cm11, rm11 = masks(S11); cs11, rs11 = apolar(S11)
R = S.R
H, hdeg, free = R.harmonic_basis()
# column indices: chi_1 coefficients, u0 components
chi1 = [i for i, c in enumerate(S.cols) if c[0] == 'chi' and c[1] == 1]
u0 = {c[2]: i for i, c in enumerate(S.cols) if c[0] == 'u' and c[1] == 1}


def rescale(X, lam, Sx):
    Y = X.copy()
    for l in range(1, Sx.L + 1):
        Y[Sx.collev == l] *= lam ** (l - 1)
    return Y


def gauge(X):
    """rotate about e_x so that B0 = (0, 0, b), scale chi (u -> u/mu) so b = 1, scale space so |X_2| = 1"""
    chi, u = S.fields(X)
    b = np.array([R.d(chi, k)[0] for k in range(3)])
    th = np.arctan2(b[1], b[2])                   # rotate (y,z) so that b_y = 0
    c_, s_ = np.cos(th), np.sin(th)
    Rot = np.array([[1, 0, 0], [0, c_, -s_], [0, s_, c_]])
    # rotate the jet: chi'(x) = chi(Rot^T x), u'(x) = Rot u(Rot^T x)  -> use sympy-free numeric re-expansion
    import itertools
    from vj import hom
    # build new chi, u by evaluating monomial transforms
    Mx = {}
    def mono_rot(m):
        # x^a y^b z^c with (x,y,z) = Rot^T (X,Y,Z): expand as polynomial in X,Y,Z
        key = m
        if key in Mx:
            return Mx[key]
        RT = Rot.T
        poly = {(0, 0, 0): 1.0}
        for var, e in enumerate(m):
            for _ in range(e):
                new = {}
                for mm, v in poly.items():
                    for k in range(3):
                        if RT[var, k] != 0:
                            m2 = list(mm); m2[k] += 1; m2 = tuple(m2)
                            new[m2] = new.get(m2, 0.0) + v * RT[var, k]
                poly = new
        Mx[key] = poly
        return poly
    def rot_series(f):
        g = R.zero()
        for i, m in enumerate(R.mons):
            if f[i] != 0:
                for m2, v in mono_rot(m).items():
                    g[R.idx[m2]] += f[i] * v
        return g
    chi2 = rot_series(chi)
    ur = [rot_series(u[k]) for k in range(3)]
    u2 = [sum(Rot[i, k] * ur[k] for k in range(3)) for i in range(3)]
    Y = S.pack(chi2, u2)
    bz = np.hypot(b[1], b[2])
    Y[S.collev >= 1] = Y[S.collev >= 1]
    # chi -> chi / bz, u -> u * bz : chi columns divided, u columns multiplied
    for i, c in enumerate(S.cols):
        Y[i] = Y[i] / bz if c[0] == 'chi' else Y[i] * bz
    n2 = np.linalg.norm(Y[S.collev == 2])
    return rescale(Y, 1.0 / n2, S)


def correct(X, held, maxit=60, tol=1e-11):
    for it in range(maxit):
        F = S.residual(X)[rm]
        nF = np.linalg.norm(rs[rm] * F)
        if nF < tol:
            return X, True, nF
        free_ = cm.copy(); free_[held] = False
        J = S.jacobian(X)[np.ix_(rm, free_)]
        Js = (rs[rm][:, None] * J) * cs[free_][None, :]
        U, s, Vt = np.linalg.svd(Js, full_matrices=False)
        k = int((s > 1e-12 * s[0]).sum())
        d = -(Vt[:k].T @ ((U[:, :k].T @ (rs[rm] * F)) / s[:k]))
        X = X.copy(); X[free_] += cs[free_] * d
    return X, False, nF


def obstruction11(X):
    """min over levels 9..11 of the weighted invariant stage-11 residual, levels <= 8 fixed (exact affine LSQ)"""
    Y = np.zeros(S11.nunk); Y[S11.collev <= 10] = X
    Y[S11.collev >= 9] = 0.0
    F0 = S11.residual(Y)
    hi = cm11 & (S11.collev >= 9)
    J = S11.jacobian(Y)[np.ix_(rm11, hi)]            # exact: residual is affine in levels 9..11 here
    Fw = rs11[rm11] * F0[rm11]
    Jw = (rs11[rm11][:, None] * J) * cs11[hi][None, :]
    sol, *_ = np.linalg.lstsq(Jw, -Fw, rcond=1e-13)
    Y2 = Y.copy(); Y2[hi] += cs11[hi] * sol
    F1 = S11.residual(Y2)
    return float(np.linalg.norm(rs11[rm11] * F1[rm11])), float(np.abs(F1).max()), Y2


def obstruction10(X):
    Y = X.copy(); Y[S.collev >= 9] = 0.0
    F0 = S.residual(Y); hi = cm & (S.collev >= 9)
    J = S.jacobian(Y)[np.ix_(rm, hi)]
    sol, *_ = np.linalg.lstsq((rs[rm][:, None] * J) * cs[hi][None, :], -rs[rm] * F0[rm], rcond=1e-13)
    Y[hi] += cs[hi] * sol
    return float(np.linalg.norm(rs[rm] * S.residual(Y)[rm]))


X = gauge(X10)
held = np.zeros(S.nunk, bool); held[chi1] = True; held[u0[1]] = True
X, ok, nF = correct(X, held)
p0 = X[u0[1]]
print(f"start: gauge-fixed corrector ok {ok} |F| {nF:.1e}, p = u0_y = {p0:.6f}", flush=True)
log = []
for direction in dirs:
    Xc = X.copy(); p = p0
    for k in range(nsteps + 1):
        if k > 0:
            p = p + direction * step
            Xc = Xc.copy(); Xc[u0[1]] = p
            Xc, ok, nF = correct(Xc, held)
            Xc = gauge(Xc); Xc, ok, nF = correct(Xc, held)
            if not ok and nF > 1e-9:
                print(f"  p = {p:.4f}: corrector failed |F| {nF:.1e}; stop this direction", flush=True)
                break
            np.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs', f'{tag}_last{direction:+d}.npy'), Xc)
        d = diagnostics(S, Xc, cm, rm)
        r11, r11max, _ = obstruction11(Xc)
        r10 = obstruction10(Xc)
        rec = dict(p=float(p), r11=r11, r11max=r11max, r10_check=r10, sigma=d['sigma'], cross=d['FxG'], G0=d['G0'],
                   dimT=d['dim_inv_tangent'], lev2=d['lev2'], maxcoef=d['maxcoef'])
        log.append(rec)
        rec['gradF'] = float(np.linalg.norm(d['gradF'])); rec['gradG'] = float(np.linalg.norm(d['gradG']))
        print(f"  p {p:+.4f}: r11 {r11:.3e} (max {r11max:.1e}), r10 {r10:.1e}, sigma {d['sigma']:.3f}, |dF| {rec['gradF']:.3f} |dG| {rec['gradG']:.3f} "
              f"|dFxdG| {d['FxG']:.3f}, dimT {d['dimT'] if 'dimT' in d else d['dim_inv_tangent']}, max {d['maxcoef']:.1f}",
              flush=True)
        if k == 0 and direction == -1:
            continue
json.dump(log, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs', f'{tag}.json'), 'w'), indent=1)
