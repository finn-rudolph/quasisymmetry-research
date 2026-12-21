"""qslib tests directly on finite Taylor sums of quartic.md.

No equilibrium ODE solve or nonlinear equilibrium iteration enters these
tests. See coefficients.md for the precise truncations and expected errors.
"""
import argparse
from types import SimpleNamespace
import sys
import time

import numpy as np
from numpy.polynomial import chebyshev as cheb
from scipy import fft
from coefficients import Expansion
from leaves import da, residuals
from meridian import diff, dot, kepler, maxabs, rot, step
from power import Series


def cheb_values(a, v, lo, hi):
    """Values and first normalized radial derivatives on an increasing Lobatto grid."""
    co = fft.dct(a[::-1], type=1,axis=0)/(len(a)-1)
    co[0] /= 2
    co[-1] /= 2
    dc = cheb.chebder(co,axis=0)*(2/(hi-lo))
    y = (v-lo)*(2/(hi-lo))-1
    def eval_poly(p):
        return np.moveaxis(cheb.chebval(y,p),-1,0) if np.ndim(y) else cheb.chebval(y,p)
    return eval_poly(co),eval_poly(dc)


class TaylorSamples:
    def __init__(self, exp, eps):
        self.x, self.e, self.r = exp,eps,exp.ref
        self.delta = exp.d*eps
        self.t = self.r.t.ravel()
        self.na,self.periods = exp.na,exp.P
        self.alpha = exp.alpha.ravel()/self.periods
        # The elementary leading solution is treated separately. U and Z
        # at higher orders are the actual integrals in the coefficient step.
        self.H = eps*Series(exp.H[1:]).value(eps)[:,:,0,0]
        self.Ha = da(self.H.T, self.periods).T
        self.Zv = eps*Series(exp.Zv[1:]).value(eps)
        self.Zva = da(self.Zv.swapaxes(0,1),self.periods).swapaxes(0,1)
        self.Xdiff = eps*Series(self.r.X[1:]).value(eps)[:,0]
        self.Xbase = self.r.X[0,0,0]
        self.P = Series(exp.Pvalues).value(eps)[:,0]
        self.profiles = np.stack([eps*Series(a[1:]).value(eps).ravel()
                                  for a in (self.r.b,self.r.p)],axis=1)
        self.samples = 0

    def panel(self,v):
        j = np.clip(np.searchsorted(self.r.edges,v,side='right')-1,0,len(self.r.orders)-1)
        i = sum(self.r.orders[:j])
        return slice(i,i+self.r.orders[j]+1), self.r.edges[j], self.r.edges[j+1]

    def phase_shift(self,v):
        R,E,L = self.x.r,self.e,self.x.rate
        A = self.x.A*self.x.d**2
        q = A*np.exp(L*(1-1/v))
        W = q/v**3
        c,s = np.cos(self.periods*self.alpha),np.sin(self.periods*self.alpha)
        K0,K1 = R.matrix(v,True),R.matrix(v)
        U = W*c+np.einsum('an,na->a',K0,self.H)
        H = W*c*(L-3*v)/v**2+np.einsum('an,na->a',K1,self.H)
        Ua = -self.periods*W*s+np.einsum('an,na->a',K0,self.Ha)
        return U,H,Ua,K0,K1,q,c,s,W

    def exterior(self,s):
        x,E,L = self.x,self.e,self.x.rate
        target = s/self.delta
        v = np.full(self.na,target)
        for _ in range(6):
            U,H,*_ = self.phase_shift(v)
            v -= (v+E**2*U-target)/(1+E**2*H)
        U,H,Ua,K0,K1,q,c,sine,W = self.phase_shift(v)
        if (v.min()<x.r.bounds[0] or v.max()>1. or
                maxabs(v+E**2*U-target)>1.e-12 or min(1+E**2*H)<.5):
            print("Series did not give a regular radial inverse")
            sys.exit(3)
        I = q*(1/(L*v)+1/L**2)
        def col(a,b):
            return a[:,None,None]*x.C0[0]+b[:,None,None]*x.C1[0]
        m = self.periods
        Z = col(I*c,-m*I*sine)+np.einsum('an,natl->atl',K0,self.Zv)
        Zv = col(W*c,-m*W*sine)+np.einsum('an,natl->atl',K1,self.Zv)
        Za = col(-m*I*sine,-m*m*I*c)+np.einsum('an,natl->atl',K0,self.Zva)
        U,H,Ua = U[:,None,None],H[:,None,None],Ua[:,None,None]
        X0,Xv = cheb_values(self.Xdiff[self.r.i0:],v,0.,1.)
        P,Pv = cheb_values(self.P,v,0.,1.)
        X = self.Xbase+X0+E**6*P*U+E**7*Z
        Xs = (Xv+E**6*(Pv*U+P*H)+E**7*Zv)/(self.delta*(1+E**2*H))
        Xa = rot(X)+E**6*P*Ua+E**7*Za-Xs*(self.delta*E**2)*Ua
        return X,Xs,Xa,v*self.delta,E**2*H.ravel()

    def leaf(self,s):
        v = s/self.delta
        cp,cps = 0.,0.
        widths = self.na
        def extend(x):
            return np.broadcast_to(x,(widths,)+x.shape)
        if v < -1:
            b,p,beta,zeta = 1.,1.,0.,0.
            X,T,Tt,Xs,Ts,_ = kepler(s,self.t,self.r.K)
            X,Xs = extend(X),extend(Xs)
            Xa = rot(X)
            h,V = np.zeros(widths),np.full(widths,s)
        else:
            sl,lo,hi = self.panel(v)
            pp,dpp = cheb_values(self.profiles[sl],v,lo,hi)
            b,p = 1+pp
            beta,zeta = dpp[0]/(self.delta*b),dpp[1]/(self.delta*b*b)
            if s<=0:
                x,xv = cheb_values(self.Xdiff[sl],v,lo,hi)
                X,Xs = extend(self.Xbase+x),extend(xv/self.delta)
                Xa = rot(X)
                h,V = np.zeros(widths),np.full(widths,s)
                _,g,k = step(v)
                Y,Yp = -self.r.a*self.delta**2*g,-self.r.a*self.delta*k
                if Y or Yp:
                    R = dot(Xa,Xa)
                    M = np.mean(1/R)
                    Ms = np.mean(-2*dot(Xa,rot(Xs))/R**2)
                    I = np.sqrt(M**-2+Y)
                    cp = Y/(I+1/M)
                    cps = (Yp+2*cp*Ms/M**2)/(2*I)
            else:
                X,Xs,Xa,V,h = self.exterior(s)
        T,Ts,Ta = diff(X),diff(Xs),diff(Xa)
        self.samples += 1
        return SimpleNamespace(s=s,alpha=self.alpha,v=V,h=h,t=self.t,b=b,p=p,
                beta=beta,zeta=zeta,cp=cp,cps=cps,X=X,T=T,Tt=diff(T),Xs=Xs,
                Ts=Ts,Xa=Xa,Ta=Ta)


def check(src):
    from check_volume import prepare,make_local_diag
    from qslib.acceptance import force_residual, killing_defect, qs_surface_metrics
    labels = [-.07,-.025]+list(src.delta*np.array(
        [-.86,-.72,-.63,-.50,-.37,-.20,0.,.20,.40,.65,.8,.90]))
    n,m = src.na,src.periods
    C,P,checks = prepare(src,labels)
    diag = make_local_diag(C,P,m,1/12)
    alpha = 2*np.pi*np.arange(n*m)/(n*m)
    times = (2*np.pi/20)*(np.arange(20)+.374)
    a,t = np.meshgrid(alpha,times,indexing='ij')
    print(f"qslib test of Taylor polynomials at epsilon={src.e}, delta={src.delta}")
    print(f"float64 AD, {a.size} samples per leaf")
    print("s    min_det   min_B    max_div   max_force  rel_force  two_term   triple    tangency")
    rows,results = [],[]
    for s,b,beta,zeta,cp,cps in P:
        pprime = zeta*b*b
        q = np.stack((s+0*t,t,a),axis=-1).reshape(-1,3)
        samples = [diag(batch) for batch in np.split(q,len(times))]
        d = {k:np.concatenate([z[k] for z in samples]) for k in samples[0]}
        metrics = qs_surface_metrics(d)
        record = [np.min(d['detJ']),np.min(d['modB']),maxabs(d['div']),
                  maxabs(d['JxB']-pprime*d['gpsi']),force_residual(d,pprime),
                  metrics['two_term'],metrics['triple'],maxabs(np.sum(d['B']*d['gpsi'],axis=1))]
        print(f"{s: .7f} "+" ".join(f"{r:.3e}" for r in record),flush=True)
        results.append(record)
        rows.append({k:d[k] for k in ('x','B','dB','gpsi')})
    allrows = {k:np.concatenate([r[k] for r in rows]) for k in rows[0]}
    both = killing_defect(allrows)['defect']
    field = killing_defect({**allrows,'gpsi':np.zeros_like(allrows['gpsi'])})['defect']
    print("Killing defect, pair",both,"field",field)
    m = np.stack(results)
    print("Maximum divergence, force (abs/relative), tangency",
          m[:,2].max(),m[:,3].max(),m[:,4].max(),m[:,-1].max())
    if not np.all(np.isfinite(m)) or np.min(m[:,:2])<=0 or maxabs(m[:,2:4])>1.e-7:
        print("Finite sum failed geometry or force check")
        sys.exit(3)
    print("Direct Taylor check complete. Sampling does not prove a nonzero signal.")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--degree",type=int,default=8)
    p.add_argument("--nt",type=int,default=160)
    p.add_argument("--kt",type=int,default=62)
    p.add_argument("--panels",type=int,default=7)
    p.add_argument("--order",type=int,default=12)
    p.add_argument("--ratio",type=float,default=1.69)
    p.add_argument("--na",type=int,default=24)
    p.add_argument("--batch",type=int,default=3)
    p.add_argument("--inner-order",type=int,default=34)
    p.add_argument("--eps",type=float,default=.125)
    p.add_argument("--precision",action="store_true")
    args = vars(p.parse_args())
    eps = args.pop('eps')
    start = time.monotonic()
    t = Expansion(**args).match()
    check(TaylorSamples(t,eps))
    print(f"Completed in {time.monotonic()-start:.1f} s")

