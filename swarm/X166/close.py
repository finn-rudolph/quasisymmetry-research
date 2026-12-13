"""Additional resolution study of the narrowest transfer margin, see transfer.md."""
from __future__ import annotations
import json
import sys
import time
import traceback
import trace as tr
import numpy as np
from orbit import GRIDS,library,proposal,sample,radial_data,Spline
from design_input import initial

LAUNCH=.65
KEY="QH0"
GRIDS_USED=((16,96,.143),(24,192,.378),(32,384,.071))


def main():
    g=GRIDS["check"]
    lib=tr.library()
    solver=library(g.nr)
    field,bound=initial(KEY,lib,True)
    ref=sample(field,bound)
    norm=ref.B00
    eta=.02*abs(ref.w)/np.sqrt(ref.depth)
    rows={}
    print("grid",g,"launch",LAUNCH,"B scale",norm,"eta",eta,flush=True)
    for tag in ("joint","range"):
        start=time.perf_counter()
        f,outer,central=proposal(KEY,tag,field,bound,"all_restored")
        model=Spline(solver,g,central,norm,radial_data(f,outer,central,g,norm))
        print(tag,"setup",time.perf_counter()-start,flush=True)
        experiments=[]
        for nl,nq,shift in GRIDS_USED:
            d=model.track(eta,8,nl,nq,shift=shift,launch=LAUNCH)
            d["results"]=d["results"][-1]
            experiments.append(d)
        rows[tag]=experiments
    print("columns labels, pitches, all-tip and max RMS ratios to joint")
    for a,b in zip(rows["joint"],rows["range"],strict=True):
        print(a["nline"],a["npitch"],*(b["results"][k]/a["results"][k] for k in ("all_tip","tip")))
    (tr.HERE/"close.json").write_text(json.dumps(dict(grid=vars(g),key=KEY,rows=rows),
                                                indent=1,allow_nan=False)+"\n")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
