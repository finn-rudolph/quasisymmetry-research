"""Candidate implementation of the proved local coordinate normalization.

Validate map/constraint covariance before use in a nonlinear search.
"""
import numpy as np
from exact_tower import Series,harms

def normalize_order2(tw,x):
    assert tw.N==5 and tw.planar and not tw.infl
    r=tw.r;B=tw.build(x);g=tw.inputs(x);y=x.copy();sig=g['sig']
    a=r.red(-x[tw.sl['g2'].start]*r.invscalar(x[tw.sl['sig'].start]))
    b=x[tw.sl['lam2'].start];oldlam2=b;oldlam4=x[tw.sl['lam4'].start]
    hc=np.full((1,tw.K+1),r.scalar(0),dtype=x.dtype);hc[0,0]=a;hc[0,1]=b
    h=Series(r,hc)
    g2=g['g2']+h*sig
    correction=h*tw.project(B['Xt'][2][0],[(0,'c')])+h*h*sig.ds()/2
    y[tw.sl['g2']]=g2.c[0]
    # Fill every available map-derived coefficient; only through K-8 is active.
    assert correction.v>=tw.K-8
    active=min(tw.K+1,correction.v+1)
    y[tw.sl['g4'].start:tw.sl['g4'].start+active]=r.red(
        y[tw.sl['g4'].start:tw.sl['g4'].start+active]+correction.c[0,:active])
    for n,lower in ((4,2),(5,3)):
        lookup={harm:j for j,harm in enumerate(harms(n,kmin=1))}
        for j,harm in enumerate(harms(lower,kmin=1)):
            i=tw.sl[f'c{n}'].start+lookup[harm]
            y[i]=r.red(y[i]+b*x[tw.sl[f'c{lower}'].start+j])
    c3s1=tw.sl['c3'].start+harms(3,kmin=1).index((1,'s'))
    y[c3s1]=r.red(y[c3s1]-b)
    j1=x[tw.sl['j1'].start];oldj3=x[tw.sl['j3'].start]
    y[tw.sl['j3'].start]=r.red(oldj3+b*j1)
    y[tw.sl['j5'].start]=r.red(y[tw.sl['j5'].start]+b*oldj3)
    e=r.red(oldlam4-b*oldlam2+b*b)
    d=r.red(-y[tw.sl['g4'].start]*r.invscalar(x[tw.sl['sig'].start]))
    kc=np.full((1,tw.K+1),r.scalar(0),dtype=x.dtype);kc[0,0]=d;kc[0,1]=e
    k=Series(r,kc);delta=k*sig
    y[tw.sl['g4']]=r.red(y[tw.sl['g4']]+delta.c[0])
    c5s1=tw.sl['c5'].start+harms(5,kmin=1).index((1,'s'))
    y[c5s1]=r.red(y[c5s1]-e)
    y[tw.sl['j5'].start]=r.red(y[tw.sl['j5'].start]+e*j1)
    for nm in ('g2','g4','lam2','lam4'):y[tw.sl[nm].start]=r.scalar(0)
    return y,dict(a=a,b=b,d=d,e=e,h=h,k=k,old_build=B)
