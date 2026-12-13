"""Audit the matched local control on the withheld launch settings."""
from __future__ import annotations
import sys
import traceback

import numpy as np
from audit import load
from stress_audit import SETTINGS,SCORES,geo


def case(path,key):
    return next(c for c in load(path) if c["key"]==key)


def row(path,key,name):
    return next(r for r in case(path,key)["rows"] if r["score"]==name)


def results(key,suffix):
    base="stress"+suffix
    extra="phase_stress"+suffix
    slots=[]
    headings=[]
    for tag,src in (("joint",base),("range",base),("local_range",extra)):
        runs=row(src,key,tag)["tracks"]
        metrics={(t["start_s"],t["factor"],r["k"]):r for t in runs for r in t["results"]}
        if sorted(metrics)!=sorted(SETTINGS):
            raise ValueError("Missing or new launches")
        slots.append([[metrics[x][score] for x in SETTINGS] for score in SCORES])
        headings.append([[t[name] for name in ("start_s","eta","factor","nline","npitch",
                                               "count","shift")] for t in runs])
    if not np.allclose(headings,headings[:1],rtol=1.e-12,atol=1.e-14):
        raise ValueError("Mismatched launch groups")
    print(key,base,"local launches",sum(t["count"] for t in runs),
          "max energy and momentum",*(max(t[s] for t in runs) for s in ("energy","momentum")))
    values=np.moveaxis(np.array(slots),0,-1)
    if np.any(values<=0.) or not np.all(np.isfinite(values)):
        raise ValueError("Invalid track value")
    R=values/values[...,:1]
    for j,name in enumerate(SCORES):
        print(name,"range/joint, local/joint, local/range")
        A=np.column_stack((R[j,:,1:],R[j,:,2]/R[j,:,1]))
        for x,r in zip(SETTINGS,A,strict=True):
            print(x,*[f"{t:.8g}" for t in r])
        print("geomean",geo(A),"worst",np.max(A,axis=0),"min",np.min(A,axis=0),
              "count below 1",np.sum(A<1.,axis=0))
        print("geomeans at 8 and 32",geo(A[::2]),geo(A[1::2]))
    return values


def main():
    for key in ("QA0","QH0"):
        a=row("phase_range_restored",key,"local_range")
        b=row("all_restored",key,"range")
        print(key,"relative distance to range",
              np.linalg.norm(np.subtract(a["coeff"],b["coeff"]))/b["length"])
        base=results(key,"")
        fine=results(key,"_fine")
        for i,name in enumerate(SCORES):
            print(name,"max relative changes raw local, ratio to range",
                  np.max(abs(base[i,:,2]/fine[i,:,2]-1.)),
                  np.max(abs(base[i,:,2]/fine[i,:,2]*fine[i,:,1]/base[i,:,1]-1.)))
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

