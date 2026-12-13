"""Audit linear constraints, objective predictions and held-out redesigns."""
from __future__ import annotations

import argparse
import sys
import traceback

import numpy as np

from audit import load,relative


def rings(data,key):
    return np.array([[s[key] for block in ["training","held"]
                      for s in item[block]["rings"]] for item in [data["origin"],*data["rows"]]])


def values(data,group,key):
    return np.array([item[group]["scores"][key] for item in [data["origin"],*data["rows"]]])


def test(case):
    o=case["origin"]
    col=lambda a,k,f: a[k]["scores"][f]
    tag=case["key"]
    step=next(p for p in load(case["step_file"]) if p["key"]==tag)
    idx={(s["budget"],s["score"]):s for s in step["rows"]}
    rs=[idx[(r["budget"],r["score"])] for r in case["rows"]]
    arr=lambda k:np.array([r["solver"][k] for r in rs])
    print("\nCase",tag,"evaluation grid",case["grid"],"step",step["step"],"basis",step["dim"])
    print("start parameters",o["params"],"linear prediction scores",step["initial"])
    print("start training",o["training"]["scores"])
    print("start held",o["held"]["scores"])
    print("max normal residual",max(arr("normal_residual")),"max Hessian condition",max(arr("cond")))
    print("max linear constraint change",np.max(abs(arr("linear_constraints")),axis=0))
    print("max dense norm relative error",relative(arr("dense_length"),arr("length")))
    print("actual max |params-start|",np.max(np.abs(np.array([v["params"] for v in case["rows"]])-o["params"]),axis=0))
    for measure in ["Jerr","tail","parity","specErr","weightErr"]:
        print("max",measure,np.max(abs(rings(case,measure))))
    if not np.all(rings(case,"ok")):
        print("INELIGIBLE",[(d.get("score"),z["s"]) for d in [o,*case["rows"]]
                            for k in ["training","held"] for z in d[k]["rings"] if not z["ok"]])
        raise ValueError("Incomplete response coverage")
    for measure in ["gap","deriv","guard","action_error","prob_check","guard_angle"]:
        xs=rings(case,measure)
        print("range",measure,xs.min(),xs.max())
    ratio=lambda group,k:values(case,group,k)/col(o,group,k)
    for block in ["training","held"]:
        print("range lin over direct",block,
              *(f(values(case,block,"lin")/values(case,block,"D")) for f in (min,max)))
    d=ratio("training","D")
    e=ratio("training","E")
    held=["D","wings","wide","low","high","E","strength"]
    vals=np.array([ratio("held",k) for k in held]).T
    print("Ratios to start, below one is improvement")
    print("budget score step_fraction predD realizedD predE realizedE held_"+" held_".join(held))
    for i,v in enumerate(rs,1):
        pred=lambda k:v["pred"][k]/step["initial"][k]
        print(f'{v["budget"]:.3g} {v["score"]:10}',*(f"{x:.8g}" for x in [
            v["solver"]["length"]/v["radius"],pred("response"),d[i],pred("E"),e[i],*vals[i]]))
    for lim in step["budgets"]:
        js=np.array([i for i,v in enumerate(rs,1) if v["budget"]==lim])
        names={r["score"]:i for r,i in zip([rs[i-1] for i in js],js,strict=True)}
        if "response" not in names:
            continue
        for key in ["E","strength","diag","half","joint"]:
            if key not in names:
                continue
            a,b=names["response"],names[key]
            ratios=np.r_[d[a]/d[b],e[a]/e[b],vals[a]/vals[b]]
            print("response over",key,lim,*(f"{x:.8g}" for x in ratios))
        print("best index by validation goal",lim,dict(zip(held,
            [rs[i-1]["score"] for i in js[np.argmin(vals[js],axis=0)]],strict=True)))


def compare(a,b):
    print("\nResolution comparison for",b["key"])
    extract=lambda c:[(d["score"],d["budget"]) for d in c["rows"]]
    assert a["key"]==b["key"] and extract(a)==extract(b)
    u,v=[next(d for d in load(c["step_file"]) if d["key"]==b["key"]) for c in [a,b]]
    assert extract(u)==extract(v)
    changes=[np.linalg.norm(np.subtract(x["source"],y["source"]))/np.linalg.norm(y["source"])
             for x,y in zip(u["rows"],v["rows"],strict=True)]
    print("max relative source-step change",max(changes))
    print("field, max relative score difference, max difference of ratios to start")
    for key in ["D","lin","E","strength","half","diag"]:
        print("individual",key,relative(rings(a,key),rings(b,key)))
    for group in ["training","held"]:
        for k in b["origin"][group]["scores"]:
            x,y=[values(case,group,k) for case in [a,b]]
            print(group,k,relative(x,y),np.max(abs(x/x[0]-y/y[0])))
    for key in ["D","wings","wide","E","strength"]:
        for budget in v["budgets"]:
            js=np.array([i for i,r in enumerate(b["rows"]) if r["budget"]==budget])
            ids=[int(js[np.argmin(values(c,"held",key)[1:][js])]) for c in [a,b]]
            if ids[0]!=ids[1]:
                print("selection changed",key,budget,ids)
    print("max abs params difference",np.max(abs(
        np.subtract([r["params"] for r in a["rows"]],[r["params"] for r in b["rows"]])),axis=0))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("evaluations",nargs="*",default=["redesign_eval","redesign_eval_fine"])
    args=p.parse_args()
    runs=[load(f) for f in args.evaluations]
    for run in runs:
        for case in run:
            test(case)
    for run in runs[:-1]:
        for a,b in zip(run,runs[-1],strict=True):
            compare(a,b)
    print("DONE",len(runs),"evaluations")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
