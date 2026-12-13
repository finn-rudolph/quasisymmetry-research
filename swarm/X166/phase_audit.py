"""Compare local-control and finite-width designs at identical settings."""
from __future__ import annotations
import sys
import traceback

import numpy as np
from audit import load

def main():
    def rows(stem,key):
        case=next(v for v in load(stem) if v["key"]==key)
        return {r["score"]:r for r in case["rows"]}
    for key in ["QA0","QH0"]:
        print(key)
        steps=rows("phase_steps_fine",key)
        models=next(v for v in load("phase_steps_fine") if v["key"]==key)
        scores=models["existing"]|{k:r["local"] for k,r in steps.items()}
        all_rows=rows("all_restored",key)|rows("phase_restored",key)
        for k in ("kick","advance"):
            for tag in ("tip","joint","response"):
                p=all_rows[k]
                a=all_rows[tag]
                print(k,"relative step distance from",tag,
                      np.linalg.norm(np.subtract(p["coeff"],a["coeff"]))/a["length"])
        tables=[]
        for mesh in ["base","fine"]:
            a=rows("orbit_"+mesh,key)
            b=rows("phase_orbit_"+mesh,key)
            if a.keys()&b.keys():
                raise ValueError("Unexpected overlap")
            group=a|b
            tracks={k:r["tracks"][0] for k,r in group.items()}
            if len({(r["count"],r["nline"],r["eta"],r["shift"],r["start_s"]) for r in tracks.values()})!=1:
                raise ValueError("Nonmatching launches")
            print(mesh,"energy",max(r["energy"] for r in tracks.values()),
                  "momentum",max(r["momentum"] for r in tracks.values()))
            names=["joint","response","kick","advance","tip","tipcap"]
            summary={}
            for n in (1,8,32):
                vals={k:next(e for e in tracks[k]["results"] if e["k"]==n) for k in names}
                out=np.array([[r["all_tip"],r["tip"]] for r in vals.values()])
                print("n",n,"joint raw",out[0],"ratios all-tip/max")
                summary[n]=out
                for k,t in zip(vals,out/out[0],strict=True):
                    print(k,*t,"over tip",*(out[names.index(k)]/out[names.index("tip")]))
                if n==32:
                    for k in scores:
                        if k in names:
                            est=scores[k]
                            print("forecast/actual all-tip RMS",k,
                                  {j:round(d/vals[k]["all_tip"],7) for j,d in est.items()})
            tables.append(summary)
        for n in tables[0]:
            print("changes at",n,"kick and advance by all-tip and max",
                  abs(tables[0][n][2:4]/tables[1][n][2:4]-1.))
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
