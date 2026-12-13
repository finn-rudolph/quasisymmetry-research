"""Check the signed width limit and its finite-duration filter at selected pitches."""
from __future__ import annotations
import argparse
import sys
import traceback

import numpy as np
from scipy.optimize import brentq

import trace as tr
from audit import load
from design_input import initial
from orbit import S0,GRIDS
from phase import continuum
from precession import SIZES
from reversal_design import matrices
from tip import Basis,quadratic


def check(case,lib,args):
    key=case["key"]
    f,bound=initial(key,lib,True)
    # A finer inner quadrature on the stationary projected well.
    from precession import Surface
    ring=f.solve(flux=S0*bound[1],prev=bound)
    ref=Surface(f,ring,bound[1],SIZES[args.grid])
    basis=Basis(ref,f,bound,matrices(case),GRIDS[args.grid],args.half,2.e-12)
    w=ref.w
    qstar=ref.reversal()[0]["root"]
    heights=[.102,.22,.40,.60,.77,qstar,.905]
    limit=[]
    dphi=[]
    weights=[]
    horizon=basis.eta*16
    print(key,"w",w,"eta",basis.eta,"pitches",heights,"exposure",horizon,flush=True)
    for q in heights:
        Z,_,_,W=ref.projected(q,True)
        t0=brentq(lambda t:np.cos(ref.m*t)@ref.c0-ref.lo-q*ref.depth,-np.pi,0.)
        A=1j*(W*ref.c[:,ref.k>0]).sum(axis=0)
        d=2*Z/(w*abs(w))
        limit.append((2/abs(w))*np.exp(-1j*basis.k*t0/w)*A)
        dphi.append(d)
        weights.append((8*horizon**2/w**2)*(abs(A)**2)@continuum(basis.k*d*horizon))
    def rel(x,y):
        return np.linalg.norm(np.subtract(x,y))/np.linalg.norm(y)
    print("columns subdivision, relative norms d, full, twice half, score squared, advance at root")
    for parts in (1,8,64,512):
        model=basis.retarget(S0,1./parts)
        count=parts*16
        half=[]
        total=[]
        advance=[]
        vals=[]
        for q in heights:
            a,b,d,info=model.features(q,full=True)
            half.append(2*a[:,0]/model.eta)
            total.append(b[:,0]/model.eta)
            advance.append(d/model.eta)
            vals.append(quadratic(a,b,d,model.k,count)[0,0])
        errs=[rel(advance,dphi),rel(total,limit),rel(half,limit),rel(vals,weights)]
        print(parts,*errs,advance[-2],flush=True)
    if max(errs)>0.02 or not np.all(np.isfinite(errs)):
        raise ValueError("Width expansion not resolved")


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--grid",choices=["base","fine"],default="base")
    p.add_argument("--half",type=int,default=640)
    a=p.parse_args()
    lib=tr.library()
    print("parameters",vars(a))
    for c in load("redesign_steps_fine"):
        check(c,lib,a)
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
