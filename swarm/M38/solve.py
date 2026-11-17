"""M38 solve: Levenberg-Marquardt / Gauss-Newton on the conditions q_4..q_Lq in kernel coordinates (gen.Gen).

Solver(G).fun(p, Lq)        weighted conditions F and Jacobian (parameters through level Lq-1)
Solver.lm(p, Lq, ...)       LM with Marquardt scaling (SVD of the scaled Jacobian); works for under- and overdetermined F
Solver.staged(rng, ...)     random second jet, then stages 4..Lstage one after the other (new random kernel coordinates
                            at each level), as M36's staged Gauss-Newton but in kernel coordinates
"""
import numpy as np
from gen import Gen


class Solver:
    def __init__(self, G, wpow=3.0, walls=None, inv=None, shift=2.0, sig=0.0, amax=0.0, umb=0.0):
        self.G = G
        self.walls = dict(walls or {})
        self.inv = inv                      # (beta, gamma): residuals q_n / N^(n-shift), N = |W0|^(beta/3) |G0|^gamma |H|^(1-beta-gamma)
        self.pin = None                     # (kind, value, weight): extra row pinning an invariant (scan.py)
        self.umb = umb                      # weight of the two extra rows Q = 0 (umbilic stratum; 0: none)
        self.amax = amax                    # wall factor sqrt(1 + (a/amax)^4) (0: none); needs sig > 0
        self.sig = sig                      # sig_min of the wall against the symmetric limit (0: none)
        self.shift = shift                  # shift = 2: 'linear in S, degree n-2 in H' (neutral in the limits H/S -> 0, S/H -> 0)
        # weights: Bombieri norm of [Phi]_(n-4), divided by n^wpow (the conditions carry three derivatives)
        self.w = {n: G.bw[n] / n ** wpow for n in range(4, G.L + 1)}

    def fun(self, p, Lq, jac=True):
        G = self.G
        if jac:
            X, q, D, dq = G.build(p, Lc=Lq - 1, jac=True, Lq=Lq)
            F = np.concatenate([self.w[n] * q[n - 4] for n in range(4, Lq + 1)])
            J = np.vstack([self.w[n][:, None] * dq[n - 4] for n in range(4, Lq + 1)])
            if self.walls:
                eta, deta = self.wall(X, D)
                J = eta * J + np.outer(F, deta)
                F = eta * F
            if self.inv:
                lev = self.levvec(Lq)
                logN, dlogN = self.lognorm(X, D)
                eta = np.exp(-(lev - self.shift) * logN)
                J = eta[:, None] * J - np.outer((lev - self.shift) * eta * F, dlogN)
                F = eta * F
            if self.sig:
                es, des = self.sigwall(p)
                J = es * J
                J[:, :len(des)] += np.outer(F, des)
                F = es * F
            if self.umb:                         # restriction to umbilic second jets: Q = 2 H11 - a H13 + 2 i H12 = 0
                a_, H11, H12, H13 = p[0], p[1], p[2], p[3]
                F = np.concatenate([F, self.umb * np.array([2 * H11 - a_ * H13, 2 * H12], dtype=F.dtype)])
                Ju = np.zeros((2, J.shape[1]), dtype=J.dtype)
                Ju[0, 0] = -self.umb * H13; Ju[0, 1] = 2 * self.umb; Ju[0, 3] = -self.umb * a_; Ju[1, 2] = 2 * self.umb
                J = np.vstack([J, Ju])
            if self.pin:                         # pin one invariant: extra row weight * (I(p) - value)
                kind, val, wt = self.pin
                I, dI = self.invariant(kind, p, X, D)
                F = np.concatenate([F, [wt * (I - val)]])
                J = np.vstack([J, wt * dI[None, :]])
            return F, J, X
        X, q = G.build(p, Lc=Lq - 1, Lq=Lq)
        F = np.concatenate([self.w[n] * q[n - 4] for n in range(4, Lq + 1)])
        if self.walls:
            F = self.wall(X)[0] * F
        if self.inv:
            F = np.exp(-(self.levvec(Lq) - self.shift) * self.lognorm(X)[0]) * F
        if self.sig:
            F = self.sigwall(p)[0] * F
        if self.umb:
            F = np.concatenate([F, self.umb * np.array([2 * p[1] - p[0] * p[3], 2 * p[2]], dtype=F.dtype)])
        if self.pin:
            kind, val, wt = self.pin
            F = np.concatenate([F, [wt * (self.invariant(kind, p, X)[0] - val)]])
        return F, None, X

    def invariant(self, kind, p, X, D=None):
        """scale-free invariants (|S(0)| = 1) and their gradients: 'loga' = log a; 'logw' = log(|W0|^(1/3) / |H|_F);
        'logg' = log(|G0| / |H|_F); 'logh' = log |H|_F (= -log of |S|/|H|)"""
        G = self.G
        if kind == 'loga':
            dI = np.zeros(len(p), dtype=p.dtype); dI[0] = 1 / p[0]
            return np.log(np.abs(p[0])), dI
        if not hasattr(self, '_widx'):
            i2 = G.i2
            self._widx = np.array([i2['c200'], i2['c020'], i2['c002'], i2['c110'], i2['c101'], i2['c011'], G.ic[(1, 0, 2)], G.ic[(0, 1, 2)]])
        v = X[self._widx]
        h2 = 4 * v[0] ** 2 + 4 * v[1] ** 2 + 4 * v[2] ** 2 + 2 * v[3] ** 2 + 2 * v[4] ** 2 + 2 * v[5] ** 2
        gh = np.array([8 * v[0], 8 * v[1], 8 * v[2], 4 * v[3], 4 * v[4], 4 * v[5], 0, 0], dtype=X.dtype) / (2 * h2)
        if kind == 'logh':
            I = 0.5 * np.log(h2); g = gh
        elif kind == 'logg':
            G0 = 4 * v[2]
            I = np.log(np.abs(G0)) - 0.5 * np.log(h2)
            g = -gh.copy(); g[2] += 4 / G0
        elif kind == 'logw':
            W0 = self._w0(v)
            gW = np.zeros(8, dtype=X.dtype)
            for j in range(8):
                h = 1e-6 * max(1.0, abs(v[j]))
                vp = v.copy(); vp[j] += h; vm = v.copy(); vm[j] -= h
                gW[j] = (self._w0(vp) - self._w0(vm)) / (2 * h)
            I = np.log(np.abs(W0)) / 3 - 0.5 * np.log(h2)
            g = gW / (3 * W0) - gh
        else:
            raise ValueError(kind)
        return I, (g @ D[self._widx] if D is not None else None)

    def sigwall(self, p):
        """wall against the symmetric limit: with |S(0)| = 1 the relative strain is sigma = |S| / |grad u(0)|,
        |grad u(0)|^2 = 2 + 2 om^2 + 2 |H u0|^2 (rows/columns: s, t -+ om, +-(H u0)).  Factor sqrt(1 + (sig_min/sigma)^4)
        on all residuals; returns it and its gradient w.r.t. the second-jet parameters (unit normal form only)"""
        a, H11, H12, H13, H23, th, om = p[:7]
        v1 = a * H11 + H13; v2 = a * H12 + H23
        g2 = 2 + 2 * om ** 2 + 2 * v1 ** 2 + 2 * v2 ** 2
        r = (self.sig ** 2 * g2 / 2) ** 2                      # (sig_min / sigma)^4,  sigma^2 = 2 / g2 (|S|_F^2 = 2)
        es = np.sqrt(1 + r)
        dg2 = np.array([4 * v1 * H11 + 4 * v2 * H12, 4 * v1 * a, 4 * v2 * a, 4 * v1, 4 * v2, 0, 4 * om], dtype=p.dtype)
        des = (r / (1 + r)) * es / g2 * dg2
        if self.amax:                                           # wall against the class-(a) limit a -> oo
            ra = (a / self.amax) ** 4
            ea = np.sqrt(1 + ra)
            des = ea * des
            des[0] += es * 2 * ra / (ea * a)
            es = es * ea
        return es, des

    def levvec(self, Lq):
        return np.concatenate([np.full(self.G.C[n].shape[0], float(n)) for n in range(4, Lq + 1)])

    def lognorm(self, X, D=None):
        """log N,  N = |W0|^(beta/3) |G0|^gamma |H|_F^(1-beta-gamma)  (in units |S(0)| = 1; W0 has weight 3, G0 and H
        weight 1, so N is homogeneous of degree 1 in Hess chi): an effective size of Hess chi(0) that vanishes on
        {W0 = 0} (beta > 0) and {G0 = 0} (gamma > 0); with D also d log N / dp"""
        G = self.G; beta, gamma = self.inv
        if not hasattr(self, '_widx'):
            i2 = G.i2
            self._widx = np.array([i2['c200'], i2['c020'], i2['c002'], i2['c110'], i2['c101'], i2['c011'], G.ic[(1, 0, 2)], G.ic[(0, 1, 2)]])
        v = X[self._widx]
        W0 = self._w0(v); G0 = 4 * v[2]
        lg = (lambda z: np.log(z + 0j)) if G.cplx else (lambda z: np.log(np.abs(z)))     # holomorphic for complex jets
        logN = beta / 3 * lg(W0) + gamma * lg(G0)
        rest = 1.0 - beta - gamma
        if abs(rest) > 1e-12:
            h2 = 4 * v[0] ** 2 + 4 * v[1] ** 2 + 4 * v[2] ** 2 + 2 * v[3] ** 2 + 2 * v[4] ** 2 + 2 * v[5] ** 2
            logN = logN + rest / 2 * lg(h2)
        if D is None:
            return logN, None
        gW = np.zeros(8, dtype=X.dtype)
        for j in range(8):
            h = 1e-6 * max(1.0, abs(v[j]))
            vp = v.copy(); vp[j] += h; vm = v.copy(); vm[j] -= h
            gW[j] = (self._w0(vp) - self._w0(vm)) / (2 * h)
        gG = np.zeros(8, dtype=X.dtype); gG[2] = 4
        gl = beta / 3 * gW / W0 + gamma * gG / G0
        if abs(rest) > 1e-12:
            gl = gl + rest / 2 / h2 * np.array([8 * v[0], 8 * v[1], 8 * v[2], 4 * v[3], 4 * v[4], 4 * v[5], 0, 0], dtype=X.dtype)
        return logN, gl @ D[self._widx]

    # ------------------------------------------------------------------ walls (deflation of the degenerate loci)
    def _w0(self, v):
        # v = (c200, c020, c002, c110, c101, c011, chi_xzz/2, chi_yzz/2) -> W0 = F_x G_y - F_y G_x
        H11, H22, H33, H12, H13, H23 = 2 * v[0], 2 * v[1], 2 * v[2], v[3], v[4], v[5]
        Gx = 4 * (H11 * H13 + H12 * H23 + H13 * H33) + 4 * v[6]
        Gy = 4 * (H12 * H13 + H22 * H23 + H23 * H33) + 4 * v[7]
        return 2 * H13 * Gy - 2 * H23 * Gx

    def wall(self, X, D=None):
        """eta = prod sqrt(1 + (x_min/x)^4) over the walls W0, G0 [and sqrt(1 + (|H|/h_max)^4)]; with D also d eta/dp"""
        G = self.G; wl = self.walls
        if not hasattr(self, '_widx'):
            i2 = G.i2
            self._widx = np.array([i2['c200'], i2['c020'], i2['c002'], i2['c110'], i2['c101'], i2['c011'], G.ic[(1, 0, 2)], G.ic[(0, 1, 2)]])
        v = X[self._widx]
        W0 = self._w0(v)
        G0 = 4 * v[2]
        terms = []          # (value x, gradient of x wrt v, x_min, sign)  factor sqrt(1 + (x_min/x)^4)
        eta = 1.0; dlog = np.zeros(8, dtype=X.dtype)
        if 'w' in wl:
            r = (wl['w'] / W0) ** 4
            eta *= np.sqrt(1 + r)
            if D is not None:
                gW = np.zeros(8, dtype=X.dtype)
                for j in range(8):
                    h = 1e-6 * max(1.0, abs(v[j]))
                    vp = v.copy(); vp[j] += h; vm = v.copy(); vm[j] -= h
                    gW[j] = (self._w0(vp) - self._w0(vm)) / (2 * h)
                dlog += -2 * r / (1 + r) / W0 * gW
        if 'g' in wl:
            r = (wl['g'] / G0) ** 4
            eta *= np.sqrt(1 + r)
            if D is not None:
                gG = np.zeros(8, dtype=X.dtype); gG[2] = 4
                dlog += -2 * r / (1 + r) / G0 * gG
        if 'h' in wl:
            h2 = 4 * v[0] ** 2 + 4 * v[1] ** 2 + 4 * v[2] ** 2 + 2 * v[3] ** 2 + 2 * v[4] ** 2 + 2 * v[5] ** 2
            r = (h2 / wl['h'] ** 2) ** 2
            eta *= np.sqrt(1 + r)
            if D is not None:
                gh = np.array([8 * v[0], 8 * v[1], 8 * v[2], 4 * v[3], 4 * v[4], 4 * v[5], 0, 0], dtype=X.dtype)
                dlog += r / (1 + r) / h2 * gh
        if D is None:
            return eta, None
        return eta, eta * (dlog @ D[self._widx])

    def lm(self, p, Lq, maxit=200, ftol=1e-11, mu0=1e-3, stall=25, stall_tol=1e-4, pmax=1e5, amin=1e-5, verbose=False):
        """returns dict(p, f, it, status, X); status in zero / locmin / stall / maxit / blowup"""
        G = self.G
        p = np.array(p, dtype=G.dt)
        F, J, X = self.fun(p, Lq)
        f = np.linalg.norm(F)
        dsc = np.zeros(len(p))
        mu = None; nu = 2.0
        hist = [f]
        status = 'maxit'
        it = 0
        for it in range(1, maxit + 1):
            if f < ftol:
                status = 'zero'; break
            cn = np.linalg.norm(J, axis=0)
            dsc = np.maximum(dsc, np.maximum(cn, 1e-8 * cn.max()))
            Js = J / dsc
            U, sv, Vh = np.linalg.svd(Js, full_matrices=False)
            g = U.conj().T @ F
            if mu is None:
                mu = mu0 * sv[0] ** 2
            grad = np.linalg.norm(sv * g)
            if grad < 1e-13 * max(1.0, f) * sv[0]:
                status = 'locmin'; break
            ok = False
            for _ in range(40):
                d = -(Vh.conj().T @ (sv / (sv ** 2 + mu) * g)) / dsc
                pn = p + d
                if abs(pn[0]) < amin or not np.all(np.isfinite(pn)):
                    mu *= nu; nu *= 2; continue
                try:
                    Fn, _, Xn = self.fun(pn, Lq, jac=False)
                except Exception:
                    mu *= nu; nu *= 2; continue
                fn = np.linalg.norm(Fn)
                pred = f ** 2 - np.linalg.norm(F + J @ d) ** 2
                rho = (f ** 2 - fn ** 2) / max(pred, 1e-300)
                if np.isfinite(fn) and fn < f and rho > 1e-4:
                    ok = True
                    mu = mu * max(1.0 / 3.0, 1 - (2 * rho - 1) ** 3); nu = 2.0
                    break
                mu *= nu; nu *= 2
            if not ok:
                status = 'locmin'; break
            p = pn
            F, J, X = self.fun(p, Lq)
            f = np.linalg.norm(F)
            hist.append(f)
            if verbose:
                print('   it %3d f %.3e mu %.1e |d| %.1e' % (it, f, mu, np.linalg.norm(d)))
            if np.abs(p).max() > pmax:
                status = 'blowup'; break
            if len(hist) > stall and hist[-1] > (1 - stall_tol) * hist[-1 - stall]:
                status = 'stall'; break
        if f < ftol:
            status = 'zero'
        return dict(p=p, f=f, it=it, status=status, X=X, F=F, J=J)

    # ------------------------------------------------------------------ starts
    def random_p2(self, rng, hs=1.0, alog=0.7):
        G = self.G
        r = (lambda: rng.normal() + 1j * rng.normal()) if G.cplx else rng.normal
        a = np.exp(alog * rng.normal()) * (np.exp(1j * rng.uniform(-np.pi, np.pi)) if G.cplx else 1.0)
        if G.unit:
            th = rng.uniform(0, 2 * np.pi) + (1j * rng.normal() * 0.5 if G.cplx else 0.0)
            return np.array([a, hs * r(), hs * r(), hs * r(), hs * r(), th, hs * r()], dtype=G.dt)
        return np.array([a, hs * r(), hs * r(), hs * r(), hs * r(), r(), r(), hs * r()], dtype=G.dt)

    def rand_c(self, rng, n, amp):
        G = self.G
        z = rng.normal(size=n + 5)
        if G.cplx:
            z = z + 1j * rng.normal(size=n + 5)
        return z * amp ** (n - 2)

    def staged(self, rng, Lstage, amp=0.5, hs=1.0, alog=0.7, p2=None, maxit=80, tol=1e-10, verbose=False, vp=True):
        """stage-Lstage jet from a random start: returns (p through level Lstage-1, f, log, ok)"""
        G = self.G
        if p2 is None:
            p2 = self.random_p2(rng, hs, alog)
        p = np.concatenate([p2, self.rand_c(rng, 3, amp)])
        log = []
        for n in range(4, Lstage + 1):
            r = self.lm(p, n, maxit=maxit, ftol=tol)
            p = r['p']
            log.append('%d:%.0e/%d%s' % (n, r['f'], r['it'], '' if r['status'] == 'zero' else '(' + r['status'] + ')'))
            if r['status'] != 'zero':
                return p, r['f'], ' '.join(log), False
            if n < Lstage:
                if vp == 1:
                    p = self.append_level(p, n, rng, amp)
                elif vp == 2:
                    p = np.concatenate([p, 0.05 * self.rand_c(rng, n, amp)])
                else:
                    p = np.concatenate([p, self.rand_c(rng, n, amp)])
        return p, r['f'], ' '.join(log), True

    def append_level(self, p, n, rng=None, amp=None, rcond=1e-3):
        """p through level n-1 -> p through level n: the new kernel coordinates c_n are the least-squares solution of the
        level-(n+1) conditions (affine in c_n) plus, if amp, a random element of the directions that do not enter them"""
        G = self.G
        p0 = np.concatenate([p, np.zeros(n + 5, dtype=G.dt)])
        F, J, _ = self.fun(p0, n + 1)
        m = G.C[n + 1].shape[0]
        Jc = J[-m:, -(n + 5):]; Fc = F[-m:]
        U, s, Vh = np.linalg.svd(Jc, full_matrices=True)
        rk = int((s > rcond * s[0]).sum())
        c = -(Vh[:rk].conj().T @ ((U[:, :rk].conj().T @ Fc) / s[:rk]))
        if amp and rng is not None:
            K = Vh[rk:].conj().T
            z = rng.normal(size=K.shape[1]) + (1j * rng.normal(size=K.shape[1]) if G.cplx else 0)
            c = c + K @ z * amp ** (n - 2)
        p0[-(n + 5):] = c
        return p0
