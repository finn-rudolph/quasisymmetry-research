"""Kinematic tests of the well integrals, phases, scaling and frozen gradient.
These are synthetic angular data, not constructed MHD equilibria.
"""
from __future__ import annotations

import argparse
import sys
import traceback

import trace as tr
import numpy as np
from scipy.special import jv

from bounce import BAND,H,angular,direct,library
from response import kernel,signal


def series(r,w,flip,cutoff=12):
    # b = 1 - .2 r cos(t + r/2 sin(phi-t)), optional reversal of
    # the real (0,1) cosine coefficient and its conjugate, N=0 P=1.
    m=np.arange(-cutoff-1,cutoff+2)
    k=np.arange(-cutoff,cutoff+1)
    c=np.zeros((len(m),len(k)))
    c[1-k+cutoff+1,k+cutoff]=-.1*r*jv(k,r/2.)
    c=c+c[::-1,::-1]
    if flip:
        c[m==0]*=-1.
    amp=.2*r*jv(0,r/2.)
    levels=amp*(2*np.array(BAND)-1)
    rem=c[:,k!=0]
    slope=np.abs(rem*(m[:,None]+k[k!=0]/w)).sum()
    assert abs(rem).sum()<amp*(np.cos(np.pi/8)-.7) and slope<amp*np.sin(np.pi/8)
    return 1,w,m,k,c,levels


def test(r,w,flip,grid,fn):
    spec=series(r,w,flip)
    P,w,m,k,c,(lo,hi)=spec
    base=angular(c,m,k,grid[:2])
    t=(2*np.pi/grid[0])*np.arange(grid[0])[:,None]
    phi=(2*np.pi/grid[1])*np.arange(grid[1])
    exact=-.2*r*np.cos(t+r/2*np.sin(phi-t))
    if flip:
        exact+=.4*r*jv(1,r/2)*np.cos(phi)
    specerr=np.max(abs(base-exact))
    assert specerr<1.e-14
    B=1+base
    KL=angular(1j*k*c,m,k,grid[:2])/B
    wt=B**(-2)
    v2=np.mean(wt)
    x=lambda level:np.sqrt(np.maximum(1-B/(1+level),0.))
    prob=np.mean(wt*(x(hi)-x(lo)))/v2
    band=np.sqrt(np.mean(wt*(H(x(hi))[0]-H(x(lo))[0])*KL**2)/v2)/abs(w)
    E=np.sqrt(np.mean(wt*KL**2)/v2)
    a=direct(spec,grid,fn,dict(v2=v2,prob=prob,band=band),.37)
    W,p0=kernel(spec,grid[-1],grid[-2])
    lead,_=kernel(spec,grid[-1],grid[-2],True)
    off=c[:,k>0]
    norm=lambda W: np.linalg.norm(signal(W,off))
    D=a["D"]
    p=a["prob_direct"]
    d=D/p**.5
    lin=norm(W)
    # Check the frozen quadratic gradient in the real symmetric convention.
    # 2 W^T W c against a deterministic perturbation of signed coefficients.
    y=signal(W,off)
    rng=np.random.default_rng(166)
    v=rng.normal(size=off.shape)*np.linalg.norm(off)
    v*=abs(off)>1.e-16
    grad=2*np.einsum("jmk,jk->mk",W,y)
    step=1.e-4
    delta=(np.linalg.norm(signal(W,off+step*v))**2-
           np.linalg.norm(signal(W,off-step*v))**2)/(2*step)
    err=abs(delta-np.sum(grad*v))/(np.linalg.norm(v)*np.linalg.norm(W)**2*np.linalg.norm(off))
    assert err<1.e-12
    vals=[r,w,int(flip),np.linalg.norm(off)*np.sqrt(2),E,d,D,lin,norm(lead),
          p/r**.5,d/r**2,D/r**2.25,abs(a["D_action"]-D),specerr,err,abs(lin-D)/E]
    assert np.all(np.isfinite(vals))
    print(" ".join("%.10g"%v for v in vals))
    return np.array(vals)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--fine",action="store_true")
    args=p.parse_args()
    grid=(512,96,2048,400,80) if args.fine else (256,64,1024,224,40)
    fn=library()
    print("synthetic cosine shift and sign flip, grid",grid)
    print("r w flip rmsB E Dcond D Dlin cosine P/r^.5 Dcond/r^2 D/r^2.25 |Dj-D| "
          "B_err grad_err |Dlin-D|/E")
    a=[]
    for w in [1.,.82]:
        for flip in [False,True]:
            vals=np.array([test(.08/2**j,w,flip,grid,fn) for j in range(5)])
            if not (w==1. and not flip):
                orders=np.log2(vals[:-1,5:7]/vals[1:,5:7])
                print("orders Dcond and D",orders)
                assert np.max(abs(orders[-1]-[2.,2.25]))<.02
            else:
                print("cancellation absolute maximum",max(vals[:,6]))
                assert max(vals[:,6])<1.e-13
            a.append(vals)
    print("opposite flip max B/E relative change",
          np.max(abs(a[0][:,3:5]/a[1][:,3:5]-1),axis=0))
    print("detuning check at fixed r")
    x=np.array([test(.01,1+10.**(-j),False,grid,fn) for j in range(1,6)])
    print("D divided by detuning",x[:,6]/(x[:,1]-1))
    assert abs((x[-2,6]/x[-1,6])/10-1)<.001
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
