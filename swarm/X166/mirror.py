"""A fixed-width, finite-horizon, vacuum mirror-displacement score.
Requires metric.py, NumPy, SciPy. See mirror.md for scope and validation.
"""
from __future__ import annotations
import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import sys
import traceback

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre

from metric import build as launch_kernel,from_real,integer,validate,TAU


@dataclass
class Mirror:
    keys:tuple
    strengths:np.ndarray
    blocks:list
    checks:dict

    def cost_gradient(self,c=None):
        """d cost = Re sum(conj(g)*dc) at fixed projected trajectories."""
        c=self.strengths if c is None else np.asarray(c,dtype=complex)
        if c.shape!=self.strengths.shape or not np.all(np.isfinite(c)):
            raise ValueError("Need one finite complex matrix, by surface and k>0 key")
        g=np.zeros_like(c)
        cost=0.
        for idx,R in self.blocks:
            v=c[:,idx]
            f=R@v.ravel()
            cost+=float(np.vdot(f,f).real)
            g[:,idx]=(2*R.conj().T@f).reshape(v.shape)
        if not np.isfinite(cost) or not np.all(np.isfinite(g)):
            raise ValueError("Nonfinite score")
        return cost,g

    def real_gradient(self,rows):
        tabs=[from_real(r) for r in rows]
        _,g=self.cost_gradient([[t[k] for k in self.keys] for t in tabs])
        grads=[]
        for r,v in zip(rows,g,strict=True):
            d=dict(zip(self.keys,v,strict=True))
            result=[]
            for m,n,_,_ in r:
                if (m,n) in d:
                    z=d[m,n]
                elif (-m,-n) in d:
                    z=d[-m,-n].conjugate()
                else:
                    continue
                result.append([int(m),int(n),float(z.real/2),float(-z.imag/2)])
            grads.append(result)
        return grads


def build(flux,tables,iota,N,s0,eta,b_ref,turns=32,band=(.09,.91),
          pitch_nodes=64,leg_nodes=256,rtol=2.e-10):
    """Construct a frozen operator using coefficients of exp(i(m theta-n phi)).
    Supply both signs of each wave on each surface in a common origin.
    Radial evaluation uses one local polynomial in sqrt(normalized flux).
    """
    N=integer(N)
    turns,nq,nb=map(integer,[turns,pitch_nodes,leg_nodes])
    s=np.asarray(flux,dtype=float)
    wt=np.asarray(iota,dtype=float)-N
    nr=len(s)
    if (s.shape!=(nr,) or wt.shape!=s.shape or len(tables)!=nr or nr<2
        or not np.all(np.isfinite(s+wt)) or s.min()<=0 or not np.all(np.diff(s)>0)
        or not s[0]<s0<s[-1]):
        raise ValueError("Need matching surfaces strictly increasing in positive s around s0")
    if (eta<=0 or b_ref<=0 or not np.isfinite(b_ref+eta) or turns<1 or nq<2 or nb<4
        or not 1.e-13<=rtol<=1.e-5):
        raise ValueError("Check width, normalization, time and resolution")
    for table in tables:
        validate(table)
        if table.keys()!=tables[0].keys():
            raise ValueError("Use the same modes at all radii, including any zeros")
    r=np.sqrt(s)
    mid=.5*(r[0]+r[-1])
    h=.5*(r[-1]-r[0])
    V=np.vander((r-mid)/h,nr,increasing=True)
    cond=np.linalg.cond(V)
    if cond>1.e7:
        raise ValueError("Ill-conditioned radial nodes, reduce the interval or polynomial degree")
    inverse=np.linalg.inv(V)
    powers=np.arange(nr)
    def weights(y):
        return (((np.sqrt(y)-mid)/h)[...,None]**powers)@inverse
    L0=weights(s0)
    w0=L0@wt
    # A low-cost guard on the local projected waveform and full perturbation.
    modes={key:np.array([t[key] for t in tables]) for key in tables[0]}
    cand={key:L0@values for key,values in modes.items()}
    local=launch_kernel(cand,w0+N,N,band,8,32)
    chi=local.center
    keys=local.keys
    freqs=local.frequency
    c=np.array([[table[key] for key in keys] for table in tables],complex)
    # Positive m, including the constant. The projection need not be even.
    j=np.array(sorted(m for m,n in modes if m>=0 and m*N==n))
    symmetric=np.array([modes[int(m),int(m)*N] for m in j]).T
    B0=(inverse@symmetric)*(1+(j>0).astype(float))*np.exp(1j*chi*j)/b_ref
    Bs=B0[1:]*powers[1:,None]
    omega=inverse@wt
    check=np.polynomial.polynomial.polyroots(omega)
    if np.any((abs(check.imag)<1.e-8)&(abs(check.real)<=1.)):
        raise ValueError("Possible transform resonance in the supplied interval")
    def projected(z,t):
        if z<=0:
            raise ValueError("Projected orbit crossed the axis")
        r=np.sqrt(z)
        X=((r-mid)/h)**powers
        wave=np.exp(1j*j*t)
        z0=(X@B0)*wave
        return (z0.real.sum(),((X[:-1]@Bs)@wave).real/(2*r*h),
                -j@z0.imag,X@omega)
    # Turning interval from the extrema of the projected launch surface.
    low=(local.projected_minimum*local.b0)/b_ref
    depth=local.depth*local.b0/b_ref
    period=2*TAU/(abs(w0)*np.sqrt(depth*low))
    # The launch guard ensures the two crossing brackets at +/- pi,0.
    m=np.array([key[0] for key in keys],int)
    poloidal,columns=np.unique(m,return_inverse=True)
    unique=np.unique(freqs)
    slots=[np.flatnonzero(freqs==k) for k in unique]
    cells=2*nq*len(keys)*nr
    if cells>24_000_000:
        raise ValueError("Large kernel, split the spectrum by positive k and sum costs")
    blocks=[np.empty((2*nq,len(idx)*nr),complex) for idx in slots]
    q,weights_q=roots_legendre(nq)
    u,weights_b=roots_legendre(nb)
    qb=band[0]+(band[1]-band[0])*.5*(1+q)
    min_s,max_s=s0,s0
    adv=[]
    times=[]
    max_mirror=max_energy=0.
    for iq,height in enumerate(qb):
        y=low+height*depth
        left=brentq(lambda t:projected(s0,t)[0]-y,-np.pi,0.,xtol=1.e-14)
        def rhs(tau,x):
            psi,t,phi,xi=x
            v,vs,vt,w=projected(psi,t)
            a=eta*(xi*xi/v+.5/y)
            return [-a*vt,w*xi*v+a*vs,xi*v,-.5*v*w*vt/y]
        def tip(tau,x):
            return x[3]
        tip.terminal=3
        sol=solve_ivp(rhs,(0.,4*period),[s0,left,0.,0.],method="DOP853",events=tip,
                      dense_output=True,rtol=rtol,atol=.01*rtol,max_step=period/25)
        if not sol.success or len(sol.t_events[0])!=3:
            raise ValueError("Projected bounce not resolved")
        events=sol.t_events[0]
        at=sol.y_events[0]
        if (at[1,1]<=0 or np.max(abs(at[:,0]-s0))>1.e-6 or abs(at[2,1]-left)>1.e-6
            or np.min(np.diff(events))<1.e-9
            or min(abs(rhs(t,z)[3]) for t,z in zip(events,at,strict=True))<1.e-10):
            raise ValueError("Projected orbit did not make the expected two regular crossings")
        max_mirror=max(max_mirror,float(np.max(abs(at[:,0]-s0))))
        dt=np.diff(events)
        tau=events[:-1,None]+.5*dt[:,None]*(1.+u)
        z,t,phi,xi=sol.sol(tau.ravel())
        min_s=min(min_s,float(z.min()),float(sol.y[0].min()))
        max_s=max(max_s,float(z.max()),float(sol.y[0].max()))
        if min_s<s[0] or max_s>s[-1] or np.max(abs(t))>=np.pi:
            raise ValueError("Projected bounce went outside the fitted cell")
        L=weights(z)
        B=np.sum(((((np.sqrt(z)-mid)/h)[:,None]**powers)@B0)*
                  np.exp(1j*np.outer(t,j)),axis=1).real
        max_energy=max(max_energy,float(np.max(abs(xi*xi+B/y-1.))))
        if B.min()<=0 or max_energy>1.e-6:
            raise ValueError("Check projected-orbit energy or positivity")
        delta=float(at[2,2])
        adv.append(delta)
        times.append(float(events[2]))
        dl=(.5*dt[:,None]*weights_b).ravel()*(xi*xi/B+.5/y)/b_ref
        waves=np.exp(1j*np.outer(t+chi,poloidal))
        for i,idx in enumerate(slots):
            k=unique[i]
            integral=L*(dl*np.exp(1j*k*phi))[:,None]
            basis=waves[:,columns[idx]]
            factor=(1j*k*eta/w0)
            first=(integral[:nb].T@basis[:nb]).ravel()*factor
            both=(integral.T@basis).ravel()*factor
            # Stacking 2*turns equations directly avoids small denominators.
            phase=np.exp((1j*k*delta)*np.arange(turns))
            S=np.r_[0.,np.cumsum(phase)]
            reps=np.empty((2*turns,2),complex)
            reps[::2,0]=phase
            reps[1::2,0]=0.
            reps[::2,1]=S[:-1]
            reps[1::2,1]=S[1:]
            R=np.linalg.qr(reps,mode="r")
            # Uniform pitch average, uniform phase, mean over both tips.
            blocks[i][2*iq:2*iq+2]=np.sqrt(weights_q[iq]/(2*turns))*R@np.stack([first,both])
    checks=dict(condition=float(cond),s_range=[min_s,max_s],energy_error=max_energy,
                mirror_flux_error=max_mirror,period_range=[min(times),max(times)],
                toroidal_advance=[min(adv),max(adv)],launch=local.guards())
    factors=[(ix,np.linalg.qr(mat,mode="r")) for ix,mat in zip(slots,blocks,strict=True)]
    return Mirror(keys,c,factors,checks)


def run(d,nq,nb,gradient):
    rows=[v["modes"] for v in d["surfaces"]]
    q=build([v["s"] for v in d["surfaces"]],[from_real(r) for r in rows],
            [v["iota"] for v in d["surfaces"]],d["N"],d["s0"],d["eta"],d["b_ref"],
            d["turns"],d["band"],nq,nb)
    cost,g=q.cost_gradient()
    summary=dict(D_tip=float(np.sqrt(cost)),D_tip_squared=cost,pitch_nodes=nq,leg_nodes=nb,
                 turns=d["turns"],checks=q.checks)
    if gradient:
        summary["gradients_in_surface_order"]=q.real_gradient(rows)
    return summary,g


def main():
    p=argparse.ArgumentParser()
    p.add_argument("file",type=Path)
    p.add_argument("--pitch",type=int,default=48)
    p.add_argument("--leg",type=int,default=160)
    p.add_argument("--refine",action="store_true")
    p.add_argument("--gradient",action="store_true")
    a=p.parse_args()
    d=json.loads(a.file.read_text())
    val,g=run(d,a.pitch,a.leg,a.gradient)
    if a.refine:
        new,h=run(d,2*a.pitch,2*a.leg,a.gradient)
        new.update(D_absolute_change=abs(new["D_tip"]-val["D_tip"]),
                   gradient_norm_change=np.linalg.norm(g-h))
        val=new
    print(json.dumps(val,indent=2,allow_nan=False))


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

