"""Audit flux-coordinate orbit controls, width sensitivity and objective rankings."""
from __future__ import annotations
import argparse
import sys
import traceback

import numpy as np
from audit import load


def table(data):
    return {(c["key"],r["score"],v["factor"]):v for c in data for r in c["rows"] for v in r["tracks"]}


def case(c,pred=None):
    print("\n"+c["key"],"eta",c["eta"],"mv/eG",c["eta"]*c["normal"]*c["edge"]/c["G"]**2,
          "grid",c["grid"],"fine",c["fine"])
    checks=[a for d in c["rows"] for a in d["checks"]]
    print("interpolation max rms",np.max([v["rms"] for v in checks],axis=0))
    print("interpolation max rel",np.max([v["rel"] for v in checks],axis=0),
          "w abs",max(d["w_error"] for d in checks))
    data=table([c])
    for key in ["energy","momentum","max_angle","smin","smax","tip_error","seconds","all_steps"]:
        vals=[v[key] for v in data.values()]
        print(key,"range",min(vals),max(vals),"total" if key in ["seconds","all_steps"] else "",
              sum(vals) if key in ["seconds","all_steps"] else "")
    for r in c["rows"]:
        if "symmetric" in r:
            print(r["score"],"symmetric max",r["symmetric"]["results"][-1]["maximum"],
                  "local drift rel error vs width",[(s["eta"],s["local_diff"]) for s in r["local"]])
    if pred is not None:
        step=next(s for s in pred if s["key"]==c["key"])
        expected={"origin":step["start"],**step["existing"],
                  **{r["score"]:r["tip"] for r in step["rows"]}}
    keys=["tip","all_tip","middle","all_tip_middle","p90","maximum","final","outward"]
    for factor in sorted(set(k[2] for k in data)):
        group={k[1]:v for k,v in data.items() if k[2]==factor}
        print("factor",factor,"launches",set(r["count"] for r in group.values()))
        turns=sorted({e["k"] for v in group.values() for e in v["results"]})
        for n in turns:
            rows={k:next(r for r in d["results"] if r["k"]==n) for k,d in group.items()}
            print("turn",n,"best",dict(zip(keys,[min(rows,key=lambda k:rows[k][tag]) for tag in keys],strict=True)))
            if n not in [1,8,max(turns)]:
                continue
            print("proposal"," ".join(keys),"relative to joint" if "joint" in rows else "raw")
            for name,r in rows.items():
                norm=rows.get("joint",dict.fromkeys(keys,1.))
                body=[r[k]/norm[k] for k in keys]
                msg=" ".join(f"{x:.6g}" for x in body)
                other=""
                if pred is not None and factor==1. and name in expected and str(n) in expected[name]:
                    est=expected[name][str(n)]
                    other=f"prediction {est:.8g} pred/actual {est/r['all_tip']:.6g}"
                print(f"{name:10}",msg,f"raw {r['tip']:.8g} {r['all_tip']:.8g}",other)


def compare(coarse,fine):
    a,b=table(coarse),table(fine)
    names=sorted(set(a)&set(b))
    if not names:
        raise ValueError("Nothing comparable")
    print("matched field x width cases",len(names))
    for label in sorted(set(k[0] for k in names)):
        print(label)
        for n in [1,8,16,32,64]:
            errors=[]
            keys=["tip","all_tip","middle","all_tip_middle","p90","maximum","final","outward"]
            for i in names:
                if i[0]!=label:
                    continue
                pair=[next((r for r in d[i]["results"] if r["k"]==n),None) for d in (a,b)]
                if None in pair:
                    continue
                differences=[abs(pair[0][k]/pair[1][k]-1.) for k in keys]
                errors.append(differences)
                if n==32:
                    print(i,"tip, all_tip rel",differences[:2])
            if errors:
                print(n,"max rel differences",dict(zip(keys,[round(float(x),7) for x in np.max(errors,axis=0)],strict=True)))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("files",nargs="+")
    p.add_argument("--tip")
    args=p.parse_args()
    pred=load(args.tip) if args.tip else None
    data=[load(f) for f in args.files]
    for run,path in zip(data,args.files,strict=True):
        print("RUN",path)
        for c in run:
            case(c,pred)
    for run,path in zip(data[:-1],args.files[:-1],strict=True):
        print("CONVERGENCE",path,"to",args.files[-1])
        compare(run,data[-1])
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

