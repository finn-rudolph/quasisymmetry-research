# Last updated 2026-11-27 14:09 by X49
"""Structural information on the level blocks at the raw corner."""
from raw49 import load_raw
from lower49 import level,rowlevel
from high49 import highest


def inspect():
    C,G,F=load_raw()
    F=highest(C,G,F)
    names=list(G)
    mapping={i:[] for i in range(3,9)}
    for i,r in enumerate(F):
        lev=rowlevel(names,r)
        mapping[lev].append(i)
    print("row levels",mapping)
    for lev in range(3,9):
        cols=[n for n in names if level(n)==lev and n!="k8v1"]
        print("LEVEL",lev,cols)
        end=min(8,lev+1)
        extra=[n for n in names if level(n)==end and n!="k8v1"]
        for i in mapping[lev]+([] if lev==8 else mapping[end]):
            row=F[i]
            mix=max(sum(m[names.index(n)] for n in cols+extra) for m in row.monoms())
            rowaff=[row.derivative(n) for n in cols]
            degree=max(sum(m[names.index(n)] for n in cols) for m in row.monoms())
            out=[("-" if not f else str(f)[:90] if len(f)<7 else f"{len(f)} terms") for f in rowaff]
            print(i,mix,degree,out)


if __name__=="__main__":
    inspect()
