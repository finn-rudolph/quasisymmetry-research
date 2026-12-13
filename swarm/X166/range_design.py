"""One capped proposal from twelve forecast settings, as in transfer.md."""
from __future__ import annotations

import argparse
import json
import sys
import time
import traceback

import trace as tr
import numpy as np

from audit import load
from design_input import initial,field_map
from orbit import GRIDS,sample
from reversal_design import matrices
from tip import Basis,fit,constrained

RADII=(.30,.55,.80)
WIDTHS=(.65,1.)
COUNTS=(8,32)


def propose(case,args,lib):
    key=case["key"]
    start=time.perf_counter()
    data=matrices(case)
    f,bound=initial(key,lib,True)
    dense,error=field_map(f,bound,31,47)
    ref=sample(f,bound)
    basis=Basis(ref,f,bound,data,GRIDS[args.grid],args.half,args.tol)
    checks=[]
    grams=[]
    for s in RADII:
        for factor in WIDTHS:
            local=basis.retarget(s,factor)
            print(key,"s",s,"relative width",factor,"time",time.perf_counter()-start,flush=True)
            family,info=fit(local,args.nq,COUNTS)
            print("checks",info,flush=True)
            for n,M in family.items():
                checks.append(dict(s=s,factor=factor,horizon=n,**info,initial=np.sqrt(M[0,0])))
                grams.append(M/M[0,0])
    total=np.mean(grams,axis=0)
    def ratios(x):
        v=np.r_[1.,x]
        return [float(np.sqrt(v@G@v)) for G in grams]
    joint=next(d for d in case["rows"] if d["budget"]==2. and d["score"]=="joint")
    x,quality=constrained(total,data,joint,True)
    dc=data["V"]@x
    y=np.r_[1.,x]
    pred={k[5:]:np.sqrt(y@H@y) for k,H in data.items() if k.startswith("gram_")}
    row=dict(score="range",budget=2.,radius=joint["radius"],source=dc.tolist(),coeff=x.tolist(),
             solver=quality,pred=pred,length=np.linalg.norm(x),dense_length=np.linalg.norm(dense@dc),
             linear=(data["params"][:,1:]@x).tolist(),range_objective=float(np.sqrt(quality["value"])),
             ratios=ratios(x))
    old={}
    for path in ["restored_steps","tip_restored"]:
        c=next(z for z in load(path) if z["key"]==key)
        for proposal in c["rows"]:
            old[proposal["score"]]=ratios(proposal["coeff"])
    print(key,"objective, solver",quality,"caps over joint",
          pred["E"]/joint["pred"]["E"],pred["response"]/joint["pred"]["response"])
    print("time",time.perf_counter()-start,"ratios",row["ratios"],flush=True)
    return dict(key=key,edge=case["edge"],source_hash=case["source_hash"],grid=args.grid,
                nq=args.nq,half=args.half,tol=args.tol,eta=basis.eta,normal=ref.B00,
                checks=checks,other_ratios=old,rows=[row])


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--nq",type=int,default=72)
    p.add_argument("--half",type=int,default=448)
    p.add_argument("--grid",choices=GRIDS,default="base")
    p.add_argument("--tol",type=float,default=1.e-10)
    p.add_argument("--out",default="range_steps.json")
    args=p.parse_args()
    path=tr.HERE/args.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("Output JSON must be in lane")
    lib=tr.library()
    data=[propose(c,args,lib) for c in load("redesign_steps_fine")]
    path.write_text(json.dumps(data,indent=1,allow_nan=False)+"\n")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

