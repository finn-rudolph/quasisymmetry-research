"""Post hoc comparison with the public inputs and direct flags of M182."""
from __future__ import annotations
import collections
import importlib.util
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np

from well_count import run


HERE=Path(__file__).resolve().parent
OTHER=HERE.parent/"M182"


def main():
    sys.dont_write_bytecode=True
    spec=importlib.util.spec_from_file_location("survey_inputs",OTHER/"data.py")
    data=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(data)
    ref=json.loads((OTHER/"survey.json").read_text())
    rows=[]
    meshes=[(512,256),(1024,512)]
    for name in sorted({r["config"] for r in ref}):
        f=data.CONFIGS[name][0]
        print(name,f,"sha256",data.sha256(data.PUB/f),flush=True)
        subset=[r for r in ref if r["config"]==name]
        surfaces=data.surfaces(name,[r["s"] for r in subset])
        for r,surf in zip(subset,surfaces,strict=True):
            if abs(surf["s"]-r["s"])>1.e-10 or surf["N"]!=r["N"] or abs(surf["iota"]-r["iota"])>1.e-9:
                raise ValueError("Reference mismatch")
            B00=next(v for m,n,v,b in surf["rows"] if (m,n)==(0,0))
            d=dict(modes=surf["rows"],iota=surf["iota"],N=surf["N"],nfp=surf["nfp"])
            start=time.perf_counter()
            tests=[run(d,*args) for args in meshes]
            dt=time.perf_counter()-start
            base=r["base"]
            if max(abs(tests[0][k]/B00-base[y]) for k,y in
                   [("minimum","bmin_s"),("maximum","bmax_s")])>1.e-8:
                raise ValueError("Check projected band")
            def fraction(v):
                return v["pieces"][1]["nonsimple"]/(v["grid"][0]*v["grid"][1])
            old=[fraction(r[grid]) for grid in ("base","refined")]
            chi=r["qs"]["E"]/abs(r["w"])/(base["bmax_s"]-base["bmin_s"])
            lab="failure" if max(old)>0 else "simple"
            print(name,f"s={r['s']:.5f}",lab,old,"chi",round(chi,6),*(t["status"] for t in tests),
                  "fine count",tests[1]["count"],"bounds",tests[1]["lower"],tests[1]["upper"],
                  "margin",tests[1]["cut_margin"],"seconds",round(dt,5),flush=True)
            rows.append(dict(config=name,s=r["s"],B00=B00,old=old,ref=lab,chi=chi,
                             tests=tests,seconds=dt))
    print("cases",len(rows),"median combined seconds",np.median([r["seconds"] for r in rows]))
    for j,grid in enumerate(meshes):
        print(grid,collections.Counter((r["ref"],r["tests"][j]["status"]) for r in rows))
        print("with cut penalty",sum(r["tests"][j]["end"]>0 for r in rows))
    print("max change in count",max(abs(r["tests"][0]["count"]-r["tests"][1]["count"]) for r in rows))
    print("max change relative to fine for positive counts",
          max(abs(r["tests"][0]["count"]/r["tests"][1]["count"]-1)
              for r in rows if r["tests"][1]["count"]>0))
    (HERE/"well_survey.json").write_text(json.dumps(rows,indent=1,allow_nan=False)+"\n")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

