"""Count wrong-direction crossings, averaged over line phase and turning height.
NumPy and metric.py. The enclosure formulas do not include rounding error.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
import traceback

import numpy as np
from scipy.optimize import brentq

from metric import integer,validate,from_real,TAU


def band_data(table,N,band):
    """Find the minimum and maximum of the projected well numerically."""
    terms=[(m,v) for (m,n),v in table.items() if m*N==n]
    m=np.array([a for a,b in terms])
    c=np.array([b for a,b in terms])
    if len(m)<3 or not 0.<band[0]<band[1]<1.:
        raise ValueError("Need a projected well and a compact interior band")
    def B(t,r=0):
        return (np.exp(1j*np.asarray(t)[...,None]*m)@(c*(1j*m)**r)).real
    n=max(8192,16*int(max(abs(m))))
    t=TAU*np.arange(n)/n
    b=B(t)
    def root(i):
        return brentq(lambda x:B(x,1),t[i]-TAU/n,t[i]+TAU/n,xtol=1.e-15)
    t0,t1=root(np.argmin(b)),root(np.argmax(b))
    v0,v1=B(t0),B(t1)
    return t0,v0+(v1-v0)*np.asarray(band),v0,v1


def measure(table,iota,N,P,center,heights,nt=512,nu=256):
    """Strength units arbitrary but common to table and the two heights.
    center is theta-N*phi at the cut through the well, angles in radians.
    """
    N,P,nt,nu=map(integer,(N,P,nt,nu))
    validate(table)
    w=float(iota)-N
    lo,hi=map(float,heights)
    if (w==0 or P<1 or not np.all(np.isfinite([center,w,lo,hi]))
        or not 0<lo<hi or nt<4 or nu<4 or nt%2 or nu%2):
        raise ValueError("Check band, field periods, transform and even grids")
    m,n=np.array(list(table),int).T
    k=m*N-n
    if np.any(k%P):
        raise ValueError("Inconsistent field-period factor")
    j=k//P
    if 2*max(abs(m))>=nt or 2*max(abs(j))>=nu:
        raise ValueError("Increase angular resolutions above Nyquist")
    c=np.array(list(table.values()))*np.exp(1j*m*(center-np.pi))
    d=m+k/w
    def evaluate(a):
        data=np.zeros((nt,nu//2+1),complex)
        sel=j>=0
        data[m[sel],j[sel]]=a[sel]
        values=np.fft.irfft2(data,s=(nt,nu),norm="forward")
        remainder=np.sum(abs(a)*((TAU/nt*m)**2+(TAU/nu*j)**2))/8
        return values,remainder
    b,eb=evaluate(c)
    slope,es=evaluate(1j*d*c)
    if np.min(b)<=eb:
        raise ValueError("Could not establish positive strength at this resolution")
    # On [0,pi], the wrong direction is negative. Use the opposite on [-pi,0].
    def extrema(x,fn):
        z=fn(x,np.roll(x,-1,axis=0))
        return fn(z,np.roll(z,-1,axis=1))
    bmin=extrema(b,np.minimum)-eb
    bmax=extrema(b,np.maximum)+eb
    sign=np.where(np.arange(nt)[:,None]<nt//2,1.,-1.)
    low=extrema(slope,np.minimum)-es
    high=extrema(slope,np.maximum)+es
    fmin=np.maximum(0.,np.where(sign>0.,low,-high))
    fmax=np.maximum(0.,np.where(sign>0.,high,-low))
    gates=(bmax>=lo)&(bmin<=hi)
    interior=(bmin>lo)&(bmax<hi)
    scale=TAU/(hi-lo)
    lower=scale*np.mean(fmin*interior)
    upper=scale*np.mean(fmax*gates)
    # Periodic trapezoid, both cut lines are separately checked.
    crossing=scale*np.mean(((b>lo)&(b<hi))*np.maximum(sign*slope,0.))
    def fraction(z):
        return np.clip((z-lo)/(hi-lo),0.,1.)
    # Endpoint brackets from local 1D interpolation before clamping.
    peak=b[0]
    middle=b[nt//2]
    maxerr=np.sum(abs(c)*(TAU/nu*j)**2)/8
    def ends(fn,r):
        top=fn(-peak,-np.roll(peak,1))
        bot=fn(middle,np.roll(middle,1))
        return np.mean(fraction(bot+r)+2*(1-fraction(-top-r)))
    cut=np.mean(fraction(middle)+2*(1-fraction(peak)))
    gap=min(lo-middle.max(),peak.min()-hi)-maxerr
    bad=bool(np.any((b>lo)&(b<hi)&(sign*slope>0.)) or
             middle.max()>lo or peak.min()<hi)
    strict=bool(gap>0. and np.all(np.where(sign>0.,high,-low)[gates]<0.))
    if strict and bad:
        raise ValueError("Incompatible point witness and cell check")
    return dict(nt=nt,nu=nu,err_B=eb,err_slope=es,cut_margin=gap,
                crossing=crossing,end=cut,count=crossing+cut,
                lower=lower+ends(np.minimum,-maxerr),upper=upper+ends(np.maximum,maxerr),
                status="simple" if strict else "failure" if bad else "unknown")


def run(d,nt,nu):
    table=from_real(d["modes"])
    x,h,lo,hi=band_data(table,d["N"],d.get("band",(.15,.85)))
    return dict(minimum=lo,maximum=hi,center=x,heights=h.tolist(),
                **measure(table,d["iota"],d["N"],d.get("nfp",1),x,h,nt,nu))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path)
    p.add_argument("--nt",type=int,default=512)
    p.add_argument("--nu",type=int,default=256)
    a=p.parse_args()
    d=json.loads(a.file.read_text())
    print(json.dumps(run(d,a.nt,a.nu),indent=2,allow_nan=False))


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

