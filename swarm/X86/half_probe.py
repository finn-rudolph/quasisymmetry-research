"""Exact normal graphs on singular finite-F strata, with all remaining scalars free."""
from affine_graph import Scalars, tables, graph, sym
import sys


def config(family):
    if family=="U0":return {"r":-1},("H30","J"),2
    if family=="V0":return {"h":-1},("H30","J"),2
    if family=="first":return {"h":"(r+1)/(3*r-1)"},("W30","W31"),1
    if family=="second":return {"h":"-r/(4*r+1)"},("W30","H30"),2
    if family=="ordinary":return {},("W30","W31"),2
    raise ValueError(family)


def main(argv):
    engine,family,order=argv[:3]
    sub,pivots,clock=config(family)
    keys=["W30","W31","H30","DW30","DW31","DH30","H40","DH40","H41","H42"]
    for arg in argv[3:]:
        key,v=arg.split("=")
        if key=="keys":keys=v.split(",")
        elif key=="pivots":pivots=tuple(v.split(","))
        else:sub[key]=v
    keys=tuple(dict.fromkeys([*pivots,*keys]))
    sc=Scalars(sub)
    t=tables(engine,int(order),sc,keys)
    det,series,out=graph(t,sc,int(order),pivots,clock)
    print("family",family,"clock",("n","z","A")[clock],"pivots",pivots,"det",sym(det),flush=True)
    print("first increments", [sym(p[1]) for p in series],flush=True)
    for h,row in out.items():
        for k,p in row.items():
            if p.n:print(h,k,sym(p) if len(p.n)<130 else f"{len(p.n)} numerator terms",flush=True)
    print("complete")


if __name__=="__main__":
    main(sys.argv[1:])
