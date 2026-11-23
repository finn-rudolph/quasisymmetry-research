"""M79: predictor-corrector tracker for E_T's kernel form in the plane family (etfast.PlaneSys).

Unknowns Y = (X, h) in C^12; parameters p = (a, b, c, d) of the plane a h + b g + c s = d; a path is a polygon of
parameter vertices, each edge p(t) = p0 + t (p1 - p0), t in [0, 1].  The h-plane loops of the brief are polygons of
vertices (1, 0, 0, h_k).

Step: cubic Hermite predictor from the last two accepted points and their tangents (Euler on the first step of an
edge); Newton corrector, at most 3 iterations, one evaluation (F, J) and one 12 x 12 solve per iteration (rows and
columns scaled); the Jacobian of the last iteration also gives the tangent at the new point (no extra evaluation).
Accept when Newton converges to tol = max(tol0, 2e-15 x cond(scaled J)) (capped at tolcap) within 3 iterations, with
first update d1 <= d1max and contraction d2 / d1 <= thmax (when d1 is above the noise floor).  Step size: grow by
min(2, 0.9 (target / d1)^(1/4)) after an acceptance, halve after a rejection; fail below dtmin or when |Y| > 1e9.
Norm: max_i |v_i| / max(|Y_i|, 1).
"""
import numpy as np

OPTS = dict(target=1e-4, d1max=1e-3, thmax=0.1, tol0=1e-9, tolcap=1e-6, dt0=0.02, dtmin=1e-9, maxsteps=20000,
            ymax=1e9)


def wnorm(v, Y):
    return float(np.max(np.abs(v) / np.maximum(np.abs(Y), 1.0)))


def scaled(J, Y):
    c = np.maximum(np.abs(Y), 1.0)
    A = J * c[None, :]
    r = np.max(np.abs(A), axis=1)
    r[r == 0] = 1.0
    return A / r[:, None], c, r


def solve(J, B, Y, cond=False):
    """solve J x = B (B a vector or n x k) with row and column scaling"""
    A, c, r = scaled(J, Y)
    if B.ndim == 1:
        x = c * np.linalg.solve(A, B / r)
    else:
        x = c[:, None] * np.linalg.solve(A, B / r[:, None])
    if cond:
        sv = np.linalg.svd(A, compute_uv=False)
        return x, sv[0] / max(sv[-1], 1e-300)
    return x


class Tracker:
    def __init__(self, PS, **kw):
        self.PS = PS
        self.o = dict(OPTS); self.o.update(kw)
        self.stats = dict(steps=0, rejects=0, evals=0)

    def newton(self, Y, p, maxit=3, dp=None):
        """returns (ok, Y, d1, theta, tangent or None)"""
        o = self.o
        d1 = None; prev = None; theta = 0.0
        for k in range(maxit):
            G, J = self.PS.G(Y, p)
            self.stats['evals'] += 1
            if dp is not None:
                B = np.stack([-G, -self.PS.Gt(Y, dp)], axis=1)
            else:
                B = -G[:, None]
            try:
                x, cnd = solve(J, B, Y, cond=(k == 0))  if k == 0 else (solve(J, B, Y), None)
            except np.linalg.LinAlgError:
                return False, Y, 1.0, 1.0, None
            if k == 0:
                tol = min(max(o['tol0'], 2e-15 * cnd), o['tolcap'])
            dY = x[:, 0]
            nd = wnorm(dY, Y)
            Y = Y + dY
            if k == 0:
                d1 = nd
            else:
                if prev > 1e-12:
                    theta = max(theta, nd / prev)
                if nd > tol and nd > o['thmax'] * prev:
                    return False, Y, d1, theta, None
            if nd < tol:
                tan = x[:, 1] if dp is not None else None
                return True, Y, d1, theta, tan
            prev = nd
        return False, Y, d1, theta, None

    def edge(self, Y, p0, p1):
        """track Y (a solution at p0) to p1; returns (Y or None, steps)"""
        o = self.o
        dp = p1 - p0
        t, dt = 0.0, o['dt0']
        G, J = self.PS.G(Y, p0)
        self.stats['evals'] += 1
        tan = solve(J, -self.PS.Gt(Y, dp), Y)
        prev = None
        steps = 0
        while t < 1.0:
            if steps > o['maxsteps'] or dt < o['dtmin'] or not np.all(np.isfinite(Y)) or np.max(np.abs(Y)) > o['ymax']:
                return None, steps
            dt = min(dt, 1.0 - t)
            if prev is None:
                Yp = Y + dt * tan
            else:
                tq, Yq, Tq = prev
                hh = t - tq
                s = 1.0 + dt / hh
                s2, s3 = s * s, s * s * s
                Yp = ((2 * s3 - 3 * s2 + 1) * Yq + (s3 - 2 * s2 + s) * hh * Tq + (-2 * s3 + 3 * s2) * Y
                      + (s3 - s2) * hh * tan)
            ok, Yc, d1, theta, tn = self.newton(Yp, p0 + (t + dt) * dp, dp=dp)
            steps += 1
            if ok and d1 <= o['d1max'] and (theta <= o['thmax'] or d1 < 1e-8):
                prev = (t, Y, tan)
                t += dt; Y = Yc; tan = tn
                if t >= 1.0:
                    break
                fac = 2.0 if d1 <= 0 else min(2.0, 0.9 * (o['target'] / d1) ** 0.25)
                dt *= max(fac, 0.5)
            else:
                self.stats['rejects'] += 1
                dt *= 0.5
        self.stats['steps'] += steps
        return Y, steps

    def path(self, Y, verts):
        """track along the polygon verts (list of parameter vectors); returns (Y or None, steps)"""
        n = 0
        for pa, pb in zip(verts[:-1], verts[1:]):
            Y, st = self.edge(Y, pa, pb)
            n += st
            if Y is None:
                return None, n
        return Y, n

    def polish(self, Y, p, its=6):
        """Newton at p to the noise floor; returns (Y, residual relative to the term scale, last update)"""
        nd = 1.0
        best = None
        for k in range(its):
            G, J = self.PS.G(Y, p)
            try:
                dY = solve(J, -G, Y)
            except np.linalg.LinAlgError:
                break
            nd = wnorm(dY, Y)
            Y = Y + dY
            if nd < 1e-13:
                break
        return Y, self.PS.residual(Y, p), nd


def hplane(h):
    return np.array([1.0, 0.0, 0.0, h], dtype=complex)


def ylift(X, h=1.0):
    return np.concatenate([np.asarray(X, dtype=complex), [h]])
