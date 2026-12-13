"""Summarize the completed paired-resolution studies. No field solves."""
import argparse
import json
from pathlib import Path
import sys
import traceback

import numpy as np

HERE=Path(__file__).resolve().parent


def load(name):
    return json.loads((HERE/(name+".json")).read_text())


def relative(x,y):
    return np.max(np.abs(np.divide(x,y)-1.))


def decisions():
    base,fine=load("decision"),load("decision_fine")
    goals=["peak","rms","b_rms","withheld_peak"]
    assert len(base)==len(fine)==4
    choices={}
    print("Fields on the common grid alpha=j/16. Ratios use the minimum for each goal separately.")
    for coarse,ref in zip(base,fine,strict=True):
        assert coarse["pair"]==ref["pair"] and not coarse["fine"] and ref["fine"]
        a,b=coarse["rows"],ref["rows"]
        assert len(a)==len(b)==17
        assert all(q["alpha"]==r["alpha"]==i/16 and q["x"]==r["x"]
                   for i,(q,r) in enumerate(zip(a,b,strict=True)))
        assert all(len(r["x"])==19 for r in b)
        tag=ref["pair"]
        controls=list(b[0]["scores"])
        def obj(rows,key):
            return np.array([q[key] if key in goals else q["scores"][key] for q in rows])
        values=np.array([obj(b,g) for g in goals])
        best=np.min(values,axis=1)
        winners=np.argmin(values,axis=1)
        print("\n",tag,ref["cases"],"psi=%.12g"%ref["psi"])
        print("best j",winners,"reference values",best)
        print("runner up relative excess",np.sort(values,axis=1)[:,1]/best-1.)
        print("iota0 range",min(r["iota0"] for r in b),max(r["iota0"] for r in b))
        print("iota1 range",min(r["iota1"] for r in b),max(r["iota1"] for r in b))
        print("peak positions",sorted(set(q["peak_x"] for q in b)))
        print("score name           j     peak     rms   b_rms  heldout_peak")
        for k in controls:
            j=int(np.argmin(obj(b,k)))
            ratio=values[:,j]/best
            print(f"{k:18}  {j:2d}   "+" ".join(f"{v:.6f}" for v in ratio))
            choices.setdefault(k,[]).append((j,ratio))
        print("changed choices after refinement",
              [k for k in goals+controls if np.argmin(obj(a,k))!=np.argmin(obj(b,k))])
        print("max E rel change",max(relative(x["E"],y["E"]) for x,y in zip(a,b)))
        for g in goals:
            print("max rel change",g,relative(obj(a,g),obj(b,g)))
        print("max score rel change",max(relative(obj(a,k),obj(b,k)) for k in controls))
        print("max fine checks", " ".join(f'{k}={max(abs(q["check"][k]) for q in b):.4g}'
              for k in b[0]["check"] if "iota" not in k))
    print("\nChoices on A B C D. Worst ratios per criterion.")
    for key,entries in choices.items():
        p=[j for j,v in entries]
        arr=np.array([v for j,v in entries])
        print(f"{key:18}",p," ".join(f"{q:.6f}" for q in arr.max(axis=0)))
    print("DONE 4 paired paths, 68 candidates, 19 radii including axis")


def fits():
    q=load("lsfit")
    assert len(q)==8
    pairs=[(d["case"],a,b) for d in q for a,b in zip(*d["grid"],strict=True)]
    assert len(pairs)==24
    print("name x E five/E dense/E free/E wrong/Ewrong free-slope displacement")
    for name,coarse,fine in pairs:
        h=4 if name in ["QH0","H1","QW"] else 0
        print(name, fine["x"],"%.5g"%fine["E"], *(f"{fine[k]:.7g}" for k in
               ["fraction","dense_fraction","free_fraction","wrong_fraction"]),
              "%.5g"%(fine["eta"]-h))
    for k in ["fraction","dense_fraction","free_fraction","wrong_fraction","target_weight",
              "five_rank","dense_rank","series_error","max_series_error","target_invariance","area","specErr"]:
        values=[b[k] for _,a,b in pairs]
        print("fine range",k,min(values),max(values))
    for k in ["E","five","dense","free","second_E"]:
        print("max rel change",k,max(relative(a[k],b[k]) for _,a,b in pairs))
    for name,a,b in pairs:
        if "comparison" in b:
            print(name, "direct disagreement max/E, rms/E, condition, shift error, by grid")
            for row in [a,b]:
                d=row["comparison"]
                print(*(d[k] for k in ["max_error_over_E","rms_error_over_E","cond","phi_error"]))
    print("DONE field-line controls",len(pairs),"pairs")


def paths():
    q=load("lsfit_paths")
    assert len(q)==4
    print("Selection by the five-time and dense scores on the edge. Ratios to optimum for actual peak E")
    for d in q:
        base,fine=d["grid"]
        assert len(base)==len(fine)==17
        def vec(key,rows=fine):
            return np.array([r[key] for r in rows])
        assert np.array_equal(vec("alpha"),np.arange(17)/16)
        print(d["pair"])
        for key in ("five","dense"):
            print(key)
            for rows in (base,fine):
                idx=np.argsort(vec(key,rows))
                j=idx[0]
                fraction=vec(key,rows)/vec("E",rows)
                print("j",j,"opt",np.argmin(vec("peak")),"peak ratio",vec("peak")[j]/min(vec("peak")),
                      "fraction range",min(fraction),max(fraction),
                      "best 3",idx[:3],"runner up excess",vec(key,rows)[idx[1]]/vec(key,rows)[j]-1.)
            print("max relative change",relative(vec(key,base),vec(key)))
        for key in ("five_rank","dense_rank","target_weight","free_fraction"):
            print("minimum",key,min(vec(key)))
        print("max series error",max(vec("max_series_error")))
        print("max discrepancy from decision.py",relative(vec("E"),vec("other_E")))
        print("target invariance error",max(vec("target_invariance")))
    print("DONE 4 paired paths")


if __name__=="__main__":
    cmd=argparse.ArgumentParser()
    cmd.add_argument("study",choices=["decisions","fits","paths"])
    try:
        {"decisions":decisions,"fits":fits,"paths":paths}[cmd.parse_args().study]()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

