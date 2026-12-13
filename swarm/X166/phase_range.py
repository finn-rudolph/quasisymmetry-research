"""Capped local phase-advance control on the twelve settings in transfer.md."""
from __future__ import annotations
import argparse
import json
import sys
import time
import traceback

import numpy as np
import trace as tr

from audit import load
from design_input import initial,field_map,TRAIN
from phase import increments
from orbit import S0
from range_design import RADII,WIDTHS,COUNTS
from precession import Surface,SIZES
from reversal_design import matrices
from tip import weights,quadratic,constrained


def propose(case,args,lib):
    key=case["key"]
    start=time.perf_counter()
    data=matrices(case)
    f,bound=initial(key,lib,True)
    dense,_=field_map(f,bound,31,47)
    def obs(s):
        return Surface(f,f.solve(flux=s*bound[1],prev=bound),bound[1],SIZES[args.grid])
    ref=obs(S0)
    eta=.04*abs(ref.w)/np.sqrt(ref.depth)
    B00=[]
    for i,s in enumerate(TRAIN):
        surf=obs(s)
        if surf.flip!=ref.flip or np.max(abs(surf.c[:,surf.k>0]-data["c"][i,:,:,0]))>2.e-11:
            raise ValueError("Phase or sensitivity cache mismatch")
        B00.append(surf.B00)
    grams=[]
    checks=[]
    kernel=0.
    advance=[]
    for s in RADII:
        surf=obs(s)
        if surf.flip!=ref.flip:
            raise ValueError("Check phase convention")
        t=time.perf_counter()
        # The local projected action and W are in units of this surface's B00.
        c=np.einsum("i,imkd->mkd",np.array(B00)*weights(np.sqrt(s))/surf.B00,data["c"])
        freq=surf.P*surf.k[surf.k>0]
        mats={(fct,n):0. for fct in WIDTHS for n in COUNTS}
        for wt,d,A in increments(surf,c,args.nq):
            for fct in WIDTHS:
                scaled=eta*fct*ref.B00/surf.B00
                b=(2*scaled/abs(surf.w))*A
                delta=scaled*d
                advance.append(delta)
                for n in COUNTS:
                    mats[fct,n]+=.5*wt*quadratic(.5*b,b,delta,freq,n)
        kernel+=time.perf_counter()-t
        for (fct,n),M in mats.items():
            if M[0,0]<=0.:
                raise ValueError("Zero initial score")
            checks.append(dict(s=s,factor=fct,horizon=n,initial=np.sqrt(M[0,0])))
            grams.append(M/M[0,0])
        print(key,"radius",s,"elapsed",time.perf_counter()-start,flush=True)
    total=np.mean(grams,axis=0)
    def ratios(x):
        v=np.r_[1.,x]
        return [float(np.sqrt(v@G@v)) for G in grams]
    joint=next(d for d in case["rows"] if d["budget"]==2. and d["score"]=="joint")
    x,quality=constrained(total,data,joint,True)
    dc=data["V"]@x
    y=np.r_[1.,x]
    pred={k[5:]:np.sqrt(y@H@y) for k,H in data.items() if k.startswith("gram_")}
    row=dict(score="local_range",budget=2.,radius=joint["radius"],source=dc.tolist(),coeff=x.tolist(),
             solver=quality,pred=pred,length=np.linalg.norm(x),dense_length=np.linalg.norm(dense@dc),
             linear=(data["params"][:,1:]@x).tolist(),range_objective=float(np.sqrt(quality["value"])),
             ratios=ratios(x))
    group=next(z for z in load("all_restored") if z["key"]==key)
    old={v["score"]:ratios(v["coeff"]) for v in group["rows"]}
    print(key,"objective, solver",quality,"caps over joint",
          pred["E"]/joint["pred"]["E"],pred["response"]/joint["pred"]["response"])
    print("time",time.perf_counter()-start,"kernel",kernel,"ratios",row["ratios"],flush=True)
    return dict(key=key,edge=case["edge"],source_hash=case["source_hash"],grid=args.grid,
                nq=args.nq,eta=eta,normal=ref.B00,advance=[min(advance),max(advance)],
                checks=checks,existing=old,rows=[row])


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--nq",type=int,default=96)
    p.add_argument("--grid",choices=SIZES,default="base")
    p.add_argument("--out",default="phase_range.json")
    args=p.parse_args()
    path=tr.HERE/args.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("Lane JSON only")
    lib=tr.library()
    rows=[propose(c,args,lib) for c in load("redesign_steps_fine")]
    path.write_text(json.dumps(rows,indent=1,allow_nan=False)+"\n")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

