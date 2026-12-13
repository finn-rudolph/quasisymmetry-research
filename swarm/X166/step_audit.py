"""Compare proposals, interpolation and restoration. See second.md and tip.md."""
from __future__ import annotations

import argparse
import sys
import traceback
import numpy as np
from audit import load


def main():
    p=argparse.ArgumentParser()
    p.add_argument("files",nargs="+")
    p.add_argument("--restore")
    args=p.parse_args()
    files=[load(path) for path in args.files]
    extra=load(args.restore) if args.restore else None
    for case in files[-1]:
        key=case["key"]
        print("case",key)
        primary=next(c for c in load("redesign_steps_fine") if c["key"]==key)
        joint=next(s["pred"] for s in primary["rows"] if s["score"]=="joint" and s["budget"]==2.)
        get=lambda f:next(x for x in f if x["key"]==key)
        for path,f in zip(args.files,files,strict=True):
            c=get(f)
            if "ranges" in c:
                print(path,c["ranges"],"tip start",c["start"])
                print("existing",[(k,v["32"]) for k,v in c["existing"].items()])
            elif "frozen" in c:
                print(path,"reversal start",c["initial"],"on primary",c["frozen"])
            elif "advance" in c:
                print(path,"advance range",c["advance"],"joint",c["existing"]["joint"])
            else:
                print(path,"range extremes",min(t["smin"] for t in c["checks"]),
                      max(t["smax"] for t in c["checks"]),"max energy residual",
                      max(t["energy"] for t in c["checks"]))
        for row in case["rows"]:
            tag=row["score"]
            pick=lambda f:next(r for r in get(f)["rows"] if r["score"]==tag)
            print(tag,"length relative to budget",row["length"]/row["radius"],
                  "dense relative check",abs(row["dense_length"]/row["length"]-1),
                  "max linear error",max(abs(np.array(row["linear"]))),
                  "normalized solver gap",row["solver"]["gap"])
            print(tag,"predicted E and D over joint",row["pred"]["E"]/joint["E"],
                  row["pred"]["response"]/joint["response"])
            for f,path in zip(files[:-1],args.files[:-1],strict=True):
                b=pick(f)
                d=np.linalg.norm(np.subtract(row["source"],b["source"]))/np.linalg.norm(row["source"])
                x=np.linalg.norm(np.subtract(row["coeff"],b["coeff"]))/np.linalg.norm(row["coeff"])
                def out(r):
                    if "local" in r:
                        return r["local"][r["score"]]
                    if "range_objective" in r:
                        return r["range_objective"]
                    return r["tip"]["32"] if "tip" in r else r["pred"]["reversal"]
                print(path,tag,"relative changes in source step, field step, training score",
                      d,x,abs(out(b)/out(row)-1.))
            if extra:
                r=pick(extra)
                print("restoration",tag,"field step relative change",r["solver"]["rel_change"],
                      "norm difference",r["length"]/row["length"]-1,
                      "absolute errors",np.abs(r["solver"]["history"][-1]["errors"]))
    if extra:
        listed=[r for c in extra for r in c["rows"]]
        print("overall restoration, max rel change",max(r["solver"]["rel_change"] for r in listed),
              "max absolute errors",np.max(np.abs([r["solver"]["history"][-1]["errors"]
                                                   for r in listed]),axis=0))
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

