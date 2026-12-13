"""Explicit extra mirror-well witnesses at two HSX surfaces, from M182 spectra."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
import traceback

import numpy as np
from scipy.optimize import brentq
from well_count import run,from_real,band_data,TAU


class Test:
    def __init__(self,s):
        self.P=s["nfp"]
        self.w=s["iota"]-s["N"]
        c=from_real(s["rows"])
        self.N=N=s["N"]
        self.t0,_,lo,hi=band_data(c,N,(.15,.85))
        self.t0=(self.t0+np.pi)%TAU-np.pi
        self.chi=np.pi-np.angle(c[1,N])
        self.chi=(self.chi+np.pi)%TAU-np.pi
        self.t0-=self.chi
        self.t0=(self.t0+np.pi)%TAU-np.pi
        self.mean=c[0,0].real
        self.low=lo/self.mean
        self.depth=(hi-lo)/self.mean
        m,n=np.array(list(c),int).T
        k=m*N-n
        self.c=np.array(list(c.values()))*np.exp(1j*m*self.chi)/self.mean
        self.m=m
        self.k=k
        self.d=m+k/self.w
        print("surface",s["s"],"N",N,"iota",s["iota"],"mean",self.mean,"center",self.chi,
              "t0",self.t0,"depth",self.depth,"low",self.low,"modes",len(c),flush=True)

    def candidate(self):
        nt,nu=1024,512
        def calc(c):
            data=np.zeros((nt,nu),complex)
            data[self.m,self.k//self.P]=c*np.exp(1j*self.m*(self.t0-np.pi))
            return np.fft.ifft2(data,norm="forward").real
        b=calc(self.c)
        slope=calc(1j*self.d*self.c)
        height=(b-self.low)/self.depth
        margin=np.maximum(0.,np.minimum(height-.15,.85-height))
        signed=slope*np.where(np.arange(nt)[:,None]<nt//2,1.,-1.)
        score=np.maximum(signed,0.)*margin
        i,j=np.unravel_index(np.argmax(score),score.shape)
        if score[i,j]<=0.:
            raise ValueError("No interior witness")
        t=self.t0-np.pi+TAU*i/nt
        u=(TAU*j/nu/self.P-t/self.w)%(TAU/self.P)
        return float(u),float(height[i,j])

    def verify(self,u,q):
        z=self.c*np.exp(1j*self.k*u)
        y=self.low+self.depth*q
        def fun(t,order=0):
            return (np.exp(1j*self.d*t)@(z*(1j*self.d)**order)).real-(y if not order else 0.)
        # Odd 8191 panels keep the angular FFT witness off the bracket
        # endpoints. Re-evaluate small residuals with the scalar sum.
        grid=np.linspace(self.t0-np.pi,self.t0+np.pi,8192)
        v=np.concatenate([(np.exp(1j*np.outer(t,self.d))@z).real-y
                          for t in np.array_split(grid,48)])
        for j in np.flatnonzero(abs(v)<1.e-11):
            v[j]=fun(grid[j])
        roots=np.array([brentq(fun,grid[i],grid[i+1],xtol=1.e-14)
                        for i in np.flatnonzero(v[1:]*v[:-1]<=0)])
        center=int(np.searchsorted(roots,self.t0))
        if center==0 or center==len(roots):
            raise ValueError("Need both sides of center")
        tc=.5*(roots[center-1]+roots[center])
        width=np.max(abs(roots-tc))
        tests=[self.t0-np.pi,*list(.5*(roots[:-1]+roots[1:])),self.t0+np.pi]
        gaps=np.array([fun(t) for t in tests])
        slopes=np.array([fun(t,1) for t in roots])
        central=np.abs(grid-self.t0)<=np.pi/2
        near=grid[central][np.argmin(v[central])]
        print("u",u,"q",q,"y/B00",y,"roots",roots.tolist(),flush=True)
        print("slope",slopes.tolist(),"bracket B/B00 minus y/B00",gaps.tolist())
        print("nearest grid minimum",near,"centered cell margin",np.pi-width,
              "max absolute root error",max(abs(fun(t)) for t in roots),flush=True)
        if (len(roots)<4 or len(roots)%2 or width>=np.pi or fun(self.t0)>=0. or
            not roots[center-1]<near<roots[center] or
            np.min(gaps*(-1.)**np.arange(len(gaps)))<=0. or
            np.min(-slopes*(-1.)**np.arange(len(slopes)))<=0.):
            raise ValueError("Check sign and location of additional crossings")


def main():
    sys.dont_write_bytecode=True
    other=Path(__file__).resolve().parents[1]/"M182"
    spec=importlib.util.spec_from_file_location("survey_inputs",other/"data.py")
    data=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(data)
    targets=[.20,.65,.50]
    for j,(m,n) in enumerate([(40,24),(56,32)]):
        print("cutoff",m,n,flush=True)
        fields=data.surfaces("HSX",targets,mboz=m,nboz=n)
        tests=[Test(r) for r in fields]
        if j==0:
            cases=[t.candidate() for t in tests[:2]]
        for t,(u,q) in zip(tests[:2],cases,strict=True):
            t.verify(u,q)
        s=fields[-1]
        d=dict(modes=s["rows"],iota=s["iota"],N=s["N"],nfp=s["nfp"])
        for nt in (2048,4096):
            stats=run(d,nt,nt//2)
            print("half-radius",stats,flush=True)
            if stats["status"]!="unknown":
                break
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

