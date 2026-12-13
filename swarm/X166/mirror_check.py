"""Sensitivity, symmetry and cross-implementation tests for mirror.py."""
from __future__ import annotations
import copy
import argparse
import json
import sys
import time
import traceback

import numpy as np
from scipy.special import roots_legendre
import trace as tr

from audit import load
from design_input import initial,WIDER
from metric import from_real
from mirror import build
from orbit import sample,GRIDS
from reversal_design import matrices
from tip import Basis,quadratic


def synthetic():
    d=json.loads((tr.HERE/"annulus.json").read_text())
    s=np.array([item["s"] for item in d["surfaces"]])
    iota=np.array([item["iota"] for item in d["surfaces"]])
    rows=[item["modes"] for item in d["surfaces"]]
    N=d["N"]
    def calc(tables,io=iota,hel=N,ref=d["b_ref"]):
        return build(s,tables,io,hel,d["s0"],d["eta"],ref,d["turns"],d["band"],32,144,1.e-11)
    tabs=[from_real(r) for r in rows]
    z=calc(tabs)
    cost,g=z.cost_gradient()
    print("example",len(z.keys),"positive-k modes, D squared",cost,flush=True)
    def evaluate(r):
        mat=[[tab[k] for k in z.keys] for tab in map(from_real,r)]
        return z.cost_gradient(mat)[0]
    fd=[]
    predicted=[]
    for i,group in enumerate(z.real_gradient(rows)):
        for m,n,x,y in group:
            j=next(a for a,v in enumerate(rows[i]) if v[:2]==[m,n])
            for h,gradient in enumerate((x,y)):
                eps=2.e-7
                r=copy.deepcopy(rows)
                r[i][j][2+h]+=eps
                high=evaluate(r)
                r[i][j][2+h]-=2*eps
                low=evaluate(r)
                fd.append((high-low)/(2*eps))
                predicted.append(gradient)
    err=np.linalg.norm(np.subtract(predicted,fd))/np.linalg.norm(fd)
    hom=abs(np.vdot(z.strengths,g).real/(2*cost)-1.)
    print("gradient entries",len(fd),"rel L2",err,"Euler error",hom)
    if err>1.e-9 or hom>1.e-11 or len(fd)!=18:
        raise ValueError("Real derivative failed")
    shifted=[{(m,n):v*np.exp(1j*(m*.472-n*.814)) for (m,n),v in t.items()} for t in tabs]
    shear=[{(m,n-3*m):v for (m,n),v in t.items()} for t in tabs]
    tesla=[{key:v*7. for key,v in t.items()} for t in tabs]
    for label,result in [("origins",calc(shifted)),("shear",calc(shear,iota-3,N-3)),
                         ("units",calc(tesla,ref=d["b_ref"]*7.))]:
        new,_=result.cost_gradient()
        diff=abs(new/cost-1)
        print(label,"relative cost difference",diff)
        if diff>1.e-8:
            raise ValueError(label+" test failed")
    sym=[{(m,n):v for (m,n),v in t.items() if m*N==n} for t in tabs]
    c0,g0=calc(sym).cost_gradient()
    print("projected-only score",c0,"number of derivatives",g0.size)
    if c0!=0. or g0.size!=0:
        raise ValueError("Expected no asymmetry and no derivatives")
    count=0
    bad=copy.deepcopy(tabs)
    bad[0][0,2]*=2
    for trial in [lambda:calc(bad),lambda:calc(tabs,np.array([.42,-.3,-.4])),
                  lambda:calc(tabs,ref=-1.),
                  lambda:build(s,tabs,iota,N,d["s0"],7.,1.,1,d["band"],4,64)]:
        try:
            trial()
        except ValueError as exc:
            count+=1
            print("rejected",str(exc))
    if count!=4:
        raise ValueError("Unexpected acceptance")


def origin(lib,case,args):
    key=case["key"]
    field,bound=initial(key,lib,True)
    ref=sample(field,bound)
    grid=GRIDS[args.grid]
    nq,nb,turns,tol=args.pitch,args.leg,args.turns,args.tol
    basis=Basis(ref,field,bound,matrices(case),grid,nb,tol)
    # Truncated off-line spectrum to keep the stand-alone map small.
    full=(np.abs(ref.m[:,None])<=3)&(np.abs(ref.k[None,:])<=5)
    full|=ref.k[None,:]==0
    if args.full:
        full[:]=True
    basis.co[:,~full]=0.
    ids=np.argwhere(full)
    x=-np.cos(np.linspace(0,np.pi,grid.nr))
    radii=(basis.origin+x/basis.ix)**2
    V=np.vander(x,grid.nr,increasing=True)
    spec=(V@basis.co.reshape(grid.nr,-1)).reshape(basis.co.shape)
    N=int(field.helicity)
    tables=[{(int(ref.m[i]),int(N*ref.m[i]-ref.P*ref.k[j])):row[i,j] for i,j in ids}
            for row in spec]
    start=time.perf_counter()
    op=build(radii,tables,N+V@basis.w,N,.5,basis.eta,1.,turns,WIDER,nq,nb,tol)
    dt=time.perf_counter()-start
    timings=[]
    for _ in range(12):
        t=time.perf_counter()
        cost,g=op.cost_gradient()
        timings.append(time.perf_counter()-t)
    mirror=op.cost_gradient()[0]
    print(key,"construction s",dt,"median value and gradient s",np.median(timings),
          "complex variables",g.size,"D",np.sqrt(mirror),flush=True)
    x,weights=roots_legendre(nq)
    direct=0.
    for q,w in zip(WIDER[0]+.5*(WIDER[1]-WIDER[0])*(x+1),weights,strict=True):
        a,b,d,_=basis.features(q,full=True)
        direct+=.5*w*quadratic(a,b,d,basis.k,turns)[0,0]
    diff=abs(mirror/direct-1.)
    print(key,"N",N,"positive-k keys",len(op.keys),"s range",op.checks["s_range"],
          "costs",mirror,direct,"relative error",diff,flush=True)
    if diff>1.e-7:
        raise ValueError("One-bounce implementations disagree")


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--full",action="store_true")
    p.add_argument("--grid",choices=["base","fine"],default="base")
    p.add_argument("--pitch",type=int,default=24)
    p.add_argument("--leg",type=int,default=320)
    p.add_argument("--turns",type=int,default=16)
    p.add_argument("--tol",type=float,default=1.e-11)
    args=p.parse_args()
    print("parameters",vars(args),flush=True)
    synthetic()
    lib=tr.library()
    for case in load("redesign_steps_fine"):
        origin(lib,case,args)
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
