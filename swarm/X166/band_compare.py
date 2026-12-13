"""Post hoc filter of M182 survey rows. Original drift values are unchanged."""
from __future__ import annotations
import itertools
import json
from pathlib import Path
import sys
import traceback

import numpy as np


def main():
    here=Path(__file__).resolve().parent
    def load(p):
        return json.loads(p.read_text())
    def key(r):
        return r["config"],float(r["s"])
    guards={key(r):r["band"] for r in load(here/"band_survey.json")}
    chi={key(r):r["chi"] for r in load(here/"well_survey.json")}
    survey=load(here.parent/"M182"/"survey.json")
    if len(survey)!=45 or len(guards)!=45:
        raise ValueError("Survey has changed")
    circles=[]
    for r in survey:
        b=guards[key(r)]
        base,fine=[r[j]["pieces"][1] for j in ["base","refined"]]
        old=base["nonsimple"]==fine["nonsimple"]==0
        if b["status"]=="bracket":
            a,c=b["inside"]
            d,e=b["outside"]
            new=a<.15 and c>.85
            if not new and not (d>.15 or e<.85):
                raise ValueError("Uncertain endpoint")
        elif b["status"].startswith("blocked"):
            new=False
        else:
            raise ValueError("Unresolved item")
        if old!=new:
            print("changed",key(r),"old",old,"new",new,"chi",chi[key(r)])
        circles.append((r,old,new))
    for i in (1,2):
        keep=[x[0] for x in circles if x[i]]
        qa=[r for r in keep if r["set"]=="A"]
        fresh=[r for r in keep if r["set"] in {"F","F2"}]
        fail=[x[0] for x in circles if not x[i]]
        print(("sampled" if i==1 else "adaptive"),"keep",len(keep),"control",len(qa),"fresh",len(fresh),
              "max pass chi",max(chi[key(r)] for r in keep),"min fail chi",min(chi[key(r)] for r in fail))
        direct=np.sqrt([[r[mesh]["pieces"][1]["D2"] for r in fresh] for mesh in ("base","refined")])
        pred=np.sqrt([r["score"]["D2lin"] for r in fresh])
        for mesh,row in zip(("base","refined"),direct,strict=True):
            ratio=pred/row
            print(mesh,"min max median error",ratio.min(),ratio.max(),np.median(abs(ratio-1)))
        tol=2*abs(direct[1]/direct[0]-1)
        b=direct[0]
        pairs=[(a,c) for a,c in itertools.combinations(range(len(b)),2)
               if abs(b[a]/b[c]-1)>max(tol[a],tol[c])]
        print("pairs",len(pairs),"out of",len(b)*(len(b)-1)//2)
        for k,v in (("lin",pred),("strength",[r["qs"]["Q1"] for r in fresh]),
                    ("E",[r["qs"]["E"] for r in fresh])):
            print("agreement",k,sum(int((v[a]-v[c])*(b[a]-b[c])>0) for a,c in pairs))
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
