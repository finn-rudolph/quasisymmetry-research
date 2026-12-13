"""Transfer comparison of the eight restored designs. See transfer.md."""
from __future__ import annotations
import argparse
import json
import sys
import time
import traceback

import trace as tr
import numpy as np

from design_input import initial
from merge_steps import TAGS
from orbit import GRIDS,library,proposal,sample,radial_data,Spline

RADII=(.35,.65)
WIDTHS=(.50,1.)
COUNTS=(8,32)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--grid",choices=GRIDS,default="base")
    p.add_argument("--lines",type=int,default=8)
    p.add_argument("--pitches",type=int,default=32)
    p.add_argument("--fine",action="store_true")
    p.add_argument("--file",default="all_restored")
    p.add_argument("--names",nargs="+",default=TAGS)
    p.add_argument("--out",default="stress.json")
    a=p.parse_args()
    path=tr.HERE/a.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("Lane JSON only")
    g=GRIDS[a.grid]
    lib,solver=tr.library(),library(g.nr)
    print("mesh",g,"fine tori",a.fine,"lines",a.lines,"pitches",a.pitches,flush=True)
    cases=[]
    for key in ("QA0","QH0"):
        field,bound=initial(key,lib,a.fine)
        ref=sample(field,bound)
        normal=ref.B00
        eta=.04*abs(ref.w)/np.sqrt(ref.depth)
        print(key,"reference B",normal,"eta",eta,"edge",bound[1],flush=True)
        rows=[]
        for tag in a.names:
            start=time.perf_counter()
            f,outer,central=proposal(key,tag,field,bound,a.file)
            data=radial_data(f,outer,central,g,normal)
            model=Spline(solver,g,central,normal,data)
            print("field",key,tag,"setup",time.perf_counter()-start,flush=True)
            obs=[]
            for s in RADII:
                for factor in WIDTHS:
                    run=model.track(factor*eta,max(COUNTS),a.lines,a.pitches,launch=s)
                    del run["q"]
                    run["results"]=[r for r in run["results"] if r["k"] in COUNTS]
                    for r in run["results"]:
                        del r["by_q"],r["all_by_q"]
                    run.update(factor=factor)
                    obs.append(run)
            dt=time.perf_counter()-start
            print(tag,"total",dt,flush=True)
            rows.append(dict(score=tag,elapsed=dt,tracks=obs))
        cases.append(dict(key=key,grid=vars(g),mesh=a.grid,fine=a.fine,steps=a.file,
                          edge=bound[1],normal=normal,G=field.G,eta=eta,rows=rows))
    path.write_text(json.dumps(cases,indent=1,allow_nan=False)+"\n")
    print("DONE",path.name,"calculations",sum(len(r["tracks"]) for c in cases for r in c["rows"]))


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
