"""Triangular and affine elimination of even full-speed pole coefficients."""
import argparse
import json
from flint import fmpq_mpoly
from full_jets import FullPole
from euler_rows import SCRATCH


def load(source,depth,settings=None):
    data=json.loads((SCRATCH/(source+".json")).read_text())
    calc=FullPole(data["depth"],settings)
    r=calc.r
    assert data["names"]==r.names
    raw={}
    # Every lower specialization is applied in the polynomial ring.
    for label,val in data["raw"].items():
        nm,j=label.split("_h");j=int(j)
        if j<=depth:
            p=fmpq_mpoly(val,r.ctx)
            if settings:
                p=r.red(p.compose(*[calc.base[s] for s in r.names]))
            raw[nm,j]=p
    calc.presentation()
    return calc,raw


def basic(calc,raw,depth):
    for j in range(depth+1):
        calc.solve_at(raw,j)
    calc.constraints={k:p for k,v in calc.constraints.items() if (p:=calc.image(v))}
    return calc.constraints


def write_small(calc,out):
    r=calc.r
    for nm,p in calc.constraints.items():
        ns=[s for s in r.names if p.degrees()[r.idx[s]]>0]
        print(nm,"size",len(p),"vars",",".join(ns),flush=True)
        if len(p)<=36:print(" ",p,flush=True)
    data={"names":r.names,"solved":{s:str(p) for s,p in calc.val.items() if p!=r.g[s]},
          "pivots":calc.pivots,"remaining":{s:str(p) for s,p in calc.constraints.items()}}
    path=SCRATCH/(out+".json")
    path.write_text(json.dumps(data,sort_keys=True,separators=(",",":")))
    print("small file",path.stat().st_size,flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("depth",type=int)
    a.add_argument("--source",default="full7")
    a.add_argument("--set",action="append",default=[])
    a.add_argument("--output",default="reduced_full")
    o=a.parse_args()
    calc,rows=load(o.source,o.depth,dict(p.split("=") for p in o.set))
    basic(calc,rows,o.depth)
    write_small(calc,o.output)
