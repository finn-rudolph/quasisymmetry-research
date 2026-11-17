"""M38 vp: variable projection for the stage-Lq conditions.  With the levels < Llin fixed (default Llin = 6: the 5-jet;
M36 Lemma 1), the conditions q_4..q_Lq are AFFINE in the kernel coordinates c_Llin..c_(Lq-1) (the residual
normalisation of Solver depends on levels <= 3 only).  VP minimises over these linear variables exactly and runs
Levenberg-Marquardt on the remaining ones (Kaufman's reduced Jacobian = joint Gauss-Newton step from a c-optimal point).
"""
import numpy as np


class VP:
    def __init__(self, sv, Lq=10, Llin=6, rcond=1e-11):
        self.sv = sv; self.G = sv.G; self.Lq = Lq
        self.nlow = self.G.npar(Llin - 1)
        self.nhigh = self.G.npar(Lq - 1) - self.nlow
        self.rcond = rcond

    def eval(self, plow, c):
        """one evaluation with Jacobian at (plow, c); returns projected residual, reduced Jacobian, optimal c, aux"""
        p = np.concatenate([plow, c])
        F, J, X = self.sv.fun(p, self.Lq)
        L = J[:, self.nlow:]; Jl = J[:, :self.nlow]
        U, s, Vh = np.linalg.svd(L, full_matrices=False)
        rk = int((s > self.rcond * s[0]).sum())
        U = U[:, :rk]
        g = U.conj().T @ F
        Li = Vh[:rk].conj().T / s[:rk]                       # L^+ = Li U^H
        cn = c - Li @ g
        Fs = F - U @ g
        Jr = Jl - U @ (U.conj().T @ Jl)
        return Fs, Jr, cn, dict(Li=Li, U=U, Jl=Jl, rk=rk, smin=s[rk - 1] / s[0])

    def lm(self, plow, c=None, maxit=300, ftol=1e-11, mu0=1e-3, stall=30, stall_tol=1e-4, pmax=1e6, amin=1e-5,
           stop=None, verbose=False):
        """stop(X-free invariants) optional callable on (plow) -> True to abort ('wall').
        returns dict(p (full), plow, c, f, it, status)"""
        G = self.G
        plow = np.array(plow, dtype=G.dt)
        if c is None:
            c = np.zeros(self.nhigh, dtype=G.dt)
        Fs, Jr, c, aux = self.eval(plow, c)
        f = np.linalg.norm(Fs)
        dsc = np.zeros(self.nlow)
        mu = None; nu = 2.0
        hist = [f]; status = 'maxit'; it = 0
        for it in range(1, maxit + 1):
            if f < ftol:
                status = 'zero'; break
            cn_ = np.linalg.norm(Jr, axis=0)
            dsc = np.maximum(dsc, np.maximum(cn_, 1e-8 * cn_.max()))
            U, sv_, Vh = np.linalg.svd(Jr / dsc, full_matrices=False)
            g = U.conj().T @ Fs
            if mu is None:
                mu = mu0 * sv_[0] ** 2
            if np.linalg.norm(sv_ * g) < 1e-13 * max(1.0, f) * sv_[0]:
                status = 'locmin'; break
            ok = False
            for _ in range(30):
                d = -(Vh.conj().T @ (sv_ / (sv_ ** 2 + mu) * g)) / dsc
                pn = plow + d
                if abs(pn[0]) < amin or not np.all(np.isfinite(pn)):
                    mu *= nu; nu *= 2; continue
                cp = c - aux['Li'] @ (aux['U'].conj().T @ (aux['Jl'] @ d))
                try:
                    Fn, Jn, cn, auxn = self.eval(pn, cp)
                except Exception:
                    mu *= nu; nu *= 2; continue
                fn = np.linalg.norm(Fn)
                pred = f ** 2 - np.linalg.norm(Fs + Jr @ d) ** 2
                rho = (f ** 2 - fn ** 2) / max(pred, 1e-300)
                if np.isfinite(fn) and fn < f and rho > 1e-4:
                    ok = True
                    mu = mu * max(1.0 / 3.0, 1 - (2 * rho - 1) ** 3); nu = 2.0
                    break
                mu *= nu; nu *= 2
            if not ok:
                status = 'locmin'; break
            plow, c, Fs, Jr, aux, f = pn, cn, Fn, Jn, auxn, fn
            hist.append(f)
            if verbose and it % verbose == 0:
                print('   it %4d f %.3e mu %.1e rk %d smin %.1e' % (it, f, mu, aux['rk'], aux['smin']))
            if max(np.abs(plow).max(), np.abs(c).max()) > pmax:
                status = 'blowup'; break
            if stop is not None and stop(plow):
                status = 'wall'; break
            if len(hist) > stall and hist[-1] > (1 - stall_tol) * hist[-1 - stall]:
                status = 'stall'; break
        if f < ftol:
            status = 'zero'
        return dict(p=np.concatenate([plow, c]), plow=plow, c=c, f=f, it=it, status=status, hist=np.array(hist))
