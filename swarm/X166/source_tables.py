"""Small reproducibility record of the harmonic fields used as inputs.

The M13 NPZ optimizer archives are not required in a clean checkout. Keep
only the numeric source locations, weights and circulation for the fields
used here. Every name and original archive hash is recorded in pilot.json.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import traceback

if __name__=="__main__":
    os.environ["OPENBLAS_NUM_THREADS"]="1"
    os.environ["MKL_NUM_THREADS"]="1"

import numpy as np


HERE=Path(__file__).resolve().parent
TABLE=HERE/"source_tables.json"


def digest(y,c,G):
    h=hashlib.sha256()
    for a in [y,c,G]:
        h.update(np.ascontiguousarray(a,dtype="<f8").tobytes())
    return h.hexdigest()


def original(path):
    with np.load(path) as f:
        y,c,G=f["ys"],f["c"],float(f["G"])
    return y,c,G,hashlib.sha256(path.read_bytes()).hexdigest()


def recorded(name):
    table=json.loads(TABLE.read_text())
    d=table["fields"][name]
    y=np.asarray(table["locations"][d["geometry"]],float)
    c=np.asarray(d["weights"],float)
    G=float(d["G"])
    if y.shape!=(len(c),3) or c.ndim!=1 or digest(y,c,G)!=d["payload_sha256"]:
        raise ValueError("Source table integrity check failed")
    # Last return value is the archive ID in pilot.json, not the digest
    # of this JSON representation. The payload hash verifies this encoding.
    return y,c,G,d["archive_sha256"]


def source(path,use_table=False):
    if use_table or not path.is_file():
        return recorded(path.stem)
    return original(path)


def capture(cases,folder,pilot):
    table={"locations":{},"fields":{}}
    for key,(name,_,P,_) in cases.items():
        y,c,G,file_id=original(folder/(name+".npz"))
        if file_id!=pilot[key] or y.dtype!=np.float64 or c.dtype!=np.float64:
            raise ValueError("Source archive does not match the pilot")
        geom=f"P{P}"
        geom_data=table["locations"].setdefault(geom,y.tolist())
        if np.asarray(geom_data,dtype="<f8").tobytes()!=y.astype("<f8").tobytes():
            raise ValueError("Locations not common to path")
        table["fields"][name]=dict(geometry=geom,G=G,weights=c.tolist(),
                                   archive_sha256=file_id,payload_sha256=digest(y,c,G))
    TABLE.write_text(json.dumps(table,indent=1,allow_nan=False)+"\n")


def main():
    import trace as tr
    p=argparse.ArgumentParser()
    p.add_argument("--capture",action="store_true")
    args=p.parse_args()
    pilot={d["case"]:d["sha256"] for d in json.loads((HERE/"pilot.json").read_text())}
    if args.capture:
        capture(tr.CASES,tr.INPUT,pilot)
    lib=tr.library()
    for key,(name,_,P,_) in tr.CASES.items():
        y,c,G,file_id=recorded(name)
        if file_id!=pilot[key]:
            raise ValueError("Pilot ID mismatch")
        path=tr.INPUT/(name+".npz")
        f=tr.Field(key,lib,tables=True)
        if path.is_file():
            ref=original(path)
            if digest(y,c,G)!=digest(*ref[:3]) or ref[3]!=file_id:
                raise ValueError("Round trip not lossless")
            g=tr.Field(key,lib)
            if not (np.array_equal(f.weight,g.weight) and np.array_equal(f.src,g.src)
                    and f.iota==g.iota and f.axis==g.axis):
                raise ValueError("Expanded fields differ")
        record=next(row for row in json.loads((HERE/"pilot.json").read_text()) if row["case"]==key)
        edge=next(v["base"] for v in record["data"] if v["x"]==1.)
        ring=f.solve(launch=f.edge)
        E=f.analyze(*ring)["E"]
        rel=abs(E/edge["E"]-1.)
        if rel>1.e-4 or abs(ring[1]/edge["psi"]-1)>1.e-8:
            raise ValueError("Pilot control mismatch")
        print(key,"P",P,len(c),"source entries",digest(y,c,G),
              "original comparison",path.is_file(),"base edge E relative difference",rel)
    print("DONE",len(pilot),"fields, table bytes",TABLE.stat().st_size)


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
