"""Check the orbit response for individual q, labels and half bounces."""
from __future__ import annotations

import argparse
import sys
import traceback

import trace as tr
import numpy as np
from scipy.optimize import brentq

from audit import load
from design_input import initial,WIDER
from orbit import sample,library,GRIDS,Spline,S0,PI
from reversal_design import matrices
from tip import Basis,quadratic


def signals(model,turns,nq,nline,shift,full):
    # Compare the quadratic form to direct dense phase sums. Return
    # individual signed responses on the actual launch grid as well.
    q=WIDER[0]+(WIDER[1]-WIDER[0])*(np.arange(nq)+.5)/nq
    label=2*PI*(np.arange(nline)+shift)/nline
    preds=[]
    worst=0.
    k=model.k
    period=k[0]
    for z in q:
        a,b,delta,_=model.features(z,full)
        y=model.base+z*model.depth
        t0=brentq(lambda t:model.field(S0,t)[0]-y,-PI,0.,xtol=1.e-14)
        u=label/period+t0/model.w0
        # Direct recurrence for each half period.
        U=np.exp(1j*np.outer(u,k))
        dense=np.exp(1j*np.outer(2*PI*np.arange(384)/(period*384),k))
        mat=np.empty((len(k),2*turns),complex)
        R=np.exp(1j*k*delta)
        X=np.ones_like(R)
        S=np.zeros_like(R)
        for j in range(turns):
            mat[:,2*j]=S*b[:,0]+X*a[:,0]
            S+=X
            mat[:,2*j+1]=S*b[:,0]
            X*=R
        preds.append(2*(U@mat).real)
        rms2=np.mean((2*(dense@mat).real)**2)
        val=quadratic(a,b,delta,k,turns)[0,0]
        worst=max(worst,abs(rms2/val-1.))
    if worst>1.e-10:
        raise ValueError("Phase-average inconsistency")
    print("full",full,"max relative form discrepancy",worst)
    return np.stack(preds,axis=1).reshape(nline*nq,2*turns)


def run(f,case,outer,grid,lib,args):
    ref=sample(f,outer)
    data=matrices(case)
    model=Basis(ref,f,outer,data,grid,args.half,2.e-12)
    nline,nq=12,13
    seq=[signals(model,args.turns,nq,nline,grid.shift,full) for full in [False,True]]
    linear,exact=seq
    rms=lambda x:np.sqrt(np.mean(np.square(x)))
    print("full signal rms",rms(exact),"three-point rms",rms(linear),
          "relative interpolation discrepancy",rms(exact-linear)/rms(exact))
    results=[]
    for eps in [0.,1.,1./8.,1./64.,1./512.]:
        solver=Spline(lib,grid,ref,ref.B00,model.disk,off_factor=eps)
        d,events=solver.track(model.eta,args.turns,nline=nline,npitch=nq,events=True)
        ds=events[:,:,1]-S0
        if eps==0:
            offset=ds.copy()
            continue
        rel=rms((ds-offset)/eps-exact)/rms(exact)
        raw=rms(ds/eps-exact)/rms(exact)
        modeldiff=rms(ds/eps-linear)/rms(linear)
        results.append(rel)
        print("eps",eps,"relative discrepancy with and without baseline subtraction, three-point",
              rel,raw,modeldiff,"RMS over linear",rms(ds)/(eps*rms(exact)),flush=True)
    if results[-1]>0.02 or results[-1]>=results[0]:
        raise ValueError("First variation discrepancy above check threshold")


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--grid",choices=GRIDS,default="base")
    p.add_argument("--half",type=int,default=640)
    p.add_argument("--turns",type=int,default=8)
    args=p.parse_args()
    grid=GRIDS[args.grid]
    print("grid",grid,"turns",args.turns,"nodes per leg",args.half)
    lk,lib=tr.library(),library(grid.nr)
    for case in load("redesign_steps_fine"):
        print("Field",case["key"])
        field,outer=initial(case["key"],lk,True)
        run(field,case,outer,grid,lib,args)
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

