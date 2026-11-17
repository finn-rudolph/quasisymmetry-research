"""M36 mono: monodromy on the stage-9 variety at axis-type points over the parameter 3-space (T, u12, u21).

The three parameters (T, u12, u21) are prescribed (complex), (P, u11) and all higher coefficients are unknowns; the
23 free directions of the stage-9 variety are frozen (non-pivot unknowns of a pivoted QR at the base point), which
leaves a square system (680 x 680) whose solutions over a parameter triple are the points of the variety over it.
A solution is tracked along closed loops in the complex parameter space; the end points are the monodromy orbit of the
start point = the fibre of ONE irreducible component over the base triple.

usage: mono.py --base T,u12,u21 [--start file.npz --idx i | --seed s] [--loops 50] [--rad 0.6] [--out file.npz]
                [--inv]   (start from an invariant jet: P = u11 = 0, odd part 0; calibration, expect 535/536 points)
"""
import jetsys  # noqa (thread cap before numpy)
import sys, argparse, time
import numpy as np, scipy.linalg as sla
from jetlib import Solver, PARNAMES

TRIPLE = ('T', 'u12', 'u21')


class Tracker:
    def __init__(self, X0, L=9, thr=1e-11):
        self.sv = sv = Solver(L, 'k', fixpar={nm: 0.0 for nm in TRIPLE}, cplx=True)
        self.S = S = sv.S
        self.pidx = [S.ic[(1, 1, 0)], S.iu[0][(0, 1, 0)], S.iu[1][(1, 0, 0)]]
        self.psgn = np.array([-1.0, 1.0, 1.0])
        X0 = np.asarray(X0, dtype=complex)
        lam = sv.dilation(X0); self.lam = lam
        free = sv.free
        self.cs = lam ** (sv.lev[free] - 1.0); self.rs = lam ** (-(sv.rlev - 1.0))
        self.thr = thr
        self.repivot(X0)
        self.lowmask = (sv.lev >= 3) & (sv.lev <= 6)

    def repivot(self, X):
        """choose the frozen (non-pivot) unknowns and the pivot equations afresh at X"""
        free = self.sv.free
        Js = self.rs[:, None] * self.S.jacobian(X)[:, free] * self.cs[None, :]
        sval = np.linalg.svd(Js, compute_uv=False)
        rank = int((sval > self.thr * sval[0]).sum())
        _, _, piv = sla.qr(Js, pivoting=True, mode='economic')
        pc = np.sort(piv[:rank])
        _, _, pr = sla.qr(Js[:, pc].T, pivoting=True, mode='economic')
        self.pr = np.sort(pr[:rank]); self.pc = pc
        self.cols = free[pc]
        self.rank = rank; self.nullity = len(free) - rank
        self.cond = np.linalg.cond(Js[np.ix_(self.pr, pc)])
        self.rsp = self.rs[self.pr]; self.csp = self.cs[pc]

    def recentre(self, X):
        """replace the unknowns of levels 7..L by the minimum-norm solution (dilation-weighted) of their linear system
        (levels <= 6 fixed): moves the point inside the affine space of free directions only; then new pivots"""
        lev, rlev = self.sv.lev, self.sv.rlev
        H = np.nonzero(lev >= 7)[0]; RH = np.nonzero(rlev >= 7)[0]
        Xz = X.copy(); Xz[H] = 0
        b = self.S.residual(Xz)[RH] * self.rs[RH]
        lamH = self.lam ** (lev[H] - 1.0)
        M = self.rs[RH][:, None] * self.S.jacobian(Xz)[np.ix_(RH, H)] * lamH[None, :]
        y, *_ = np.linalg.lstsq(M, -b, rcond=1e-11)
        Xn = X.copy(); Xn[H] = lamH * y
        self.repivot(Xn)
        Xn, nr, first, ok = self.newton(Xn)
        return Xn, ok

    def triple(self, X):
        return self.psgn * X[self.pidx]

    def setpar(self, X, tr):
        X[self.pidx] = self.psgn * np.asarray(tr)

    def newton(self, X, maxit=6, tol=1e-11):
        """Newton on the square system; returns (X, residual norm, size of the first correction, ok).
        The tolerance is relative to the rounding level of the (scaled) residual, ~ eps |X|^2."""
        first = None
        for it in range(maxit + 1):
            r = self.S.residual(X)[self.pr] * self.rsp
            nr = np.linalg.norm(r)
            tl = max(tol, 3e-14 * (1 + np.linalg.norm(X[self.cols] / self.csp)) ** 2)
            if (nr < tl and it > 0) or it == maxit:
                return X, nr, first, nr < tl
            J = self.rsp[:, None] * self.S.jacobian(X)[np.ix_(self.pr, self.cols)] * self.csp[None, :]
            try:
                y = np.linalg.solve(J, -r)
            except np.linalg.LinAlgError:
                return X, nr, first, False
            if first is None:
                first = np.linalg.norm(y)
            X = X.copy(); X[self.cols] += self.csp * y

    def track(self, X0, path, dt0=0.01, dtmin=1e-7, dtmax=0.02):
        """follow the solution along t -> path(t) (parameter triple), t in [0, 1]: secant predictor, Newton corrector
        on the square system, recentring of the free directions when the high levels grow"""
        X = np.asarray(X0, dtype=complex).copy()
        self.repivot(X)
        t = 0.0; dt = dt0; Xprev = None; tprev = None; trec = -1.0
        nst = 0
        self.high = np.nonzero(self.sv.lev >= 7)[0]; self.lamhigh = self.lam ** (self.sv.lev[self.high] - 1.0)
        hnorm = lambda Z: np.linalg.norm(Z[self.high] / self.lamhigh)
        href = max(1.0, hnorm(X))
        scale = lambda Z: np.linalg.norm(Z[self.cols] / self.csp)
        while t < 1.0 - 1e-14:
            dt = min(dt, 1.0 - t)
            tn = t + dt
            Xp = X.copy()
            if Xprev is not None:
                Xp[self.cols] += (X[self.cols] - Xprev[self.cols]) * (dt / (t - tprev))
            self.setpar(Xp, path(tn))
            Xn, nr, first, ok = self.newton(Xp, maxit=10)
            sc = 1 + scale(X)
            if ok and first is not None and first < 0.3 * sc:
                Xprev, tprev = X, t
                X, t = Xn, tn
                nst += 1
                if first < 0.03 * sc:
                    dt = min(dt * 1.5, dtmax)
                hn = hnorm(X)
                if hn > 4 * href or self.cond > 1e12:
                    Xc, okc = self.recentre(X)
                    if okc:
                        X = Xc; Xprev = None
                    href = max(1.0, hnorm(X))
            else:
                if trec != t:
                    # first failure at this point: recentre the free directions and choose new pivots, retry
                    trec = t
                    Xc, okc = self.recentre(X)
                    if okc:
                        X = Xc; Xprev = None
                    href = max(1.0, hnorm(X))
                    continue
                dt *= 0.5
                if dt < dtmin:
                    return X, t, nst, False
        return X, 1.0, nst, True

    def full_residual(self, X):
        return np.linalg.norm(self.S.residual(X) * self.rs)

    def low(self, X):
        return X[self.lowmask]


def loop_path(base, rng, rad):
    """a closed loop in C^3 based at the triple (T, u12, u21): w = T + u12 goes m times round the circle |w| = |w0|
    (W0 = -4 w never comes near 0), d = T - u12 and u21 move on random circles of radius ~ rad"""
    w0 = base[0] + base[1]; d0 = base[0] - base[1]; c0 = base[2]
    m = int(rng.integers(-1, 2)); m2 = int(rng.integers(1, 3))
    v = (rng.normal(size=4) + 1j * rng.normal(size=4)) * rad

    def path(t):
        e1 = np.exp(2j * np.pi * t) - 1; e2 = np.exp(-2j * np.pi * m2 * t) - 1
        w = w0 * np.exp(2j * np.pi * m * t)
        d = d0 + v[0] * e1 + 0.5 * v[1] * e2
        c = c0 + v[2] * e1 + 0.5 * v[3] * e2
        return np.array([(w + d) / 2, (w - d) / 2, c])
    return path


def same(a, b, tol=1e-6):
    return np.linalg.norm(a - b) < tol * (1 + np.linalg.norm(a))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='')
    ap.add_argument('--start', default=''); ap.add_argument('--idx', type=int, default=0)
    ap.add_argument('--seed', type=int, default=5)
    ap.add_argument('--loops', type=int, default=30)
    ap.add_argument('--rad', type=float, default=0.6)
    ap.add_argument('--out', default='')
    ap.add_argument('--inv', action='store_true')
    ap.add_argument('--maxtime', type=float, default=1e9)
    A = ap.parse_args()
    rng = np.random.default_rng(A.seed)
    t00 = time.time()
    if A.start:
        X0 = np.load(A.start)['X'][A.idx].astype(complex)
    else:
        raise SystemExit('give --start')
    tk = Tracker(X0)
    X0, nr, first, ok = tk.newton(X0)
    base = tk.triple(X0).copy()
    print('base triple (T,u12,u21) =', np.round(base.real, 6), ' start: rank %d nullity %d cond %.1e, |R| %.1e, full residual %.1e'
          % (tk.rank, tk.nullity, tk.cond, nr, tk.full_residual(X0)), flush=True)
    pts = [X0]; hits = [1]; fails = 0
    for lp in range(A.loops):
        if time.time() - t00 > A.maxtime:
            break
        src = int(rng.integers(len(pts)))
        path = loop_path(base, rng, A.rad)
        X1, t, nst, ok = tk.track(pts[src], path)
        if not ok:
            fails += 1
            print('loop %d (from #%d): FAILED at t = %.4f after %d steps (%.0f s)' % (lp, src, t, nst, time.time() - t00), flush=True)
            continue
        fr = tk.full_residual(X1)
        lo = tk.low(X1)
        for j, Y in enumerate(pts):
            if same(lo, tk.low(Y)):
                hits[j] += 1
                print('loop %d (from #%d, %d steps): back at #%d (%.0f s)' % (lp, src, nst, j, time.time() - t00), flush=True)
                break
        else:
            pts.append(X1); hits.append(1)
            P = 2 * X1[tk.S.ic[(0, 2, 0)]]; u11 = X1[tk.S.iu[0][(1, 0, 0)]]
            print('loop %d (from #%d, %d steps): NEW point #%d  P = %.6f%+.6fi  u11 = %.6f%+.6fi  full residual %.1e  (%.0f s)'
                  % (lp, src, nst, len(pts) - 1, P.real, P.imag, u11.real, u11.imag, fr, time.time() - t00), flush=True)
    Pv = np.array([2 * Y[tk.S.ic[(0, 2, 0)]] for Y in pts]); uv = np.array([Y[tk.S.iu[0][(1, 0, 0)]] for Y in pts])
    # distinct second jets among the points
    sj = []
    for a, b in zip(Pv, uv):
        if not any(abs(a - c) + abs(b - d) < 1e-6 * (1 + abs(a) + abs(b)) for c, d in sj):
            sj.append((a, b))
    print('loops %d, failed %d; points in the orbit: %d; distinct (P, u11): %d; hits %s (%.0f s)'
          % (A.loops, fails, len(pts), len(sj), hits if len(hits) < 40 else str(hits[:40]) + '...', time.time() - t00))
    if A.out:
        np.savez_compressed(A.out, X=np.array(pts), base=base, hits=np.array(hits))
