"""Compare the conservative usable pitch interval on the M182 input spectra."""
from __future__ import annotations
import argparse
import importlib.util
import json
from pathlib import Path
import sys
import time
import traceback

import numpy as np
from well_band import search
from well_count import run,from_real


HERE=Path(__file__).resolve().parent


def read_data():
    sys.dont_write_bytecode=True
    spec=importlib.util.spec_from_file_location("survey_inputs",HERE.parent/"M182"/"data.py")
    data=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(data)
    return data


def compare(cases):
    for key in sorted(set(r["config"] for r in cases)):
        sub=[r for r in cases if r["config"]==key]
        good=[r["band"] for r in sub if r["band"]["status"]=="bracket"]
        eligible=[r for r in good if r["inside"][0]<.15 and r["inside"][1]>.85]
        print(key,"bracket",len(good),"of",len(sub),"full test band",len(eligible))
        if len(good)==len(sub):
            for label in ("outside","inside"):
                a=max(r[label][0] for r in good)
                b=min(r[label][1] for r in good)
                print(label,"common",a,b,"width",b-a)
    print("time in searches",sum(r["seconds"] for r in cases),"max search",
          max(r["seconds"] for r in cases),"median",np.median([r["seconds"] for r in cases]))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--hsx",action="store_true")
    p.add_argument("--fine",action="store_true")
    p.add_argument("--out",default="band_survey.json")
    args=p.parse_args()
    path=HERE/args.out
    if path.parent!=HERE or path.suffix!=".json":
        raise ValueError("Lane JSON only")
    if args.fine and not args.hsx:
        raise ValueError("Extra spectral refinement intended only for HSX")
    data=read_data()
    ref=json.loads((HERE/"well_survey.json").read_text())
    cases=[]
    names=["HSX"] if args.hsx else sorted(set(r["config"] for r in ref))
    nt,nu,tol=(1024,512,5.e-5) if args.fine else (512,256,2.e-4)
    for name in names:
        subset=[r for r in ref if r["config"]==name]
        print("configuration",name,nt,nu,tol,flush=True)
        extra=dict(mboz=56,nboz=32) if args.fine else {}
        surfaces=data.surfaces(name,[r["s"] for r in subset],**extra)
        for r,s in zip(subset,surfaces,strict=True):
            if abs(s["s"]-r["s"])>1.e-10:
                raise ValueError("Input radius")
            begin=time.perf_counter()
            result=search(from_real(s["rows"]),s["iota"],s["N"],s["nfp"],tol=tol,nt=nt,nu=nu)
            dt=time.perf_counter()-begin
            report="unresolved"
            check=None
            if result["status"]=="bracket":
                a,b=result["inside"]
                c,d=result["outside"]
                if not (0<=c<=a<.5<b<=d<=1 and max(a-c,d-b)<=tol):
                    raise ValueError("Inconsistent bracket")
                report=f"inner ({a:.7f},{b:.7f}) outer ({c:.7f},{d:.7f})"
                if not args.fine:
                    status=r["tests"][-1]["status"]
                    if ((status=="simple" and (c>.15 or d<.85)) or
                        (status=="failure" and a<.15 and b>.85)):
                        raise ValueError("Contradiction of the design-band check")
                if name=="HSX" and b-a>.02:
                    # Uncorrelated original rectangle test on a slightly shrunken band.
                    trial=dict(modes=s["rows"],N=s["N"],iota=s["iota"],nfp=s["nfp"],
                               band=[a+.01,b-.01])
                    check=run(trial,1024,512)
                    if check["status"]=="failure":
                        raise ValueError("Failure inside the asserted interval")
            elif result["status"].startswith("blocked"):
                report="no regular centered interval containing q=0.5"
            print(name,s["s"],result["status"],report,"depth",len(result["history"]),
                  "check",None if check is None else check["status"],"s",dt,flush=True)
            cases.append(dict(config=name,s=s["s"],band=result,seconds=dt,
                              fine=args.fine,extra=check))
    compare(cases)
    path.write_text(json.dumps(cases,indent=1,allow_nan=False)+"\n")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

