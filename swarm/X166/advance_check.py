"""Check the local advance calculator against trajectories and design kernels."""
from __future__ import annotations
import argparse
import copy
import json
import sys
import time
import traceback

import numpy as np
import trace as tr
import advance
import mirror

from design_input import initial,WIDER
from orbit import sample
from phase import predict


def synthetic(fine):
    d=json.loads((tr.HERE/"annulus.json").read_text())
    nq,nb=(64,320) if fine else (32,160)
    def calc(src):
        return advance.run(src,nq,nb,True)[0]
    ans=calc(d)
    cost=ans["D_advance_squared"]
    fd=[]
    grad=[]
    for i,group in enumerate(ans["gradients_in_surface_order"]):
        for m,n,u,v in group:
            j=next(j for j,row in enumerate(d["surfaces"][i]["modes"]) if row[:2]==[m,n])
            for h,val in enumerate([u,v]):
                dy=2.e-7
                changes=[]
                for sign in [1.,-1.]:
                    t=copy.deepcopy(d)
                    t["surfaces"][i]["modes"][j][h+2]+=dy*sign
                    changes.append(calc(t)["D_advance_squared"])
                fd.append((changes[0]-changes[1])/(2*dy))
                grad.append(val)
    err=np.linalg.norm(np.subtract(fd,grad))/np.linalg.norm(grad)
    print("gradient",len(grad),"entries, relative discrepancy",err)
    if not err<1.e-8 or len(grad)!=18:
        raise ValueError("Incorrect gradient")
    t=copy.deepcopy(d)
    t["N"]-=3
    t["b_ref"]*=3.
    for row in t["surfaces"]:
        row["iota"]-=3.
        for mode in row["modes"]:
            m,n,a,b=mode
            z=3*(a-1j*b)*np.exp(1j*(.7*m+.64*n))
            mode[:]=[m,n-3*m,z.real,-z.imag]
    err=abs(calc(t)["D_advance_squared"]/cost-1.)
    print("origin, units, basis change",err)
    if not err<1.e-9:
        raise ValueError("Invariance failure")
    args,L=advance.interpolate(d)
    a=list(args)
    a[3]={k:0. for k in args[3]}
    a[4]=0.
    clean,delta=advance.build(*a,pitch_nodes=nq,bounce_nodes=nb)
    a[7]=1
    first,_=advance.build(*a,pitch_nodes=nq,bounce_nodes=nb)
    n=d["turns"]
    # z=1 and half of the full increment at the first event.
    factor=(2*n+1)*(4*n+1)/15.
    rel=abs(clean.cost_gradient()[0]/first.cost_gradient()[0]/factor-1.)
    print("zero advance exact scaling",factor,"relative discrepancy",rel)
    if not np.all(delta==0) or not rel<1.e-10:
        raise ValueError("Zero-advance limit")
    previous=np.inf
    for divisor in (1,8,64):
        t=copy.deepcopy(d)
        t["eta"]/=divisor
        t["turns"]*=divisor
        local=calc(t)["D_advance"]
        full=mirror.run(t,nq,nb,False)[0]["D_tip"]
        rel=abs(local/full-1.)
        print("divisor",divisor,"D local, full",local,full,"rel difference",rel,flush=True)
        if not rel<previous:
            raise ValueError("Check width limit")
        previous=rel


def check_design(key,lib,fine):
    f,bound=initial(key,lib,True)
    obs=sample(f,bound)
    m,k,scale=obs.m,obs.k,obs.B00
    N=int(f.helicity)
    grid=obs.grid.nb
    nq=192 if fine else 96
    eta=.04*abs(obs.w)/np.sqrt(obs.depth)
    raw={(int(h),int(h*N-obs.P*l)):obs.c[i,j]*scale
         for i,h in enumerate(m) for j,l in enumerate(k)}
    raw[0,0]=scale
    deriv={(int(h),int(h*N)):obs.bp[i,len(k)//2]*scale for i,h in enumerate(m)}
    begin=time.perf_counter()
    kernel,delta=advance.build(raw,obs.w+N,N,deriv,obs.shear,eta,scale,32,WIDER,nq,grid)
    elapsed=time.perf_counter()-begin
    times=[]
    for _ in range(12):
        start=time.perf_counter()
        cost,g=kernel.cost_gradient()
        times.append(time.perf_counter()-start)
    H,span=predict(obs,obs.c[:,k>0,None],eta,nq)
    pred=H["advance"][0,0]
    err=abs(cost/pred-1.)
    err_phase=max(abs(np.array([delta.min(),delta.max()])-span))
    print(key,"nodes",nq,grid,"positive keys",g.size,
          "construction s",elapsed,"median value and gradient s",np.median(times))
    print("D",np.sqrt(cost),"design result",np.sqrt(pred),"cost relative difference",err,
          "advance",span,"max endpoint change",err_phase)
    if not err<1.e-7 or not err_phase<1.e-8:
        raise ValueError("Local phase cross-check failed")


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--fine",action="store_true")
    opts=p.parse_args()
    synthetic(opts.fine)
    lib=tr.library()
    for key in ("QA0","QH0"):
        check_design(key,lib,opts.fine)
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

