"""Evaluate prescreen.py choices using the independent torus records."""
import argparse
import sys
import traceback

import numpy as np
from audit import load,relative


def array(rows,window,key):
    return np.array([s["scores"][window][key] for s in rows])


def extract(block,window):
    rows=block["rows"]
    return {
        "edge":array(rows,window,"profile")[:,-1],
        "core":array(rows,window,"core"),
        "flux":array(rows,window,"flux"),
        "linear_edge":array(rows,window,"linear_profile")[:,-1],
        "linear_core":array(rows,window,"linear_core")
    }


def path(ref,blocks):
    tag=ref["pair"]
    assert all(b["pair"]==tag and b["psi"]==ref["psi"] and b["cases"]==ref["cases"]
               and b["radii"]==blocks[-1]["radii"] and b["turns"]==blocks[-1]["turns"]
               and [r["j"] for r in b["rows"]]==list(range(17)) for b in blocks)
    rows=ref["rows"]
    assert all(r["alpha"]==j/16 for j,r in enumerate(rows)) and len(rows)==17
    b0=np.array([r["iota0"] for r in rows])
    peak,rms,gb=np.array([[r[k] for r in rows] for k in ["peak","rms","b_rms"]])
    edge=np.array([r["scores"]["edge"] for r in rows])
    print("\nPath",tag,"reference winners peak, rms, b_rms",np.argmin(peak),np.argmin(rms),np.argmin(gb))
    print("max true-peak/edge",np.max(peak/edge))
    for idx,b in enumerate(blocks):
        grid=b["rows"]
        iota=np.array([r["iota0"] for r in grid])
        assert np.max(abs(iota-b0))<1.e-9
        q=lambda k: [r["check"][k] for r in grid]
        print("grid",idx,"nu",b["nt"],"panels",b["panels"],"offset",b["offset"],
              "seconds %.2f"%sum(r["elapsed"] for r in grid),
              "calls",min(q("steps")),max(q("steps")),
              "det %.2g pot %.2g half %.3g"%(max(q("det_error")),max(q("quad_error")),max(q("half_angular"))),
              "minrank %.3g"%min(s["rank"] for r in grid for s in r["scores"].values()))
    out={}
    for win in ["period","two_period","turn","full"]:
        scores=[extract(b,win) for b in blocks]
        print(win,"   j per grid | excess | score/goal range | gap runner up | rel change vs last by grid")
        for key,values in scores[-1].items():
            goal=peak if "edge" in key else rms
            idx=np.argsort(values)
            pick=idx[0]
            choices=[int(np.argmin(s[key])) for s in scores]
            loss=goal[pick]/min(goal)-1
            ratio=values/goal
            diff=[relative(s[key],values) for s in scores[:-1]]
            gap=values[idx[1]]/values[pick]-1.
            print(f"{key:12}",choices,f"{loss:.6g} {min(ratio):.7g} {max(ratio):.7g} {gap:.5g}",
                  *(f"{v:.3g}" for v in diff))
            out[win,key]=(choices,loss,min(ratio),max(ratio),gap,diff)
    points=blocks[-1]["radii"]
    reference=np.array([[q["E"][int(np.argmin(abs(np.array(q["x"])-x)))] for x in points] for q in rows])
    assert all(min(abs(np.array(r["x"])-x))<1.e-14 for r in rows for x in points)
    profiles=[array(b["rows"],"full","profile") for b in blocks]
    print("full profile ratio extrema by radius")
    print((profiles[-1]/reference).min(axis=0),(profiles[-1]/reference).max(axis=0))
    for i,row in enumerate(profiles[:-1]):
        print("max relative difference from last profile",i,relative(row,profiles[-1]))
    return out


def main():
    p=argparse.ArgumentParser()
    p.add_argument("data",nargs="*",default=["prescreen","prescreen_fine"])
    args=p.parse_args()
    baseline=load("decision_fine")
    data=[load(n) for n in args.data]
    assert all(len(s)==len(baseline)==4 for s in data)
    results=[path(ref,list(trial)) for ref,*trial in zip(baseline,*data,strict=True)]
    print("\nSummary. Last choices, maximum excess, score/target range, smallest runner-up gap, "
          "number of paths with different picks and maximum relative score change versus last grid.")
    for k in results[0]:
        choices,loss,small,large,gap,diff=map(np.array,zip(*(r[k] for r in results),strict=True))
        print(f"{k[0]:11} {k[1]:12}",choices[:,-1],
              f"{max(loss):.7g} {min(small):.7g} {max(large):.7g} {min(gap):.5g}",
              (choices[:,:-1]!=choices[:,-1:]).sum(axis=0),diff.max(axis=0))
    print("DONE 68 candidates on each of",len(data),"grids")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

