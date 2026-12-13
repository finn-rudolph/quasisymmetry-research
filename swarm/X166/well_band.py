"""Bracket the maximal interval of regular centered simple wells around q0.
See topology.md. Finite Fourier data, floating point without directed rounding.
"""
from __future__ import annotations
import argparse
import itertools
import json
from pathlib import Path
import sys
import traceback

import numpy as np

from metric import validate,integer,from_real,TAU
from well_count import band_data


def constrained_bounds(y,z,eb,es):
    """Range of y at z>=0, using the corner hull enlarged by the remainders.
    z is the wrong-direction slope, y a fractional height.
    """
    p=z+es
    q=p>=0.
    lo=np.min(np.where(q,y,np.inf),axis=1)
    hi=np.max(np.where(q,y,-np.inf),axis=1)
    for i,j in itertools.combinations(range(4),2):
        select=q[:,i]!=q[:,j]
        a,b=p[select,i],p[select,j]
        k=a/(a-b)
        ix=(1.-k)*y[select,i]+k*y[select,j]
        lo[select]=np.minimum(lo[select],ix)
        hi[select]=np.maximum(hi[select],ix)
    return lo-eb,hi+eb


class Spectrum:
    def __init__(self,table,N,P,iota,center,minimum,depth):
        validate(table)
        N,P=map(integer,[N,P])
        w=float(iota)-N
        m,n=np.array(list(table),int).T
        k=m*N-n
        if P<1 or not np.isfinite(w) or w==0. or np.any(k%P) or depth<=0.:
            raise ValueError("Period, depth or transform error")
        j=k//P
        c=np.array(list(table.values()))*np.exp(1j*m*(center-np.pi))/depth
        c[(m==0)&(j==0)]-=minimum/depth
        dc=1j*(m+k/w)*c
        self.m,self.j,self.c,self.dc=m,j,c,dc
        self.f,self.am=np.unique(m,return_inverse=True)
        self.g,self.aj=np.unique(j,return_inverse=True)
        self.data=np.zeros((2,len(self.f),len(self.g)),complex)
        self.data[0,self.am,self.aj]=c
        self.data[1,self.am,self.aj]=dc
        self.curve=np.array([[abs(a)@(m*m),abs(a)@(j*j)] for a in (c,dc)])*(TAU**2/8.)

    def mesh(self,nt,nu):
        if 2*max(abs(self.m))>=nt or 2*max(abs(self.j))>=nu:
            raise ValueError("Increase angular resolutions")
        for v in (self.c,self.dc):
            a=np.zeros((nt,nu),complex)
            a[self.m,self.j]=v
            w=np.fft.ifft2(a,norm="forward")
            if max(abs(w.imag.ravel()))>1.e-9:
                raise ValueError("Imaginary residual")
            yield w.real

    def cuts(self,tol):
        n=max(2048,int(4*max(abs(self.j))+4))
        e=self.curve[0,1]/n**2
        while e>tol/8:
            n*=2
            if n>524288:
                raise ValueError("Seam resolution too high")
            e=self.curve[0,1]/n**2
        def cut(sign):
            arr=np.zeros(n,complex)
            np.add.at(arr,self.j,self.c*(sign**self.m))
            return np.fft.ifft(arr,norm="forward").real
        # FFT origin is t=-pi. Move by +pi for t=0.
        first=cut(-1.)
        last=cut(1.)
        return float(max(first)),float(min(last)),float(e)

    def values(self,u,nt,nu):
        out=np.empty((2,len(u)))
        for i in range(0,len(u),1024):
            x,y=u[i:i+1024].T
            a=np.exp((1j*TAU/nt)*np.outer(x,self.f))
            b=np.exp((1j*TAU/nu)*np.outer(y,self.g))
            for j in [0,1]:
                out[j,i:i+len(x)]=np.sum((a@self.data[j])*b,axis=1).real
        return out


CORNERS=np.array([[0,0],[0,1],[1,0],[1,1]])


def search(table,iota,N,P=1,q0=.5,tol=.0002,nt=512,nu=256,levels=15):
    N,P,nt,nu,levels=map(integer,(N,P,nt,nu,levels))
    validate(table)
    if not 1<=levels<=26:
        raise ValueError("Use between 1 and 26 grid levels")
    if min(nt,nu)<4 or nt%2 or nu%2 or not 0<q0<1 or not 0<tol<.1:
        raise ValueError("Even grids, interior height and positive tolerance required")
    center,_,minimum,peak=band_data(table,N,(.15,.85))
    s=Spectrum(table,N,P,iota,center,minimum,peak-minimum)
    left,right,ecut=s.cuts(tol)
    low=max(0.,left)
    high=min(1.,right)
    path=[]
    stats=dict(center=center,minimum=minimum,maximum=peak,anchor=q0,
               cut=[left,right,ecut],tol=tol,history=path)
    if low>=q0 or high<=q0:
        return dict(**stats,status="blocked at cut")
    cells=np.indices((nt,nu)).reshape(2,-1).T
    def blocks(a):
        x=np.roll(a,-1,axis=0)
        return np.stack([a,np.roll(a,-1,axis=1),x,np.roll(x,-1,axis=1)],axis=2).reshape(-1,4)
    y,z=map(blocks,s.mesh(nt,nu))
    if y.min()-s.curve[0]@np.array([1./nt**2,1./nu**2])<=-minimum/(peak-minimum):
        raise ValueError("Could not establish positive strength on the initial grid")
    for depth in range(levels):
        eb,es=s.curve@np.array([1./nt**2,1./nu**2])
        z*=np.where(cells[:,:1]<nt//2,1.,-1.)
        # Every corner with strict wrong slope excludes this height.
        witnesses=y[z>0.]
        low=max(low,witnesses[witnesses<=q0].max(initial=0.))
        high=min(high,witnesses[witnesses>=q0].min(initial=1.))
        if low>=q0 or high<=q0:
            return dict(**stats,status="blocked at corner")
        blocked=(z.min(axis=1)>es)&(y.min(axis=1)<q0)&(y.max(axis=1)>q0)
        if np.any(blocked):
            j=int(np.flatnonzero(blocked)[0])
            return dict(**stats,status="blocked in cell",mesh=[nt,nu],
                        witness=cells[j].tolist(),heights=y[j].tolist(),
                        wrong_slope_lower=float(z[j].min()-es))
        # A cheap test before computing the intersection with a half-plane.
        keep=(z.max(axis=1)>=-es)&(y.min(axis=1)<high+eb)&(y.max(axis=1)>low-eb)
        cells=cells[keep]
        a,b=constrained_bounds(y[keep],z[keep],eb,es)
        keep=(a<high)&(b>low)
        a,b,cells=a[keep],b[keep],cells[keep]
        inner_lo=max(low,left+ecut,min(q0,b[a<=q0].max(initial=0.)))
        inner_hi=min(high,right-ecut,max(q0,a[b>=q0].min(initial=1.)))
        path.append(dict(nt=nt,nu=nu,cells=len(cells),
                         outside=[low,high],inside=[inner_lo,inner_hi]))
        if (inner_lo<q0<inner_hi and
            max(inner_lo-low,high-inner_hi)<=tol):
            return dict(**stats,status="bracket",outside=[low,high],inside=[inner_lo,inner_hi])
        if not len(cells) or len(cells)>50000 or depth+1==levels:
            break
        nt*=2
        nu*=2
        cells=(2*cells[:,None,:]+CORNERS).reshape(-1,2)
        ids=(cells[:,None,:]+CORNERS).reshape(-1,2)
        u,j=np.unique(ids,axis=0,return_inverse=True)
        points=s.values(u,nt,nu)
        y,z=points[:,np.ravel(j)].reshape(2,len(cells),4)
    return dict(**stats,status="unknown")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path)
    p.add_argument("--q",type=float,default=.5)
    p.add_argument("--tol",type=float,default=.0002)
    a=p.parse_args()
    d=json.loads(a.file.read_text())
    result=search(from_real(d["modes"]),d["iota"],d["N"],d.get("nfp",1),a.q,a.tol)
    print(json.dumps(result,indent=2,allow_nan=False))


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

