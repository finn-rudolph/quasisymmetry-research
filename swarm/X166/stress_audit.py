"""Compare all withheld trajectory outcomes, including worst transfers."""
from __future__ import annotations
import argparse
import itertools
import sys
import traceback
import numpy as np
from audit import load
from merge_steps import TAGS
from stress import RADII,WIDTHS,COUNTS

SETTINGS=list(itertools.product(RADII,WIDTHS,COUNTS))
SCORES=("tip","all_tip")


def table(case):
    lookup={(r["score"],v["start_s"],v["factor"],row["k"]):row
            for r in case["rows"] for v in r["tracks"] for row in v["results"]}
    if len(lookup)!=len(SETTINGS)*len(TAGS):
        raise ValueError("Expected complete design and launch grids")
    A=np.array([[[lookup[(name,)+x][measure] for name in TAGS]
                 for x in SETTINGS] for measure in SCORES])
    if np.any(A<=0.) or not np.all(np.isfinite(A)):
        raise ValueError("Expected finite nonzero results")
    return A


def ratios(A):
    return A/A[...,TAGS.index("joint"),None]


def geo(R):
    return np.exp(np.mean(np.log(R),axis=-2))


def describe(case):
    print("case",case["key"],case["mesh"])
    trials=[v for r in case["rows"] for v in r["tracks"]]
    for k in ("energy","momentum","max_angle","smin","smax","tip_error","count","seconds"):
        x=[v[k] for v in trials]
        print(k,min(x),max(x))
    print("total launched",sum(v["count"] for v in trials),"integrator steps",
          sum(v["all_steps"] for v in trials))
    A=table(case)
    R=ratios(A)
    for j,score in enumerate(SCORES):
        print("score",score,"ratios to joint, columns",TAGS)
        for i,x in enumerate(SETTINGS):
            print(x,"joint",f"{A[j,i,TAGS.index('joint')]:.8g}",
                  " ".join(f"{v:.6f}" for v in R[j,i]),"best",TAGS[np.argmin(R[j,i])])
        print("name, geometric mean, worst, worst choice, wins, better than joint, 8 and 32 means")
        for k,tag in enumerate(TAGS):
            a=R[j,:,k]
            print(f"{tag:10}",f"{geo(R)[j,k]:.6f}",f"{max(a):.6f}",SETTINGS[np.argmax(a)],
                  np.sum(np.argmin(R[j],axis=1)==k),np.sum(a<1.),
                  [round(float(geo(R[j,l::2,:])[k]),6) for l in range(2)])


def compare(c,f):
    print("compare",c["key"],c["mesh"],"to",f["mesh"])
    a,b=table(c),table(f)
    for j,name in enumerate(SCORES):
        A,B=a[j],b[j]
        err=np.abs(A/B-1.)
        i,k=np.unravel_index(np.argmax(err),err.shape)
        ra,rb=ratios(A),ratios(B)
        print(name,"raw rel median, max, location",np.median(err),err[i,k],SETTINGS[i],TAGS[k],
              "max abs differences in means, worst",
              np.max(abs(geo(ra)-geo(rb))),np.max(abs(ra.max(axis=0)-rb.max(axis=0))))
        print("winner changes",[(SETTINGS[h],TAGS[l],TAGS[m])
             for h,(l,m) in enumerate(zip(A.argmin(axis=1),B.argmin(axis=1),strict=True)) if l!=m])


def main():
    p=argparse.ArgumentParser()
    p.add_argument("files",nargs="+")
    files=p.parse_args().files
    runs=[load(f) for f in files]
    for path,run in zip(files,runs,strict=True):
        print("FILE",path)
        for c in run:
            describe(c)
    for run in runs[:-1]:
        for c in run:
            compare(c,next(d for d in runs[-1] if d["key"]==c["key"]))
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
