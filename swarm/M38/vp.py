"""M38 vp: variable projection for the stage-Lq conditions.  With the levels < Llin fixed (default Llin = 6: the 5-jet;
M36 Lemma 1), the conditions q_4..q_Lq are AFFINE in the kernel coordinates c_Llin..c_(Lq-1) (the residual
normalisation of Solver depends on levels <= 3 only).  VP minimises over these linear variables exactly (Tikhonov
filter tau = rcond * s_max instead of a hard rank cut: the reduced residual stays continuous) and runs
Levenberg-Marquardt on the remaining ones (Kaufman's reduced Jacobian = joint Gauss-Newton step from a c-optimal point),
with geodesic acceleration (Transtrum-Sethna): second directional derivative of F along the joint step by one extra
residual evaluation.
"""
import numpy as np


class VP:
    def __init__(self, sv, Lq=10, Llin=6, rcond=1e-9, geo=True):
        self.sv = sv; self.G = sv.G; self.Lq = Lq
        self.nlow = self.G.npar(Llin - 1)
        self.nhigh = self.G.npar(Lq - 1) - self.nlow
        self.rcond = rcond
        self.geo = geo
        self.shiftF = None                  # optional constant subtracted from F (planted-zero tests)
        self.plantA = None                  # (p*, V): planted zero set p* + span(V) (see fun)

    def fun(self, p, jac=True):
        F, J, X = self.sv.fun(p, self.Lq, jac=jac)
        if self.shiftF is not None:
            F = F - self.shiftF
        if self.plantA is not None:
            # planted zero SET: F'(p) = F(p) - F(pi(p)), pi = projection of the 5-jet parameters onto the affine
            # plane p* + span(V) (kernel coordinates of levels >= 6 unchanged; F' stays affine in them)
            pst, V = self.plantA
            pl = p[:self.nlow]
            pA = np.concatenate([pst + V @ (V.T @ (pl - pst)), p[self.nlow:]])
            FA, JA, _ = self.sv.fun(pA, self.Lq, jac=jac)
            F = F - FA
            if jac:
                J = J.copy()
                J[:, :self.nlow] -= (JA[:, :self.nlow] @ V) @ V.T
                J[:, self.nlow:] -= JA[:, self.nlow:]
        return F, J, X

    def eval(self, plow, c):
        """one evaluation with Jacobian at (plow, c); returns projected residual, reduced Jacobian, optimal c, aux"""
        p = np.concatenate([plow, c])
        F, J, X = self.fun(p)
        L = J[:, self.nlow:]; Jl = J[:, :self.nlow]
        U, s, Vh = np.linalg.svd(L, full_matrices=False)
        tau2 = (self.rcond * s[0]) ** 2
        w = s ** 2 / (s ** 2 + tau2)                          # filter factors
        g = U.conj().T @ F
        Li = Vh.conj().T * (s / (s ** 2 + tau2))             # regularised L^+ = Li U^H
        cn = c - Li @ g
        Fs = F - U @ (w * g)
        Jr = Jl - U @ (w[:, None] * (U.conj().T @ Jl))
        return Fs, Jr, cn, dict(Li=Li, U=U, w=w, Jl=Jl, L=L, rk=int((w > 0.5).sum()), smin=s[int((w > 0.5).sum()) - 1] / s[0])

    def lm(self, plow, c=None, maxit=300, ftol=1e-11, mu0=1e-2, stall=30, stall_tol=1e-4, pmax=1e5, cmax=1e12, amin=1e-5,
           verbose=False, mu=None, gtol=1e-9, hgeo=0.1, ageo=0.75):
        """returns dict(p (full), plow, c, f, it, status, ...); status zero / locmin / nostep / stall / maxit / blowup"""
        G = self.G
        plow = np.array(plow, dtype=G.dt)
        if c is None:
            c = np.zeros(self.nhigh, dtype=G.dt)
        Fs, Jr, c, aux = self.eval(plow, c)
        f = np.linalg.norm(Fs)
        dsc = np.zeros(self.nlow)
        nu = 2.0; grel = np.inf; nacc = 0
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
            grel = np.linalg.norm(sv_ * g) / (sv_[0] * f)        # |J^T F| / (|J| |F|) in scaled variables
            if grel < gtol:
                status = 'locmin'; break
            ok = False
            for _ in range(30):
                filt = sv_ / (sv_ ** 2 + mu)
                d = -(Vh.conj().T @ (filt * g)) / dsc
                wc = -aux['Li'] @ (aux['U'].conj().T @ (aux['Jl'] @ d))       # predicted change of c
                dd = d
                if self.geo:
                    # second directional derivative of F along the joint step V = (d, wc)
                    try:
                        Fh, _, _ = self.fun(np.concatenate([plow + hgeo * d, c + hgeo * wc]), jac=False)
                    except Exception:
                        mu *= nu; nu *= 2; continue
                    JV = aux['Jl'] @ d + aux['L'] @ wc
                    F2 = 2 * (Fh - Fs - hgeo * JV) / hgeo ** 2
                    F2s = F2 - aux['U'] @ (aux['w'] * (aux['U'].conj().T @ F2))
                    acc = -(Vh.conj().T @ (filt * (U.conj().T @ F2s))) / dsc
                    if 2 * np.linalg.norm(acc * dsc) > ageo * np.linalg.norm(d * dsc) * 2:      # |a| / |v| > ageo
                        mu *= nu; nu *= 2; continue
                    dd = d + 0.5 * acc
                    wc = -aux['Li'] @ (aux['U'].conj().T @ (aux['Jl'] @ dd))
                pn = plow + dd
                if abs(pn[0]) < amin or not np.all(np.isfinite(pn)):
                    mu *= nu; nu *= 2; continue
                try:
                    Fn, Jn, cn, auxn = self.eval(pn, c + wc)
                except Exception:
                    mu *= nu; nu *= 2; continue
                fn = np.linalg.norm(Fn)
                pred = f ** 2 - np.linalg.norm(Fs + Jr @ d) ** 2
                rho = (f ** 2 - fn ** 2) / max(pred, 1e-300)
                if np.isfinite(fn) and fn < f and (rho > 1e-4 or self.geo):
                    ok = True
                    mu = mu * max(1.0 / 3.0, 1 - (2 * min(rho, 1.0) - 1) ** 3); nu = 2.0
                    break
                mu *= nu; nu *= 2
            if not ok:
                status = 'nostep'; break
            plow, c, Fs, Jr, aux, f = pn, cn, Fn, Jn, auxn, fn
            hist.append(f)
            if verbose and it % verbose == 0:
                print('   it %4d f %.3e mu %.1e grel %.1e smin %.1e' % (it, f, mu, grel, aux['smin']))
            if np.abs(plow).max() > pmax or np.abs(c).max() > cmax:
                status = 'blowup'; break
            if len(hist) > stall and hist[-1] > (1 - stall_tol) * hist[-1 - stall]:
                status = 'stall'; break
        if f < ftol:
            status = 'zero'
        return dict(p=np.concatenate([plow, c]), plow=plow, c=c, f=f, it=it, status=status, hist=np.array(hist), mu=mu, grel=grel,
                    rk=aux['rk'], smin=aux['smin'])
