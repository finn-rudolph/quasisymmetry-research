"""Local approximation to the finite-horizon vacuum mirror-shift objective.
Use with metric.py. See advance.md for the derivative convention and limits.
The input file is the same as for mirror.py.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
import traceback

import numpy as np
from scipy.special import roots_legendre

from metric import integer,from_real,validate,_basis,_factor


def response_weight(phases,turns):
    """Average squared response to a unit full-bounce kick, including conjugate."""
    z=np.exp(1j*phases)
    phase=np.ones_like(z)
    partial=np.zeros_like(z)
    acc=np.zeros(z.shape)
    for _ in range(turns):
        acc+=abs(partial+.5*phase)**2
        partial+=phase
        acc+=abs(partial)**2
        phase*=z
    return acc/turns


def build(table,iota,N,projected_ds,shear,eta,b_ref,turns=32,band=(.09,.91),
          pitch_nodes=96,bounce_nodes=448):
    """Return (frozen kernel, projected advance at each Gauss pitch).
    projected_ds stores the same complex keys as the symmetric part of
    table, differentiated at fixed angles in the original strength units.
    shear is d iota/ds. eta and b_ref use the conventions of mirror.py.
    """
    N=integer(N)
    w=float(iota)-N
    turns,nq=map(integer,[turns,pitch_nodes])
    b0=validate(table)
    if (not np.all(np.isfinite([eta,b_ref,w,shear])) or w==0. or eta<=0.
        or b_ref<=0. or turns<1 or nq<2):
        raise ValueError("Check width, normalization, shear, transform and mesh")
    required={p for p in table if p[0]*N==p[1]}
    if set(projected_ds)!=required:
        raise ValueError("Give signed derivatives for all and only projected modes")
    for (m,n),v in projected_ds.items():
        if not np.isfinite(v) or abs(np.conj(projected_ds[-m,-n])-v)>1.e-12*abs(v):
            raise ValueError("Need finite derivatives of real strength")
    j=np.array(sorted(m for m,n in projected_ds if m>=0))
    coeff=np.array([projected_ds[m,m*N] for m in j])*(1.+(j>0))/b0
    Z=np.empty(nq)
    def observe(sel,t,time,speed2,target):
        # Strength units are the constant launch B00. The mean derivative
        # is included. Changing B00 with radius here would change Z.
        slope=(np.exp(1j*t[...,None]*j)@coeff).real
        drive=time*.5*(1+speed2)/(1+target)
        Z[sel]=-np.sum(drive*slope+(shear/w)*time*speed2,axis=1)
    op,W,_,_,_=_basis(table,iota,N,band,nq,bounce_nodes,observe)
    width=eta*b_ref/b0
    delta=width*2*Z/(w*abs(w))
    if not np.all(np.isfinite(delta)):
        raise ValueError("Nonfinite local advance")
    # At fixed k the launch-mirror phase is common to all columns.
    # The phase and the common i drop out of the quadratic and gradient.
    freq,col=np.unique(op.frequency,return_inverse=True)
    qweight=roots_legendre(nq)[1]*.5
    H=response_weight(delta[:,None]*freq,turns)
    W*=np.sqrt(qweight[:,None]*H[:,col])*(2*width/(w*abs(w)*b0))*op.frequency[None,:]
    return _factor(op,W),delta


def interpolate(d):
    """Same local polynomial in sqrt(s) as mirror.py, with its derivative."""
    src=d["surfaces"]
    s=np.array([v["s"] for v in src],float)
    iota=np.array([v["iota"] for v in src],float)
    N=integer(d["N"])
    s0=d["s0"]
    nr=len(s)
    if (nr<2 or not np.all(np.isfinite(s+iota)) or s.min()<=0
        or not np.all(np.diff(s)>0) or not s[0]<s0<s[-1]):
        raise ValueError("Use increasing positive fluxes bracketing the launch")
    tables=[from_real(v["modes"]) for v in src]
    for tab in tables:
        validate(tab)
        if tab.keys()!=tables[0].keys():
            raise ValueError("Use identical mode sets at each radius")
    r=np.sqrt(s)
    mid=.5*(r[0]+r[-1])
    h=.5*(r[-1]-r[0])
    V=np.vander((r-mid)/h,nr,increasing=True)
    if np.linalg.cond(V)>1.e7:
        raise ValueError("Ill-conditioned radial interpolation")
    x=(np.sqrt(s0)-mid)/h
    val=x**np.arange(nr)
    der=np.r_[0.,np.arange(1,nr)*val[:-1]]/(2*h*np.sqrt(s0))
    L,dL=np.linalg.solve(V.T,np.array([val,der]).T).T
    columns={k:np.array([t[k] for t in tables]) for k in tables[0]}
    point={k:L@v for k,v in columns.items()}
    slopes={k:dL@v for k,v in columns.items() if k[0]*N==k[1]}
    return (point,L@iota,N,slopes,dL@iota,d["eta"],d["b_ref"],d["turns"],d["band"]),L


def run(d,nq,nb,gradient):
    args,L=interpolate(d)
    op,delta=build(*args,pitch_nodes=nq,bounce_nodes=nb)
    cost,g=op.cost_gradient()
    summary=dict(D_advance=np.sqrt(cost),D_advance_squared=cost,turns=d["turns"],
                 pitch_nodes=nq,bounce_nodes=nb,advance_range=[delta.min(),delta.max()],
                 weights=L.tolist(),checks=op.guards())
    if gradient:
        rows=[]
        for l,src in zip(L,d["surfaces"],strict=True):
            out=[]
            deriv=dict(zip(op.keys,l*g,strict=True))
            for m,n,_,_ in src["modes"]:
                if m*op.N!=n:
                    v=deriv[m,n] if (m,n) in deriv else np.conj(deriv[-m,-n])
                    out.append([m,n,v.real/2.,-v.imag/2.])
            rows.append(out)
        summary["gradients_in_surface_order"]=rows
    return summary,L[:,None]*g


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path)
    p.add_argument("--pitch",type=int,default=96)
    p.add_argument("--bounce",type=int,default=448)
    p.add_argument("--refine",action="store_true")
    p.add_argument("--gradient",action="store_true")
    a=p.parse_args()
    d=json.loads(a.file.read_text())
    out,g=run(d,a.pitch,a.bounce,a.gradient)
    if a.refine:
        high,gn=run(d,2*a.pitch,2*a.bounce,a.gradient)
        high["changes_from_half_resolution"]=dict(
            D_absolute=abs(high["D_advance"]-out["D_advance"]),
            gradient_l2_absolute=np.linalg.norm(gn-g))
        out=high
    print(json.dumps(out,indent=2,allow_nan=False))


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

