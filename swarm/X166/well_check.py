"""Synthetic checks for the crossing count, including a line-by-line comparison."""
from __future__ import annotations
import sys
import traceback

import numpy as np

from well_count import measure,band_data,from_real,TAU


def numerical(m,h,eps,w,k,band,n,nu):
    # Polyline field in t along each fixed line. The clipped height
    # differences count all wrong-way crossings of that polyline.
    y0,y1=band
    t=np.linspace(-np.pi,np.pi,n+1)
    out=[]
    for u in TAU*(np.arange(nu)+.387)/nu:
        b=1-h*np.cos(t)+eps*np.cos((m+k/w)*t+k*u)
        a=np.clip((b-y0)/(y1-y0),0.,1.)
        cost=a[n//2]+2-a[0]-a[-1]
        v=np.diff(a)
        cost+=np.maximum(v[:n//2],0.).sum()+np.maximum(-v[n//2:],0.).sum()
        out.append(cost)
    return np.mean(out)


def test(m,k,h,eps,w):
    table=from_real([[0,0,1.,0.],[1,0,-h,0.],[m,-k,eps,0.]])
    center,band,*_=band_data(table,0,(.15,.85))
    if abs(np.sin(.5*center))>1.e-12:
        raise ValueError("Projected center")
    print("m,k,h,eps,w",m,k,h,eps,w,"frequency along line",m+k/w,flush=True)
    for n,nu in [(512,128),(2048,256)]:
        x=measure(table,w,0,1,center,band,n,nu)
        direct=numerical(m,h,eps,w,k,band,8*n,2*nu)
        print(n,nu,"status",x["status"],"lower",x["lower"],"count",x["count"],
              "upper",x["upper"],"cut",x["end"],"direct",direct,flush=True)
        if not x["lower"]-1.e-9<=direct<=x["upper"]+1.e-9:
            raise ValueError("Inconsistent direct line estimate")
    return x


def main():
    w=1/np.sqrt(5.)
    k,h=1,.1
    m=128
    eps=6*np.pi*h/(m+k/w)
    a=test(round(-k/w),k,h,eps,w)
    b=test(m,k,h,eps,w)
    if a["status"]!="simple" or b["status"]!="failure" or b["lower"]<=0.:
        raise ValueError("Synthetic topology test")
    large=test(7,3,h,.05,w)
    if large["end"]<=0 or large["status"]!="failure":
        raise ValueError("Cut penalty test")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

