"""Winding controls and cross-checks for the paired numerical experiment."""
import json
import sys
import traceback

import trace as tr
import numpy as np


def main():
    fields = json.loads((tr.HERE/"pilot.json").read_text())
    print("Edge comparison at identical M13 rho with matching archived spectrum")
    for d in fields:
        case = d["case"]
        name, rho, _, meta = tr.CASES[case]
        with open(tr.INPUT/(meta+".jsonl")) as doc:
            m = json.loads(next(doc))
        if not m["file"].endswith("/"+name+".npz"):
            continue
        samples = [j for j in m["rows"] if abs(j["rho"]-rho)<1e-12]
        if not samples:
            continue
        j = samples[0]
        e = next(r["fine"] for r in d["data"] if r["x"]==1.)
        ns = np.array([tuple(map(int,k.split(","))) for k in j["cos"]])
        old = np.sqrt(sum(c*c for key in ("cos","sin") for k,c in j[key].items()
                          for u,v in [tuple(map(int,k.split(",")))]
                          if abs(u)<=8 and abs(v)<=5 and v!=m["nhel"]*u))
        print(case, meta, "archived box", np.max(abs(ns), axis=0), "rho", rho,
              "iota change %.4g lowB rel change %.4g" %
              (e["iota"]-j["iota"], e["lowB"]/old-1))
    print("Tails as fractions of E^2 and non-target cosine b energy at maximal E^2 tail")
    for d in fields:
        pairs = [(r["x"], 1-(f["lowU"]/f["E"])**2,
                  1-(f["lowB"]/f["rmsB"])**2) for r in d["data"] if r["x"]<=1
                 for f in [r["fine"]]]
        print("%s x=%.6f E(8,12) %.6g b(8,5) %.6g" %
              (d["case"],*max(pairs,key=lambda pair:pair[1])))
    print("Winding checks fine, three radii. Control N=P for QA or 0 for QH")
    print("case       x   H1    minloop   wind   E      bound     control E")
    lib = tr.library()
    result = []
    for d in fields:
        case = d["case"]
        by_grid = []
        for fine in [False,True]:
            field = tr.Field(case,lib,fine)
            if field.digest!=d["sha256"]:
                raise ValueError("Input changed")
            ref = field.solve(launch=field.edge)
            line = []
            for x in [.12,.5,1.]:
                params = ref if x==1. else field.solve(flux=x*x*ref[1],prev=ref)
                row = field.analyze(*params,winding=True)
                del row["vector"]
                row["x"] = x
                if row["min_loop"]<=0 or abs(row["winding"]+field.helicity)>1e-8:
                    raise ValueError(f"{case} unresolved or unexpected winding")
                row["bound"] = .5*field.nfp*row["H1"]
                if fine:
                    print(f'{case:6} {x:5.2f} {row["H1"]:.5g} {row["min_loop"]:.5g} '
                          f'{row["winding"]:4.1f} {row["E"]:.4g} {row["bound"]:.4g} '
                          f'{row["second_E"]:.4g}',flush=True)
                line.append(row)
            by_grid.append(line)
        result.append(dict(case=case,base=by_grid[0],fine=by_grid[1]))
    pair = [(b,f) for data in result for b,f in zip(data["base"],data["fine"],strict=True)]
    for k in ["H1","min_loop","second_E","E"]:
        print(k,"max relative change",max(abs(b[k]/f[k]-1.) for b,f in pair))
    print("Largest matched ratio E/(P H1/2)", max(f["E"]/f["bound"] for _,f in pair))
    print("Range of control ratios E/(P H1/2)",
          min(f["second_E"]/f["bound"] for _,f in pair),
          max(f["second_E"]/f["bound"] for _,f in pair))
    (tr.HERE/"winding.json").write_text(json.dumps(result,indent=1,allow_nan=False)+"\n")
    print("DONE",len(pair),"paired samples")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

