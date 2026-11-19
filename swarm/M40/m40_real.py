"""M40: the REAL question (brief, step 4): is det M zero on real invariant stage-9 jets with g s != 0?

Numerical (float64).  Real invariant stage-9 jets over a rational slice come from msolve over Q (m40_crt.py: essential
coordinates, isolating intervals); they are completed and polished by Newton in the float engine (m40_float.py), then
followed along straight real paths in (h, g, s) by predictor-corrector.  At each jet y:
    D    = det of M restricted to 28 fixed columns (26 odd kernel coordinates chosen once by pivoted QR, dP, du11):
           zero iff y is not transversally rigid in these columns; its SIGN is followed along the path;
    mu   = sigma_min / sigma_max of the 2 x 2 matrix Q^T [c_P, c_u], Q = orthonormal basis of the left kernel of C
           (rank C = 26): mu = 0 iff Pi(y) != 0 (not transversally rigid);
    rho  = |Q^T (c_P v_P + c_u v_u)| / (sigma_max |v|): zero iff the prescribed velocity v lies in Pi(y): (R_A) fails;
    d10  = relative distance of the stage-10 right-hand side from the image of the stage-10 linear system on the
           tangent directions that stage 9 leaves free: zero iff y extends to an invariant stage-10 jet.
"""
import sys, os, json
from fractions import Fraction
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_float import FloatModel

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')


class Real:
    def __init__(self, with10=True):
        self.F = FloatModel(9, verbose=False)
        self.F10 = FloatModel(10, verbose=False) if with10 else None
        self.cols28 = None
        self.free = None

    def load(self, tag):
        d = json.load(open(os.path.join(RUNS, tag + '.json')))
        self.free = list(d['free'])
        ev = d['ev']
        names = d['names']
        idx = [names.index(n) for n in ev]
        esub = [{tuple(int(x) for x in k.split(',')): Fraction(c) for k, c in f.items()} for f in d['esub']]
        pts = []
        for sol in d['real']:
            mid = [(Fraction(a) + Fraction(b)) / 2 for a, b in sol]
            pt = {n: float(v) for n, v in zip(ev, mid)}
            # the eliminated coordinates, exactly (rational arithmetic at the midpoint of the isolating box)
            pw = {}
            for n, f in zip(d['elim'], esub):
                tot = Fraction(0)
                for mon, c in f.items():
                    t = c
                    for i, v in zip(idx, mid):
                        if mon[i]:
                            key = (i, mon[i])
                            if key not in pw:
                                pw[key] = v ** mon[i]
                            t *= pw[key]
                    tot += t
                pt[n] = float(tot)
            pts.append(pt)
        self.ess = list(ev)
        return (float(Fraction(d['h'])), float(Fraction(d['g'])), float(Fraction(d['s']))), ev, pts

    def complete(self, hgs, ev, pt):
        F = self.F
        e = np.zeros(len(F.enames))
        for n, v in pt.items():
            e[F.eidx[n]] = v
        X, c = F.jet(*hgs, e)                 # all 33 coordinates are given (substitution map): only a polish is needed
        e, res, it2 = F.newton(*hgs, e, fixed=set(self.free), maxit=6)
        return e, res

    @staticmethod
    def equilibrate(A, iters=6):
        """positive row and column scalings (powers of two) that bring the entries of A to order 1"""
        A = A.copy()
        r = np.ones(A.shape[0]); c = np.ones(A.shape[1])
        for _ in range(iters):
            m = np.abs(A).max(axis=1); m[m == 0] = 1.0
            f = 2.0 ** -np.round(np.log2(m)); A *= f[:, None]; r *= f
            m = np.abs(A).max(axis=0); m[m == 0] = 1.0
            f = 2.0 ** -np.round(np.log2(m)); A *= f[None, :]; c *= f
        return A, r, c

    def quantities(self, hgs, e, d10=True):
        F = self.F
        h, g, s = hgs
        X, c = F.jet(h, g, s, e)
        Je, Mo, Jx = F.linearise(X, F.dir_hgs())
        no = len(F.onames)
        Ms, rs, cs = self.equilibrate(Mo)                 # rank and sign statements are invariant under these scalings
        C = Ms[:, :no]; cP = Ms[:, no]; cu = Ms[:, no + 1]
        if self.cols28 is None:
            import scipy.linalg as sl
            _, _, piv = sl.qr(C, pivoting=True)
            self.cols28 = sorted(piv[:26].tolist()) + [no, no + 1]
        sign, logdet = np.linalg.slogdet(Ms[:, self.cols28])
        U, sv, Vt = np.linalg.svd(C)
        Q = U[:, 26:]
        G2 = Q.T @ np.column_stack([cP, cu])
        s2 = np.linalg.svd(G2, compute_uv=False)
        q, r = F.q_r(X)
        v = np.array([q + 4 * h * s, -q + (g - 4 * h) * s])
        vs = v / cs[no:no + 2]                             # c_P vP + c_u vu in the scaled columns
        rho = np.linalg.norm(G2 @ vs) / (s2[0] * np.linalg.norm(vs)) if np.linalg.norm(vs) > 0 else float('nan')
        out = dict(res=F.rel_residual(c, Je, e), D=float(sign), logD=float(logdet), mu=float(s2[1] / s2[0]), rho=float(rho),
                   q=float(q), r=float(r), gapC=float(sv[26] / sv[25]) if len(sv) > 26 else 0.0)
        if self.F10 is not None and d10:
            out['d10'] = self.defect10(hgs, e, Je)
        return out, (X, Je, Mo, Jx)

    def defect10(self, hgs, e, Je):
        F10 = self.F10
        e10 = np.zeros(len(F10.enames))
        e10[:len(e)] = e                      # the level <= 8 kernel coordinates come first, in the same order
        X10, c10 = F10.jet(*hgs, e10)
        Je10, _, _ = F10.linearise(X10)
        n9 = len(e)
        # tangent directions of the stage-9 solution set at fixed parameters: kernel of the 28 x 33 stage-9 Jacobian
        J9, r9, c9 = self.equilibrate(Je10[:28, :n9])
        U, sv, Vt = np.linalg.svd(J9)
        null9 = (Vt[28:].T) * c9[:, None]      # 33 x 5: kernel of the stage-9 Jacobian in the original coordinates
        null9 = null9 / np.abs(null9).max(axis=0)
        A = np.hstack([Je10[28:, :n9] @ null9, Je10[28:, n9:]])
        b = c10[28:]
        Ab, rr, cc = self.equilibrate(np.column_stack([A, b]))
        As, bs = Ab[:, :-1], Ab[:, -1]
        x, *_ = np.linalg.lstsq(As, -bs, rcond=1e-10)
        return float(np.linalg.norm(As @ x + bs) / max(np.linalg.norm(bs), 1e-300))

    def step(self, hgs_a, e_a, hgs_b):
        """one predictor-corrector step from a solution at hgs_a to hgs_b; returns e_b or None"""
        F = self.F
        nonfree = np.array([i for i, n in enumerate(F.enames) if n not in self.free])
        X, c = F.jet(*hgs_a, e_a)
        Je, Mo, Jx = F.linearise(X, F.dir_hgs())
        d = np.array(hgs_b) - np.array(hgs_a)
        dcol = np.maximum(np.abs(e_a[nonfree]), 1.0)
        A = Je[:, nonfree] * dcol
        rrow = 1.0 / (np.abs(A).sum(axis=1) + 1e-300)
        try:
            y = np.linalg.solve(A * rrow[:, None], -(Jx @ d) * rrow)
        except np.linalg.LinAlgError:
            return None
        if not np.all(np.isfinite(y)) or np.abs(y).max() > 0.3:      # relative change of any coordinate at most 30 %
            return None
        e = e_a.copy(); e[nonfree] += dcol * y
        e, res, it = F.newton(*hgs_b, e, fixed=set(self.free), maxit=8)
        if res > 1e-9 or np.max(np.abs(e[nonfree] - e_a[nonfree]) / dcol) > 0.5:
            return None
        return e

    def track(self, hgs0, e0, hgs1, n0=200, min_frac=1e-7, log=None):
        """follow a real jet from hgs0 to hgs1; returns list of (tau, e, quantities) and the end status"""
        hgs0 = np.array(hgs0, dtype=float); hgs1 = np.array(hgs1, dtype=float)
        tau, dt = 0.0, 1.0 / n0
        e = e0.copy()
        qn, _ = self.quantities(tuple(hgs0), e, d10=False)
        hist = [(0.0, e.copy(), qn)]
        status = 'end'
        while tau < 1.0 - 1e-15:
            t2 = min(1.0, tau + dt)
            eb = self.step(tuple(hgs0 + tau * (hgs1 - hgs0)), e, tuple(hgs0 + t2 * (hgs1 - hgs0)))
            if eb is None:
                dt /= 2
                if dt < min_frac:
                    status = 'lost at tau=%.6f (fold or blow-up)' % tau
                    break
                continue
            tau, e = t2, eb
            qn, _ = self.quantities(tuple(hgs0 + tau * (hgs1 - hgs0)), e, d10=False)
            hist.append((tau, e.copy(), qn))
            dt = min(1.0 / n0, dt * 1.5)
        return hist, status

    def refine_zero(self, hgs0, hgs1, ta, ea, tb, eb, key='D', iters=45):
        """bisection for a sign change of quantity `key` between two consecutive path points"""
        hgs0 = np.array(hgs0, dtype=float); hgs1 = np.array(hgs1, dtype=float)
        P = lambda t: tuple(hgs0 + t * (hgs1 - hgs0))
        fa = self.quantities(P(ta), ea, d10=False)[0][key]
        for _ in range(iters):
            tm = (ta + tb) / 2
            em = self.step(P(ta), ea, P(tm))
            if em is None:
                break
            fm = self.quantities(P(tm), em, d10=False)[0][key]
            if (fm > 0) == (fa > 0):
                ta, ea, fa = tm, em, fm
            else:
                tb, eb = tm, em
        qn, _ = self.quantities(P(ta), ea)
        return ta, ea, qn
