"""M81: float64 (numpy) evaluation of CORE10's rows (c10.load_core) and the CORE10 stage-9 point with nr2, ni2 fixed,
for the arcs (numerical).  Rows as vectors over terms: value, gradient in x = (s1v, s2v, nr2, nr3, ni2), and the term
scale f_abs = sum |terms|."""
import numpy as np
import c10


class CoreF:
    def __init__(self, P=None):
        P = P if P is not None else c10.load_core()
        self.n = len(P)
        self.E = []; self.c = []
        for p in P:
            ks = list(p.keys())
            self.E.append(np.array(ks, dtype=np.int64))
            self.c.append(np.array([float(p[k]) for k in ks]))
        self.md = np.max(np.vstack([e.max(axis=0) for e in self.E]), axis=0)

    def _pw(self, v):
        return [v[i] ** np.arange(self.md[i] + 1, dtype=float) for i in range(8)]

    def ev(self, j, x, prm, grad=False):
        """row j at x (5), prm = (h, g, s): value, f_abs [, gradient (5)]"""
        v = np.concatenate([np.asarray(x, dtype=float), np.asarray(prm, dtype=float)])
        pw = self._pw(v)
        E = self.E[j]
        fac = [pw[i][E[:, i]] for i in range(8)]
        mon = self.c[j].copy()
        for i in range(8):
            mon *= fac[i]
        val = mon.sum(); fab = np.abs(mon).sum()
        if not grad:
            return val, fab
        g = np.empty(5)
        for i in range(5):
            e = E[:, i]
            d = self.c[j] * e * pw[i][np.maximum(e - 1, 0)]
            for k in range(8):
                if k != i:
                    d = d * fac[k]
            g[i] = d.sum()
        return val, fab, g

    def core_newton(self, x, prm, fix=(2, 4), its=8, tol=1e-15):
        """Gauss-Newton on core[0..4] (rows scaled by f_abs) in the coordinates not in `fix`; returns x, max rel resid"""
        x = np.array(x, dtype=float)
        free = [i for i in range(5) if i not in fix]
        for it in range(its):
            F = np.empty(5); J = np.empty((5, len(free))); S = np.empty(5)
            for j in range(5):
                v, fa, g = self.ev(j, x, prm, grad=True)
                F[j] = v / fa; J[j] = g[free] / fa; S[j] = fa
            sc = np.maximum(np.abs(x[free]), 1.0)
            dx, *_ = np.linalg.lstsq(J * sc[None, :], -F, rcond=None)
            dx = dx * sc
            x[free] += dx
            if np.max(np.abs(dx) / np.maximum(np.abs(x[free]), 1.0)) < tol:
                break
        res = max(abs(self.ev(j, x, prm)[0]) / self.ev(j, x, prm)[1] for j in range(5))
        return x, res

    def rows(self, x, prm, rows=c10.INFO):
        out = []
        for j in rows:
            v, fa = self.ev(j, x, prm)
            out.append((v, fa))
        return out


class CoreG:
    """faster float64 rows: terms grouped by x-monomial; the parameter part is summed once per (h, g, s)."""
    def __init__(self, P=None, rows=tuple(range(5)) + tuple(c10.INFO)):
        P = P if P is not None else c10.load_core()
        self.rows = rows
        self.d = {}
        for j in rows:
            p = P[j]
            xm = sorted(set(e[:5] for e in p))
            xi = {e: k for k, e in enumerate(xm)}
            ks = list(p.keys())
            pid = np.array([xi[e[:5]] for e in ks], dtype=np.int64)
            pe = np.array([e[5:] for e in ks], dtype=np.int64)
            cf = np.array([float(p[e]) for e in ks])
            self.d[j] = (np.array(xm, dtype=np.int64), pid, pe, cf)
        self.prm = None

    def set_params(self, prm):
        prm = tuple(float(v) for v in prm)
        if prm == self.prm:
            return
        self.prm = prm
        self.C = {}
        h, g, s = prm
        if not hasattr(self, 'pmax'):
            self.pmax = max(int(v[2].max()) for v in self.d.values()) + 1
        ar = np.arange(self.pmax, dtype=float)
        hp, gp, sp = h ** ar, g ** ar, s ** ar
        for j, (xm, pid, pe, cf) in self.d.items():
            w = cf * hp[pe[:, 0]] * gp[pe[:, 1]] * sp[pe[:, 2]]
            n = len(xm)
            self.C[j] = (np.bincount(pid, weights=w, minlength=n), np.bincount(pid, weights=np.abs(w), minlength=n))

    def ev(self, j, x, grad=False):
        xm = self.d[j][0]
        c, ca = self.C[j]
        x = np.asarray(x, dtype=float)
        pw = [x[i] ** np.arange(xm[:, i].max() + 2, dtype=float) for i in range(5)]
        fac = [pw[i][xm[:, i]] for i in range(5)]
        mon = fac[0] * fac[1] * fac[2] * fac[3] * fac[4]
        val = float(np.dot(c, mon)); fab = float(np.dot(ca, np.abs(mon)))
        if not grad:
            return val, fab
        g = np.empty(5)
        for i in range(5):
            e = xm[:, i]
            d = e * pw[i][np.maximum(e - 1, 0)]
            for k in range(5):
                if k != i:
                    d = d * fac[k]
            g[i] = np.dot(c, d)
        return val, fab, g

    def core_newton(self, x, prm, fix=(2, 4), its=8, tol=1e-15):
        self.set_params(prm)
        x = np.array(x, dtype=float)
        free = [i for i in range(5) if i not in fix]
        for it in range(its):
            F = np.empty(5); J = np.empty((5, len(free)))
            for j in range(5):
                v, fa, g = self.ev(j, x, grad=True)
                F[j] = v / fa; J[j] = g[free] / fa
            sc = np.maximum(np.abs(x[free]), 1.0)
            dx, *_ = np.linalg.lstsq(J * sc[None, :], -F, rcond=None)
            dx = dx * sc
            x[free] += dx
            if np.max(np.abs(dx) / np.maximum(np.abs(x[free]), 1.0)) < tol:
                break
        res = 0.0
        for j in range(5):
            v, fa = self.ev(j, x)
            res = max(res, abs(v) / fa)
        return x, res

    def rowvals(self, x, prm, rows=c10.INFO):
        self.set_params(prm)
        return [self.ev(j, x) for j in rows]
