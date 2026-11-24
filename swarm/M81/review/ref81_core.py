"""Referee of M81: CORE10 at a real E_T jet, written independently of M81's c10.py / c10f.py.

CORE10 (rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz) is read by M65's sha256-pinned loader
(swarm/M65/prior/realfib.py: dict x-exponent (s1v, s2v, nr2, nr3, ni2) -> dict (h0, g0, s0)-exponent -> int).
  F64       float64 evaluation of a set of rows and their x-Jacobian at fixed parameters (numpy; my own);
  track     continuation of a fibre point of core[0..4] from parameters p0 to p1 (float64 Newton corrector, secant
            predictor, step halving);
  ball part M65's FastPoly (swarm/M65/m65_core.py; rigorous arb evaluation of a polynomial and its 8 partials at
            ball arguments) for Newton at high precision, the parametric Krawczyk test and the rows on the box; the
            Krawczyk operator itself is written here.
"""
import os, sys, math
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M65', 'prior'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M65'))
import realfib as RF            # noqa: E402
INFO = (8, 5, 9, 6, 17)


class F64:
    """rows as float64 polynomials in x at fixed (h, g, s)"""
    def __init__(self, raw, rows):
        self.rows = tuple(rows)
        self.E, self.T = [], []
        for j in rows:
            q = raw[j]
            ex = list(q.keys())
            self.E.append(np.array(ex, dtype=np.int64))
            self.T.append([list(q[e].items()) for e in ex])
        self.par = None

    def at(self, h, g, s):
        self.C, self.CA = [], []
        for T in self.T:
            c = np.array([sum(float(v) * h ** a * g ** b * s ** cc for (a, b, cc), v in L) for L in T])
            ca = np.array([sum(abs(float(v) * h ** a * g ** b * s ** cc) for (a, b, cc), v in L) for L in T])
            self.C.append(c); self.CA.append(ca)
        self.par = (h, g, s)
        return self

    def F(self, x, absval=False):
        x = np.asarray(x, dtype=float)
        out = []
        for E, C, CA in zip(self.E, self.C, self.CA):
            mon = np.prod(x[None, :] ** E, axis=1)
            out.append(np.sum((CA if absval else C) * (np.abs(mon) if absval else mon)))
        return np.array(out)

    def FJ(self, x):
        x = np.asarray(x, dtype=float)
        Fv, J, S = [], [], []
        for E, C, CA in zip(self.E, self.C, self.CA):
            P = x[None, :] ** E
            mon = np.prod(P, axis=1)
            Fv.append(np.sum(C * mon)); S.append(np.sum(CA * np.abs(mon)))
            row = []
            for i in range(5):
                Em = E.copy(); Em[:, i] = np.maximum(Em[:, i] - 1, 0)
                d = E[:, i] * np.prod(x[None, :] ** Em, axis=1)
                row.append(np.sum(C * d))
            J.append(row)
        return np.array(Fv), np.array(J), np.array(S)


def newton64(f, x, its=12, tol=1e-13):
    """Newton on core[0..4] at f's parameters; returns x, converged, relative residual"""
    x = np.array(x, dtype=float)
    last = np.inf
    for it in range(its):
        Fv, J, S = f.FJ(x)
        sc = np.maximum(np.abs(x), 1.0)
        try:
            d = np.linalg.solve(J * sc[None, :], -Fv) * sc
        except np.linalg.LinAlgError:
            return x, False, np.inf
        if not np.all(np.isfinite(d)):
            return x, False, np.inf
        step = np.max(np.abs(d) / sc)
        if it > 1 and step > 0.5 * last:          # no contraction: the float64 noise floor, or divergence
            Fv, J, S = f.FJ(x)
            return x, bool(last < 1e-8), float(np.max(np.abs(Fv) / np.maximum(S, 1e-300)))
        x = x + d
        last = step
        if step < tol:
            Fv, J, S = f.FJ(x)
            return x, True, float(np.max(np.abs(Fv) / np.maximum(S, 1e-300)))
    Fv, J, S = f.FJ(x)
    return x, bool(last < 1e-8), float(np.max(np.abs(Fv) / np.maximum(S, 1e-300)))


def track(f, x0, p0, p1, nmin=4, maxhalve=12):
    """continue the fibre point x0 of core[0..4] from parameters p0 to p1 (straight segment)"""
    p0 = np.array(p0, dtype=float); p1 = np.array(p1, dtype=float)
    t, dt = 0.0, 1.0 / nmin
    x, xprev, tprev = np.array(x0, dtype=float), None, None
    halves = 0
    while t < 1.0 - 1e-15:
        tn = min(1.0, t + dt)
        pr = x if xprev is None else x + (x - xprev) * (tn - t) / (t - tprev)
        f.at(*(p0 + tn * (p1 - p0)))
        xn, ok, res = newton64(f, pr, its=8, tol=1e-12)
        if ok and np.max(np.abs(xn - pr) / np.maximum(np.abs(x), 1.0)) < 0.1:
            xprev, tprev, x, t = x, t, xn, tn
            dt = min(dt * 1.5, 0.25)
        else:
            dt /= 2
            halves += 1
            if halves > maxhalve * 4 or dt < 1e-6:
                return None
    f.at(*p1)
    x, ok, res = newton64(f, x, its=10, tol=1e-14)
    return x if ok else None


# ------------------------------------------------------------------------------------------- balls (python-flint)
class Ball:
    def __init__(self, raw):
        import m65_core as MC
        self.FP = {j: MC.FastPoly(raw[j]) for j in list(range(5)) + list(INFO)}
        self.FA = {j: MC.FastPoly(raw[j], absolute=True) for j in list(range(5)) + list(INFO)}

    def FJ(self, xs, par, rows=range(5), deriv=True):
        """xs: 5 arb, par: 3 arb (h, g, s); values and x-Jacobian (arb)"""
        v = list(xs) + list(par)
        Fv, J = [], []
        for j in rows:
            val, d = self.FP[j].eval(v, deriv=deriv)
            Fv.append(val); J.append(d[:5] if deriv else None)
        return Fv, J

    def newton(self, x, par, prec, its=40):
        """Newton at midpoint parameters (arb midpoints), returns list of arb (exact midpoints), last rel step"""
        import flint
        from flint import arb, arb_mat
        flint.ctx.prec = prec
        x = [arb(arb(v).mid()) for v in x]
        par = [arb(p.mid()) if isinstance(p, arb) else arb(p) for p in par]
        last = float('inf')
        for it in range(its):
            Fv, J = self.FJ(x, par)
            A = arb_mat([[J[r][c].mid() for c in range(5)] for r in range(5)])
            b = arb_mat([[-Fv[r].mid()] for r in range(5)])
            d = A.solve(b, nonstop=True)
            x = [arb((x[c] + d[c, 0]).mid()) for c in range(5)]
            st = max(float(abs(d[c, 0]).mid()) / max(float(abs(x[c]).mid()), 1.0) for c in range(5))
            if st == 0 or st < 2.0 ** (-(prec - 30)):
                last = st
                break
            last = st
        return x, last

    def krawczyk(self, m, P, rho, prec):
        """parametric Krawczyk: m 5 exact arb midpoints, P = (h, g, s) arb balls; X = m +- 2^-rho max(|m|, 1).
        K(X, P) = m - Y F(m, P) + (I - Y J(X, P)) (X - m) inside int X => for every p in P one zero of core[0..4]
        in X, J(., p) invertible on X."""
        import flint
        from flint import arb, arb_mat
        flint.ctx.prec = prec
        r = [max(abs(v.mid()), arb(1)) * arb(2) ** (-rho) for v in m]
        r = [arb(t.upper()) for t in r]
        X = [arb(v.mid(), t) for v, t in zip(m, r)]
        Fm, _ = self.FJ([arb(v.mid()) for v in m], P, deriv=False)
        _, JX = self.FJ(X, P)
        A = arb_mat([[JX[i][j].mid() for j in range(5)] for i in range(5)])
        Yi = A.inv(nonstop=True)
        Y = [[arb(Yi[i, j].mid()) for j in range(5)] for i in range(5)]
        ok, worst = True, 0.0
        for i in range(5):
            k = arb(m[i].mid()) - sum((Y[i][l] * Fm[l] for l in range(5)), arb(0))
            for j in range(5):
                e = arb(1 if i == j else 0) - sum((Y[i][l] * JX[l][j] for l in range(5)), arb(0))
                k += e * (X[j] - arb(m[j].mid()))
            inside = bool(k.lower() > X[i].lower()) and bool(k.upper() < X[i].upper())
            ok = ok and inside
            dev = max(abs(float((k.upper() - m[i].mid()).mid())), abs(float((m[i].mid() - k.lower()).mid())))
            worst = max(worst, dev / float(r[i].mid()))
        return ok, worst, X

    def rows(self, X, P, prec):
        """certified signs of the informative rows on X x P; log10 |f(mid)| / f_abs(|mid|)"""
        import flint
        from flint import arb
        flint.ctx.prec = prec
        v = list(X) + list(P)
        vm = [arb(t.mid()) for t in v]
        va = [abs(t) for t in vm]
        out = []
        for j in INFO:
            val, _ = self.FP[j].eval(v, deriv=False)
            vmid, _ = self.FP[j].eval(vm, deriv=False)
            sc, _ = self.FA[j].eval(va, deriv=False)
            sg = '+' if val > 0 else ('-' if val < 0 else '0')
            rel = abs(float(vmid.mid())) / float(sc.mid())
            out.append((j, sg, math.log10(rel) if rel > 0 else -999.0))
        return out


def track_ball(B, x0, p0, p1, prec=256, nmin=4, maxsteps=400):
    """continuation of a fibre point of core[0..4] from p0 to p1 (3 exact rationals each, as fmpq), in arb midpoint
    arithmetic at PREC bits (for paths that float64 cannot follow: huge coordinates, condition up to 1e40).
    Secant predictor, Newton corrector (relative steps), step halving.  Returns the limit (list of arb) or None."""
    import flint
    from flint import arb, arb_mat, fmpq
    flint.ctx.prec = prec
    P0 = [arb(v) for v in p0]; D = [arb(b) - arb(a) for a, b in zip(p0, p1)]

    def newton(x, par, its=10):
        last = None
        for it in range(its):
            Fv, J = B.FJ(x, par)
            A = arb_mat([[J[r][c].mid() for c in range(5)] for r in range(5)])
            d = A.solve(arb_mat([[-Fv[r].mid()] for r in range(5)]), nonstop=True)
            try:
                st = max(float(abs(d[c, 0]).mid()) / max(float(abs(x[c]).mid()), 1.0) for c in range(5))
            except Exception:
                return None
            if not (st == st) or st == float('inf'):
                return None
            if last is not None and st > 0.5 * last and st > 2.0 ** (-(prec - 40)):
                return None
            x = [arb((x[c] + d[c, 0]).mid()) for c in range(5)]
            last = st
            if st < 2.0 ** (-(prec - 40)):
                return x
        return x if last < 2.0 ** (-(prec // 2)) else None
    t, dt = 0.0, 1.0 / nmin
    x = [arb(v) for v in x0]
    xprev, tprev = None, None
    steps = 0
    while t < 1.0 and steps < maxsteps:
        steps += 1
        tn = min(1.0, t + dt)
        par = [P0[i] + D[i] * arb(tn) for i in range(3)]
        if xprev is None:
            pr = x
        else:
            lam = arb(tn - t) / arb(t - tprev)
            pr = [arb((x[c] + (x[c] - xprev[c]) * lam).mid()) for c in range(5)]
        xn = newton(pr, par)
        if xn is not None and max(float(abs(xn[c] - pr[c]).mid()) / max(float(abs(x[c]).mid()), 1.0) for c in range(5)) < 0.05:
            xprev, tprev, x, t = x, t, xn, tn
            dt = min(dt * 1.5, 0.25)
        else:
            dt /= 2
            if dt < 1e-7:
                return None
    if t < 1.0:
        return None
    par = [arb(v) for v in p1]
    return newton(x, par, its=20)


def track_robust(B, x0, p0, p1, nsteps=50, prec=256, depth=6, budget=200):
    """continuation in arb at PREC bits on a fixed grid of NSTEPS steps (each halved up to DEPTH times when Newton
    fails or the corrector moves more than 20 % of the scale; at most BUDGET corrector calls): Newton up to 25
    iterations without track_ball's contraction test (which aborts on slowly contracting paths of large
    derivative).  Returns the limit or None."""
    import flint
    from flint import arb, arb_mat
    flint.ctx.prec = prec
    P0 = [arb(v) for v in p0]; D = [arb(b) - arb(a) for a, b in zip(p0, p1)]

    def newton(x, par):
        for it in range(25):
            Fv, J = B.FJ(x, par)
            A = arb_mat([[J[r][c].mid() for c in range(5)] for r in range(5)])
            d = A.solve(arb_mat([[-Fv[r].mid()] for r in range(5)]), nonstop=True)
            try:
                st = max(float(abs(d[c, 0]).mid()) / max(float(abs(x[c]).mid()), 1.0) for c in range(5))
            except Exception:
                return None
            if not (st == st) or st > 1e6 or (it >= 12 and st > 1e-3):
                return None
            x = [arb((x[c] + d[c, 0]).mid()) for c in range(5)]
            if st < 2.0 ** (-(prec - 40)):
                return x
        return None

    count = [0]

    def step(x, xprev, t0, t1, tprev, lev):
        count[0] += 1
        if count[0] > budget:              # at most BUDGET corrector calls per path
            return None
        par = [P0[i] + D[i] * arb(t1) for i in range(3)]
        if xprev is None:
            pr = x
        else:
            lam = arb(t1 - t0) / arb(t0 - tprev)
            pr = [arb((x[c] + (x[c] - xprev[c]) * lam).mid()) for c in range(5)]
        xn = newton(pr, par)
        if xn is not None and max(float(abs(xn[c] - pr[c]).mid()) / max(float(abs(x[c]).mid()), 1.0) for c in range(5)) < 0.2:
            return xn, x, t0
        if lev >= depth:
            return None
        tm = (t0 + t1) / 2
        r = step(x, xprev, t0, tm, tprev, lev + 1)
        if r is None:
            return None
        xm, xp, tp = r
        r = step(xm, x if xp is x else xp, tm, t1, t0 if xp is x else tp, lev + 1)
        return r
    x, xprev, tprev, t = [arb(v) for v in x0], None, None, 0.0
    for k in range(1, nsteps + 1):
        t1 = k / nsteps
        r = step(x, xprev, t, t1, tprev, 0)
        if r is None:
            return None
        xn, xp, tp = r
        xprev, tprev, x, t = x, t, xn, t1
    return x
