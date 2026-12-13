"""Evaluate the quadratic response score of response.md on the design paths.

The kernel is computed from the projected strength, transform and pitch band.
It uses no bounce points in the true nonsymmetric field, only those of a
single symmetric well. Kernel arrays are regenerated, never stored on disk.
"""
from __future__ import annotations

import argparse
import functools
import json
import sys
import time
import traceback

import trace as tr
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
from decision import PAIRS,paths,mixture
from bounce import T,RADII,BAND,data


@functools.lru_cache(maxsize=32)
def grids(nq,nb):
    x,qw=roots_legendre(nq)
    tau=np.pi*(np.arange(nb)+.5)/nb
    return .5*(x+1),.5*qw,np.cos(tau),np.sin(tau)*(np.pi/nb)


def kernel(spec,nq,nb,limit=False,band=BAND):
    P,w,m,k,co,_=spec
    pos=k>0
    kp=P*k[pos]
    c=co[:,len(k)//2].copy()
    if limit:
        c[abs(m)!=1]=0.
    profile=lambda t:np.cos(np.outer(t,m))@c
    y0,y1=profile([0.,np.pi])
    if y0>=0 or y1<=0:
        raise ValueError("Check potential well centering")
    v2=1. if limit else np.mean((1+profile(np.linspace(0,T,256,endpoint=False)))**(-2))
    q,qw,ct,sw=grids(nq,nb)
    lo,hi=y0+(y1-y0)*np.array(band)
    y=lo+(hi-lo)*q
    mass=(hi-lo)*qw
    if limit:
        d=np.arccos(y/y0)
    else:
        mass=mass/(1+y)**2
        d=np.array([brentq(lambda t: np.cos(m*t)@c-e,0.,np.pi,xtol=1.e-15,rtol=1.e-15)
                    for e in y])
    W=np.empty((nq,len(m),len(kp)))
    period=np.empty(nq)
    for lo in range(0,nq,12):
        seg=slice(lo,lo+12)
        t=d[seg,None]*ct
        phm=t[:,:,None]*m
        cm=np.cos(phm)
        sm=np.sin(phm)
        target=cm@c
        r2=y[seg,None]-target
        if np.min(r2)<=0:
            raise ValueError("Unresolved symmetric roots")
        dt=d[seg,None]*sw
        if limit:
            time_w=dt/np.sqrt(r2)
            drive_w=.5*time_w
        else:
            r2/=(1+y[seg,None])
            time_w=dt/((1+target)*np.sqrt(r2))
            drive_w=time_w*(.5+.5*r2)/(1+target)
        period[seg]=np.sum(time_w,axis=1)
        phk=t[:,:,None]*(kp/w)
        cm*=drive_w[:,:,None]
        sm*=drive_w[:,:,None]
        W[seg]=cm.transpose(0,2,1)@np.cos(phk) - sm.transpose(0,2,1)@np.sin(phk)
    # Equal positive and negative k energies of the real series.
    W*=kp[None,None,:]*np.sqrt(2*mass/(4*np.pi*w*w*v2*period))[:,None,None]
    return W,float(mass@period/(4*np.pi*v2))


def signal(W,c):
    return np.einsum("jmk,mk->jk",W,c)


def fit(v0,v1):
    # Pick using only the two endpoint signals, and a linear model of how
    # their amplitudes interpolate. Independently solved interiors test it.
    dx=v1-v0
    a=np.sum(dx*dx)
    b=dx.ravel()@v0.ravel()
    if not np.isfinite(a+b) or a<=0:
        raise ValueError("Flat signal")
    t=np.arange(17)/16
    return dict(alpha=float(np.clip(-b/a,0.,1.)),j=int(np.argmin(a*t**2+2*b*t)))


def samples(f,edge,launch):
    start=f.solve(launch=launch)
    ref=f.solve(flux=edge,prev=start)
    out=[]
    for s in RADII:
        ring=f.solve(flux=s*edge,prev=ref)
        q=f.analyze(*ring,strengths=True)
        spec,stats=data(f,q)
        # Check the signed origin before using linear interpolation.
        flip=q["strengths"][tr.POL+1,tr.TOR+f.helicity//f.nfp]>0.
        out.append((spec,bool(flip)))
    return out


def case(field,edge,launch,gridspec,hold,band):
    points=samples(field,edge,launch)
    rows=[]
    begin=hold is None
    if begin:
        hold=[]
    endpoints={k:[] for k in ["response","strength","half","first"]}
    for i,(s,(spec,flip)) in enumerate(zip(RADII,points,strict=True)):
        P,w,m,k,co,levels=spec
        c=co[:,k>0]
        f=P*k[k>0]
        scores=[]
        for nq,nb in gridspec:
            W,prob=kernel(spec,nq,nb,band=band)
            scores.append(np.linalg.norm(signal(W,c)))
        if begin:
            hold.append((W,flip))
        K,flip0=hold[i]
        if flip!=flip0:
            raise ValueError("Phase changed on path")
        frozen=signal(K,c)
        degree,prob0=kernel(spec,*gridspec[-1],limit=True,band=band)
        diag=np.linalg.norm(W*c[None,:,:])
        half=np.sqrt(2*np.sum(c*c*f))
        first=np.sqrt(2*np.sum((c*f)**2))
        rmsB=np.sqrt(2*np.sum(c*c))
        ans=dict(t=s,prob=prob,leading_probability=prob0,lin=scores[-1],
                 trials=scores,frozen=np.linalg.norm(frozen),diag=diag,
                 leading=np.linalg.norm(signal(degree,c)),rmsB=rmsB,first=first,half=half,
                 half_scaled=half*np.sqrt(prob/abs(w)),w=w)
        if not all(v>0 and np.isfinite(v) for v in scores):
            raise ValueError("Invalid response magnitude")
        rows.append(ans)
        for name,z in zip(endpoints,[frozen,c,c*np.sqrt(f),c*f],strict=True):
            endpoints[name].append(z)
    return rows,hold,{k:np.stack(v) for k,v in endpoints.items()}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("pairs",nargs="*",default=list(PAIRS))
    p.add_argument("--grid",nargs=2,type=int,action="append")
    p.add_argument("--out",default="response.json")
    p.add_argument("--band",nargs=2,type=float,default=BAND)
    p.add_argument("--js",nargs="+",type=int,default=list(range(17)))
    args=p.parse_args()
    target=tr.HERE/args.out
    if target.parent!=tr.HERE or target.suffix!=".json":
        raise ValueError("JSON in lane")
    if not (0<args.band[0]<args.band[1]<1):
        raise ValueError("Interior pitch band required")
    grid=args.grid or [(48,512),(96,896),(256,896),(384,1152)]
    run=[]
    kernelc=tr.library()
    print("grids",grid,"band",args.band,flush=True)
    for tag in args.pairs:
        left,right,edge=paths(tag,kernelc,True)
        launch=np.sqrt(left.edge*right.edge) if tag!="D" else .25
        hold=None
        rows=[]
        ends={}
        for j in args.js:
            start=time.perf_counter()
            f=mixture(left,right,j/16.)
            q,hold,sig=case(f,edge,launch,grid,hold,args.band)
            if j in [0,16]:
                ends[j]=sig
            rows.append(dict(j=j,rings=q))
            rms=lambda k:np.sqrt(np.mean([r[k]**2 for r in q]))
            print(tag,j,"lin=%.6g leading=%.6g frozen=%.6g diag=%.6g"%
                  tuple(rms(k) for k in ("lin","leading","frozen","diag")),
                  "%.2fs"%(time.perf_counter()-start),flush=True)
        linear={}
        if len(ends)==2:
            linear={k:fit(ends[0][k],ends[16][k]) for k in ends[0]}
        run.append(dict(pair=tag,psi=edge,grid=grid,anchor=args.js[0],band=args.band,rows=rows,linear=linear))
    target.write_text(json.dumps(run,indent=1,allow_nan=False)+"\n")
    print("DONE",len(run),"paths",len(args.js),"candidates each")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

