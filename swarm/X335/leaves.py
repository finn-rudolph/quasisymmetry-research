"""Sample the numerical branch on true constant-label surfaces.

The representation used here for X_s at fixed alpha is the derivative of
the radial interpolation. No pressure or force equation is used to set it.
"""
import argparse
from types import SimpleNamespace
import sys
import time

import numpy as np
from numpy.polynomial import chebyshev as cheb
from scipy import fft
from scipy.signal import resample

from diagnose import cartesian
from example import LAST, LEVELS, Example
from meridian import av, diff, dot, kepler, maxabs, rot
from volume import Variation

SAMPLES = (-.045, -.025, -.011, -.008, -.005, 0., .003, .006, .01, .014, .018, LAST)


def label_profile(ref, s):
    if s <= ref.start:
        return 1., 1., 0., 0.
    y = ref.sol.sol(s)
    _, beta, zeta = ref.velocities(s, ref.raw(s, y))
    return np.exp(y[-2]), 1+y[-1], beta, zeta


def zeta_cheb(ref):
    x = (1+np.cos(np.arange(33)*np.arccos(np.longdouble(-1))/32))*ref.end/2
    zeta = np.array([label_profile(ref, v)[3] for v in x])
    c = fft.dct(zeta, type=1)[:23]/32
    c[0] /= 2
    return cheb.Chebyshev(c, domain=(0.,ref.end))


def da(x, periods):
    n = len(x)
    w = 1j*periods*np.arange(n//2+1)
    if n%2 == 0:
        w[-1] = 0
    return fft.irfft(w.reshape((-1,)+(1,)*(x.ndim-1))*fft.rfft(x, axis=0), n, axis=0)


class SurfaceSamples:
    def __init__(self, src, na=48):
        """na is samples per field period, not the full azimuth."""
        self.src, self.na = src, na
        self.periods = src.periods
        self.alpha = (src.a_range/na)*np.arange(na)
        self.h = resample(src.h, na, axis=1)
        self.rhs = resample(src.rhs, na, axis=1)
        self.dh = da(self.h.T, self.periods).T
        self.drhs = np.swapaxes(da(np.swapaxes(self.rhs, 0, 1), self.periods), 0, 1)
        self.dzeta = zeta_cheb(src.ref).deriv()

    def leaf(self, s):
        ref = self.src.ref
        alpha = self.alpha
        b, p, beta, zeta = label_profile(ref, s)
        if s <= self.src.rad.bounds[0]:
            def expand(x):
                return np.broadcast_to(x, (len(alpha),)+x.shape)
            if s <= ref.start:
                X, T, Tt, Xs, Ts, _ = kepler(s, ref.t, ref.elongation, getattr(ref,'e02',1/9))
            else:
                S = ref.get(s)
                X, T, Tt, Xs, Ts = S.X, S.T, S.Tt, S.Xs, S.Ts
            X, T, Tt, Xs, Ts = map(expand, (X, T, Tt, Xs, Ts))
            Xa, Ta = rot(X), rot(T)
            v = np.full(self.na, s)
            h = np.zeros(self.na)
        else:
            _, v, u, h = self.src.coordinates(s, self.na)
            Ri = self.src.rad.matrix(v, True)
            Rv = self.src.rad.matrix(v)
            z = np.einsum('an,natl->atl', Ri, self.rhs)
            zv = np.einsum('an,natl->atl', Rv, self.rhs)
            za = np.einsum('an,natl->atl', Ri, self.drhs)
            ua = np.einsum('an,na->a', Ri, self.dh)[:,None,None]
            states = [ref.get(vi) for vi in v]
            def collect(key):
                return np.stack([getattr(S,key) for S in states])
            T0, X0 = collect('T'), collect('X')
            P = collect('zeta')*collect('A')
            A1 = np.stack([Variation(S, S.Ts, rot(S.Xs), S.Tts,
                                      rot(S.Ts), linear=True).A for S in states])
            P1 = collect('zeta')*A1+self.dzeta(v)[:,None,None]*collect('A')
            U, H = u[:,None,None], h[:,None,None]
            y = P*U+z
            yv = P1*U+P*H+zv
            ya = P*ua+za
            X, T, Tt = X0+y, T0+diff(y), collect('Tt')+diff(y,2)
            Xs, Ts = (collect('Xs')+yv)/(1+H), (collect('Ts')+diff(yv))/(1+H)
            Xa, Ta = rot(X)+ya-Xs*ua, rot(T)+diff(ya)-Ts*ua
        cp, cps = ref.extra_momentum(s) if hasattr(ref, 'extra_momentum') else (0.,0.)
        return SimpleNamespace(s=s, alpha=alpha, v=v, h=h, t=ref.t, b=b, p=p, beta=beta,
                               cp=cp, cps=cps,
                               zeta=zeta, X=X, T=T, Tt=Tt, Xs=Xs, Ts=Ts, Xa=Xa, Ta=Ta)


def residuals(L):
    X, T, Tt, Xs, Ts, Xa, Ta = L.X, L.T, L.Tt, L.Xs, L.Ts, L.Xa, L.Ta
    # The common factors b and b^2 cancel. Work in the orthonormal rotating frame.
    B, Bs, Bt, Ba = T, Ts, Tt, Ta
    if L.cp or L.cps:
        U = rot(X)
        R = dot(U, U)
        c = L.cp/R
        B = T+c*U
        def extra(V, p=0.):
            return c*rot(V)+(p-c*2*dot(U, rot(V)))*U/R
        Bs, Bt, Ba = Ts+extra(Xs,L.cps), Tt+extra(T), Ta+extra(Xa)
    det, div, F, grad, J = cartesian(X, Xs, T, Xa, B, Bs+L.beta*B, Bt, Ba, 1., 0., L.zeta)
    pol = np.sqrt((B[...,0]*X[...,0]+B[...,1]*X[...,1])**2/
                  (X[...,0]**2+X[...,1]**2)+B[...,2]**2)
    tor = (B[...,1]*X[...,0]-B[...,0]*X[...,1])/(X[...,0]**2+X[...,1]**2)
    w = L.b**4*av(dot(B,B)**2).ravel()
    wn = np.abs(fft.rfft(w)/len(w))
    term = maxabs(grad) if L.zeta != 0 else maxabs(T)**2
    return dict(det=min(det.ravel()), det_err=maxabs(det*(1+L.h[:,None,None])-1),
                div=maxabs(div)*L.b, force=maxabs(F)*L.b**2, rel=maxabs(F)/term,
                min_pol=np.min(pol)*L.b, min_tor=np.min(tor)*L.b,
                bmin=L.b*np.sqrt(np.min(dot(B,B))), bmax=L.b*np.sqrt(np.max(dot(B,B))),
                W1=wn[1], Wmax=np.max(w), Wmin=np.min(w))


def report(src, na, samples=SAMPLES):
    data = SurfaceSamples(src, na)
    print(f"Constant-label surfaces, {na} line labels per period, {src.nt} times")
    print("s       min_det    det_err  max_div   max_force  rel_force   |W_1|      "
          "min_B   max_B   min_Bpol  min_phi'   p_s")
    for s in samples:
        L = data.leaf(s)
        d = residuals(L)
        print(f"{s: .4f}  {d['det']:.7f} {d['det_err']:.2e} {d['div']:.2e} "
              f"{d['force']:.3e}  {d['rel']:.3e}   {d['W1']:.3e}  "
              f"{d['bmin']:.4f}  {d['bmax']:.4f}  {d['min_pol']:.4f}    "
              f"{d['min_tor']:.4f}   {L.b**2*L.zeta:+.5e}", flush=True)
        if d['det'] <= 0 or d['bmin'] <= 0 or not np.isfinite(d['force']):
            print("Irregular or nonfinite sample")
            sys.exit(3)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--level', default='fine', choices=LEVELS)
    parser.add_argument('--na', type=int, default=48)
    args = parser.parse_args()
    start = time.monotonic()
    report(Example(args.level), args.na)
    print(f"Completed in {time.monotonic()-start:.1f} s")
