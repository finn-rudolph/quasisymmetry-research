"""Standalone pitch-band response for a signed (1,N) Boozer spectrum.

Read use.md for physical scope, examples and validation. NumPy and SciPy
only. Coefficients are complex amplitudes of exp(i(m theta - n phi)).
n counts full toroidal turns. Supply both signs, with Hermitian symmetry.
The small-perturbation result is not a bound or a prediction of losses.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from numbers import Integral
from pathlib import Path
import sys
import traceback

import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre

TAU=2*np.pi


def integer(v):
    if isinstance(v,bool) or not isinstance(v,Integral):
        raise ValueError("Integer harmonic indices and helicity required")
    return int(v)


def from_real(rows):
    """Convert nonredundant (m,n,B_cos,B_sin) rows, including (0,0,B00,0)."""
    table={}
    for m,n,a,b in rows:
        key=(integer(m),integer(n))
        if key in table:
            raise ValueError(f"Repeated wave or its negative {key}")
        if key==(0,0):
            if b!=0:
                raise ValueError("Sine at zero frequency is redundant")
            table[key]=complex(a)
        else:
            table[key]=complex(a,-b)/2
            table[-m,-n]=complex(a,b)/2
    return table


def validate(table):
    b0=complex(table[(0,0)])
    if not (b0.real>0 and b0.imag==0):
        raise ValueError("A positive real mean (0,0) is required")
    for (m,n),z in table.items():
        integer(m)
        integer(n)
        if not np.isfinite(z) or (-m,-n) not in table:
            raise ValueError("Check finite entries and supply both signs of each wave")
        if abs(np.conj(table[-m,-n])-z)>1.e-12*abs(z):
            raise ValueError(f"Non-real strength at {(m,n)}")
    return b0.real


@dataclass
class Kernel:
    """Frozen factorization. Gradients use only the k=mN-n>0 entries."""
    N: int
    w: float
    b0: float
    center: float
    band: tuple
    keys: tuple
    frequency: np.ndarray
    groups: list
    strengths: np.ndarray
    height_guard: np.ndarray
    slope_guard: np.ndarray
    angles: np.ndarray
    projected_minimum: float
    depth: float
    probability: float
    inverse_mean_change: float

    def guards(self,c=None):
        """Sufficient single-well tests for exactly the supplied finite series."""
        c=self.strengths if c is None else np.asarray(c,dtype=complex)
        if c.shape!=self.strengths.shape or not np.all(np.isfinite(c)):
            raise ValueError("A finite complex vector in kernel.keys order is required")
        m=np.array([key[0] for key in self.keys])
        l1=2*abs(c)/self.b0
        amp=l1.sum()
        slope=np.dot(l1,abs(m+self.frequency/self.w))
        g=self.height_guard-amp
        h=self.slope_guard-slope
        j=int(np.argmax(np.minimum(g,h)))
        if min(g[j],h[j],self.projected_minimum-amp)<=0.:
            raise ValueError("Could not verify one simple well over this band. "
                             "Inspect the full field and bounce topology.")
        return dict(gap=float(g[j]/self.depth),slope=float(h[j]/self.depth),
                    angle=float(self.angles[j]),off_l1=float(amp))

    def cost_gradient(self,c=None):
        """Return D_lin squared and g for d(cost)=Re(g^H dc), holding b_s,w fixed."""
        c=self.strengths if c is None else np.asarray(c,dtype=complex)
        self.guards(c)
        cost=0.
        g=np.zeros_like(c,dtype=complex)
        for idx,R in self.groups:
            signal=R@c[idx]
            cost+=float(np.vdot(signal,signal).real)
            g[idx]=2*R.conj().T@signal
        if not np.isfinite(cost) or not np.all(np.isfinite(g)):
            raise ValueError("Nonfinite response")
        return cost,g

    def real_gradient(self,rows):
        """Return only off-line derivatives in the input cosine/sine convention."""
        c=from_real(rows)
        _,g=self.cost_gradient([c[p] for p in self.keys])
        vec=dict(zip(self.keys,g,strict=True))
        result=[]
        for m,n,_,_ in rows:
            k=m*self.N-n
            if k:
                v=vec[m,n] if k>0 else vec[-m,-n].conjugate()
                result.append([m,n,float(v.real/2),float(-v.imag/2)])
        return result


def _basis(table,iota,N,band,pitch_nodes,bounce_nodes,observe=None):
    """Unweighted W, well checks and pitch data shared with advance.py."""
    N=integer(N)
    b0=validate(table)
    w=float(iota)-N
    nq=integer(pitch_nodes)
    nb=integer(bounce_nodes)
    if not np.isfinite(w) or w==0:
        raise ValueError("Requires nonzero finite iota-N")
    if not (len(band)==2 and 0<band[0]<band[1]<1):
        raise ValueError("Interior fractional pitch band required")
    if nq<2 or nb<4:
        raise ValueError("More quadrature nodes required")
    if table.get((1,N),0)==0:
        raise ValueError("Nonzero projected first harmonic required")
    center=np.angle(-np.conj(table[1,N]))
    # The minimum of the first harmonic is now at t=0. The true minimum
    # of the projection need not be there.
    j=np.array(sorted(m for (m,n) in table if m>0 and m*N==n))
    d=2*np.array([table[int(m),int(m)*N] for m in j])*np.exp(1j*center*j)/b0
    H=abs(d[0])
    E1=float(abs(d[1:])@j[1:])
    E2=float(abs(d[1:])@(j[1:].astype(float)**2))
    if not np.hypot(E1,E2)<H:
        raise ValueError("Insufficient first-harmonic dominance for this calculator")

    def delta(t,order=0):
        return (np.exp(1j*np.asarray(t)[...,None]*j)@(d*(1j*j)**order)).real

    opt=dict(xtol=1.e-15,rtol=1.e-15)
    half=.5*(np.arcsin(E1/H)+np.arccos(E2/H))
    t0=brentq(lambda x:delta(x,1),-half,half,**opt)
    t1=brentq(lambda x:delta(x,1),np.pi-half,np.pi+half,**opt)
    base,peak=delta(t0),delta(t1)
    depth=peak-base
    if not (base>-1 and depth>0):
        raise ValueError("Invalid projected well")
    lo,hi=base+depth*np.array(band)
    angles=np.linspace(np.arcsin(E1/H),np.pi/2,257)[1:-1]
    height_guard=np.minimum(lo-np.maximum(delta(angles),delta(-angles)),
                            np.minimum(delta(np.pi-angles),delta(-np.pi+angles))-hi)
    slope_guard=H*np.sin(angles)-E1
    keys=tuple(sorted((p for p in table if p[0]*N>p[1]),key=lambda p:(p[0]*N-p[1],p[0])))
    strength=np.array([table[p] for p in keys],dtype=complex)
    freq=np.array([m*N-n for m,n in keys],dtype=int)
    ntheta=max(128,8*int(j[-1]))
    inv2=lambda n:float(np.mean((1+delta(TAU*np.arange(n)/n))**(-2)))
    v2=inv2(2*ntheta)
    answer=Kernel(N,w,b0,center,tuple(band),keys,freq,[],strength,height_guard,slope_guard,
                  angles,float(1+base),float(depth),0.,abs(inv2(ntheta)/v2-1))
    answer.guards()
    if answer.inverse_mean_change>1.e-9:
        raise ValueError("Unresolved angular mean of inverse-squared projected strength")
    # Normalize strength by B00. Use differences from unity for roots
    # and pitches so cancellation does not destroy the well depth.
    q,weights=roots_legendre(nq)
    levels=.5*((hi-lo)*q+hi+lo)
    weights*=.5*(hi-lo)/(1+levels)**2
    roots=np.array([[brentq(lambda x:delta(x)-y,t1-TAU,t0,**opt),
                     brentq(lambda x:delta(x)-y,t0,t1,**opt)] for y in levels])
    mid=roots.mean(axis=1)
    span=.5*(roots[:,1]-roots[:,0])
    angle=np.pi*(np.arange(nb)+.5)/nb
    T0=np.empty(nq)
    W=np.empty((nq,len(keys)),dtype=complex)
    mm,mi=np.unique(np.array([m for m,_ in keys],dtype=int),return_inverse=True)
    kk,ki=np.unique(freq,return_inverse=True)
    # Separate exp(i m t) and exp(i k t/w) in small chunks.
    chunk=max(1,min(16,1_000_000//(nb*(len(j)+len(mm)+len(kk)))))
    for z in range(0,nq,chunk):
        sel=slice(z,z+chunk)
        t=mid[sel,None]-span[sel,None]*np.cos(angle)
        dt=span[sel,None]*np.sin(angle)*(np.pi/nb)
        target=delta(t)
        speed2=(levels[sel,None]-target)/(1+levels[sel,None])
        if not np.all(speed2>0):
            raise ValueError("Unresolved turning point quadrature")
        time=dt/((1+target)*np.sqrt(speed2))
        T0[sel]=time.sum(axis=1)
        if observe is not None:
            observe(sel,t+center,time,speed2,target)
        if not keys:
            continue
        drive=time*.5*(1+speed2)/(1+target)
        a=np.exp(1j*(t[:,:,None]+center)*mm)*drive[:,:,None]
        c=np.exp(1j*t[:,:,None]*(kk/w))
        W[sel]=(a.transpose(0,2,1)@c)[:,mi,ki]
    answer.probability=float(weights@T0/(4*np.pi*v2))
    if not 0<answer.probability<1:
        raise ValueError("Invalid projected band probability")
    return answer,W,weights,T0,v2


def _factor(answer,W):
    freq=answer.frequency
    for k in np.unique(freq):
        ids=np.flatnonzero(freq==k)
        answer.groups.append((ids,np.linalg.qr(W[:,ids],mode="r")))
    return answer


def build(table,iota,N,band=(.15,.85),pitch_nodes=128,bounce_nodes=512):
    """Build response (7) of response.md, for a dominant first harmonic.

    The well guard is intentionally sufficient rather than necessary.
    Constructs only the off-target blocks present in the table. Include
    zero-valued pairs explicitly if those directions may be varied later.
    """
    answer,W,weights,T0,v2=_basis(table,iota,N,band,pitch_nodes,bounce_nodes)
    w,b0,freq=answer.w,answer.b0,answer.frequency
    # Include the conjugate (k<0) energy and convert back to raw coefficients.
    W*=np.sqrt(2*weights/(4*np.pi*w*w*v2*T0))[:,None]*(freq/b0)[None,:]
    return _factor(answer,W)


def summarize(data,nq,nb,gradient=False):
    rows=data["modes"]
    spec=from_real(rows)
    r=build(spec,data["iota"],data["N"],data.get("band",(.15,.85)),nq,nb)
    val,g=r.cost_gradient()
    f=r.frequency
    c=r.strengths/r.b0
    output=dict(N=r.N,w=r.w,B00=r.b0,band=r.band,pitch_nodes=nq,bounce_nodes=nb,
                projected_probability=r.probability,projected_depth_over_B00=r.depth,
                D_lin_squared=val,D_lin=np.sqrt(val),D_cond_lin=np.sqrt(val/r.probability),
                off_strength_rms=np.sqrt(2*np.vdot(c,c).real),
                S_half=np.sqrt(2*np.vdot(c,f*c).real),
                checks=dict(**r.guards(),inverse_mean_change=r.inverse_mean_change))
    if gradient:
        output["off_line_gradient_m_n_cos_sin"]=r.real_gradient(rows)
    return output,g


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path)
    p.add_argument("--pitch",type=int,default=128)
    p.add_argument("--bounce",type=int,default=512)
    p.add_argument("--refine",action="store_true",help="double both quadrature counts")
    p.add_argument("--gradient",action="store_true",help="gradient of squared unconditioned response")
    args=p.parse_args()
    data=json.loads(args.file.read_text())
    out,g=summarize(data,args.pitch,args.bounce,args.gradient)
    if args.refine:
        new,gn=summarize(data,2*args.pitch,2*args.bounce,args.gradient)
        new["changes_from_half_resolution"]=dict(
            D_lin_absolute=abs(new["D_lin"]-out["D_lin"]),
            P_absolute=abs(new["projected_probability"]-out["projected_probability"]),
            gradient_l2_absolute=np.linalg.norm(gn-g)/2)
        out=new
    print(json.dumps(out,indent=2,allow_nan=False))


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
