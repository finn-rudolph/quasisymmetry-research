"""Matched local kick and phase-advance control optimizations. See phase.md."""
from __future__ import annotations
import argparse
import json
import sys
import time
import traceback

import numpy as np
from scipy.special import roots_legendre
import trace as tr

from audit import load
from design_input import initial,field_map,TRAIN,WIDER
from orbit import S0
from precession import Surface,SIZES
from reversal_design import matrices
from tip import weights,quadratic,constrained

N=32


def continuum(x):
    # 2 * (1 - sin(x)/x) / x^2
    u=np.abs(x)>.01
    ans=np.empty_like(x)
    ans[u]=2*(1-np.sinc(x[u]/np.pi))/x[u]**2
    v=x[~u]**2
    ans[~u]=1./3.-v/60.+v**2/2520.
    return ans


def increments(surf,c,nq):
    # Inputs c and B for this calculation both use the local B00.
    x,wt=roots_legendre(nq)
    q=WIDER[0]+.5*(WIDER[1]-WIDER[0])*(x+1.)
    w=surf.w
    for i,value in enumerate(q):
        Z,_,_,W=surf.projected(value,True)
        d=2.*Z/(w*abs(w))
        A=1j*(W[:,:,None]*c).sum(axis=0)
        yield wt[i],d,A


def predict(surf,c,eta,nq):
    k=surf.P*surf.k[surf.k>0]
    w=surf.w
    count=c.shape[-1]
    mats={key:np.zeros((count,count)) for key in ["kick","advance","continuum"]}
    delta=[]
    for wt,d,A in increments(surf,c,nq):
        b=(2*eta/abs(w))*A
        delta.append(eta*d)
        for key,phase in [("kick",0.),("advance",eta*d)]:
            mats[key]+=.5*wt*quadratic(.5*b,b,phase,k,N)
        # Continuum of event times at exposure N*eta.
        scale=N*N*continuum(k*d*N*eta)
        mats["continuum"]+=wt*np.real(b.conj().T@(b*scale[:,None]))
    return mats,[min(delta),max(delta)]


def design(case,lib,args):
    key=case["key"]
    data=matrices(case)
    f,bound=initial(key,lib,True)
    dense,_=field_map(f,bound,31,47)
    start=time.perf_counter()
    def obs(s):
        return Surface(f,f.solve(flux=s*bound[1],prev=bound),bound[1],SIZES[args.grid])
    ref=obs(S0)
    scale=[]
    for j,s in enumerate(TRAIN):
        surf=obs(s)
        if surf.flip!=ref.flip or np.max(abs(surf.c[:,surf.k>0]-data["c"][j,:,:,0]))>2.e-11:
            raise ValueError("Phase or sensitivity cache error")
        scale.append(surf.B00/ref.B00)
    c=np.einsum("i,imkd->mkd",np.array(scale)*weights(np.sqrt(S0)),data["c"])
    eta=.04*abs(ref.w)/np.sqrt(ref.depth)
    print(key,"setup",time.perf_counter()-start,flush=True)
    t=time.perf_counter()
    mats,span=predict(ref,c,eta,args.nq)
    print("advance range",span,"kernel time",time.perf_counter()-t,flush=True)
    def scores(x):
        z=np.r_[1.,x]
        return {k:np.sqrt(z@M@z) for k,M in mats.items()}
    baseline={"origin":scores(np.zeros(c.shape[-1]-1))}
    for r in next(d for d in load("all_restored") if d["key"]==key)["rows"]:
        baseline[r["score"]]=scores(r["coeff"])
    joint=next(d for d in case["rows"] if d["budget"]==2. and d["score"]=="joint")
    rows=[]
    for tag in ["kick","advance"]:
        x,quality=constrained(mats[tag],data,joint,False)
        z=np.r_[1.,x]
        dc=data["V"]@x
        pred={k[5:]:np.sqrt(z@H@z) for k,H in data.items() if k.startswith("gram_")}
        row=dict(score=tag,budget=2.,radius=joint["radius"],source=dc.tolist(),coeff=x.tolist(),
                 solver=quality,pred=pred,length=np.linalg.norm(x),dense_length=np.linalg.norm(dense@dc),
                 linear=(data["params"][:,1:]@x).tolist(),local=scores(x))
        rows.append(row)
        print(tag,"scores",row["local"],"gap",quality["gap"])
    return dict(key=key,edge=case["edge"],source_hash=case["source_hash"],grid=args.grid,
                nq=args.nq,turns=N,advance=span,eta=eta,normal=ref.B00,existing=baseline,rows=rows)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--nq",type=int,default=96)
    p.add_argument("--grid",choices=SIZES,default="base")
    p.add_argument("--out",default="phase_steps.json")
    a=p.parse_args()
    path=tr.HERE/a.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("Lane JSON only")
    lib=tr.library()
    cases=[design(c,lib,a) for c in load("redesign_steps_fine")]
    path.write_text(json.dumps(cases,indent=1,allow_nan=False)+"\n")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
