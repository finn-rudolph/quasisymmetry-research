"""Resolve nonlinear phase dependence on HSX where the action check was slow."""
from __future__ import annotations
import argparse
import json
import sys
import time
import traceback

import bounce
import numpy as np
from scipy.special import roots_legendre

from band_survey import HERE,read_data
from well_count import band_data,from_real


def evaluate(s,ref,band,fn,labels,nq,nb,ng,shift):
    nt,n0=1024,512
    nblock=labels//n0
    if nblock<1 or labels!=nblock*n0:
        raise ValueError("Need an integral number of phase blocks")
    P,N,w=s["nfp"],s["N"],s["iota"]-s["N"]
    table=from_real(s["rows"])
    b0=table[0,0].real
    center,heights,*_=band_data(table,N,band)
    m,n=np.array(list(table),int).T
    k=(m*N-n)//P
    if (abs(s["s"]-ref["s"])>1.e-10 or
        any(c["status"]!="simple" for c in ref["checks"]) or
        2*max(abs(k))>=n0 or 2*max(abs(m))>=nt):
        raise ValueError("Inconsistent guard or dimensions")
    mat=np.zeros((2*max(abs(m))+1,2*max(abs(k))+1),complex)
    mat[m,k]=np.array(list(table.values()))*np.exp(1j*center*m)/b0
    mat[0,0]=0.
    m,k=[np.arange(-(j//2),j//2+1) for j in mat.shape]
    mat=mat[m[:,None],k]
    levels=heights/b0-1.
    spec=(P,w,m,k,mat,levels)
    grid=(nt,n0,ng,nb,nq)
    v2=np.mean((1.+bounce.angular(mat,m,k,(nt,n0)))**-2)
    z,wq=roots_legendre(nq)
    lo,hi=levels
    y=.5*((hi-lo)*z+hi+lo)
    weights=wq*.5*(hi-lo)/(1.+y)**2
    tau=(np.arange(nb)+.5)*np.pi/nb
    data=np.empty((labels,nq,3))
    for j in range(nblock):
        b,kb=bounce.along_lines(spec,grid,(j+shift)/nblock)
        u=np.empty((n0,nq,5))
        errors=fn(n0,ng,nq,nb,b,kb,y,np.cos(tau),np.sin(tau),u)
        if errors or not np.all(np.isfinite(u)) or u[...,4].min()<=0.:
            raise ValueError(f"Unresolved bounces {errors}")
        data[j::nblock]=u[...,:3]
    out=[]
    for step in [2**j for j in range(int(np.log2(nblock)),-1,-1)]:
        J,T,C=data[::step].transpose(2,0,1)
        f=np.fft.fftfreq(len(J),1./len(J))
        dJ=np.fft.ifft(1j*P*f[:,None]*np.fft.fft(J,axis=0),axis=0).real
        def value(deriv):
            return np.sqrt(np.mean(deriv**2/T,axis=0)@weights/(4*np.pi*v2))/abs(w)
        D=value(C)
        a=dict(phases=len(J),D=D,action=value(dJ),
               error=np.linalg.norm(dJ+C)/np.linalg.norm(C),
               change=D/ref["direct"]["D"]-1.,linear_ratio=ref["linear"]["D"]/D)
        print("labels",len(J),"D",D,"D_action",a["action"],"action error",a["error"],
              "relative change",a["change"],"ratio",a["linear_ratio"],flush=True)
        out.append(a)
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deep",action="store_true")
    deep=parser.parse_args().deep
    fine=json.loads((HERE/"band_drift.json").read_text())[1]
    band=fine["band"]
    if fine["kind"]!="fine" or band!=[.47,.75]:
        raise ValueError("Study definitions")
    selected=[r for r in fine["cases"] if r["direct"]["action_error"]>(.1 if deep else .01)]
    fn=bounce.library()
    d=read_data()
    allcases=[]
    for r in selected:
        print("surface",r["s"],flush=True)
        s=d.surfaces("HSX",[r["s"]],mboz=56,nboz=32)[0]
        n=16384 if r["direct"]["action_error"]>.1 else 4096
        meshes=[(65536,144,480,2048,.27)] if deep else [(n,192,448,2048,.19),(n//2,320,512,3072,.71)]
        for args in meshes:
            start=time.perf_counter()
            print("labels nq nb ng offset",args,flush=True)
            checks=evaluate(s,r,band,fn,*args)
            allcases.append(dict(s=r["s"],params=args,cases=checks))
            print("seconds",time.perf_counter()-start,flush=True)
    name="band_deep.json" if deep else "band_resolve.json"
    (HERE/name).write_text(json.dumps(allcases,indent=1,allow_nan=False)+"\n")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
