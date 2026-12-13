"""Quantify differences between spatial and flux-coordinate orbit samples."""
from __future__ import annotations
import argparse
import sys
import traceback

import numpy as np
from audit import load

def rms(x):
    return np.sqrt(np.mean(x*x))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("files",nargs="+")
    a=p.parse_args()
    values=[]
    for name in a.files:
        data=load(name)
        items={}
        print("FILE",name)
        for c in data:
            print(c["key"],c["params"])
            for v in c["rows"]:
                D,F=(np.array(v["signed_"+tag]) for tag in ["direct","flux"])
                if D.shape!=F.shape or D.shape!=(v["count"],2*c["params"]["turns"]):
                    raise ValueError("Shape error")
                if not np.all(np.isfinite(D+F)):
                    raise ValueError("Nonfinite results")
                if abs(rms(D-F)/rms(D)-v["rel"])>1.e-12:
                    raise ValueError("RMS convention")
                joint=next(z for z in c["rows"] if z["score"]=="joint")
                print(v["score"],"RMS relative to joint",rms(D)/joint["direct_rms"],
                      rms(F)/joint["flux_rms"],"max RMS ratio",v["direct_max"]/joint["direct_max"],
                      "RMS in s",rms(D),"max signed absolute difference",np.max(abs(F-D)),
                      "rel L2",rms(D-F)/rms(D),"max excursion",np.max(abs(D)))
                items[c["key"],v["score"]]=v
            for k in ["rel","time","angle","phi","max_shift_error","section_gap"]:
                print("max",k,max(v[k] for v in c["rows"]))
            print("checks maxima",np.max([v["checks"] for v in c["rows"]],axis=0))
        print("launches",sum(v["count"] for v in items.values()),"direct steps",
              sum(v["total_steps"] for v in items.values()))
        values.append(items)
    for coarse in values[:-1]:
        final=values[-1]
        if coarse.keys()!=final.keys():
            raise ValueError("Runs must match")
        for k,d in coarse.items():
            f=final[k]
            if d["q"]!=f["q"] or d["count"]!=f["count"]:
                raise ValueError("Launches must match")
            print("resolution",k)
            for j in ["direct","flux"]:
                x,y=np.array(d["signed_"+j]),np.array(f["signed_"+j])
                print(j,"signed rel L2",rms(x-y)/rms(y),"max abs",np.max(abs(x-y)),
                      "RMS rel change",abs(rms(x)/rms(y)-1))
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
