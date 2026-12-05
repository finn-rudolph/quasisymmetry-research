"""Characteristic-zero unit and optional direct rational Bezout check."""
import argparse
from pathlib import Path
from qslib.singular import from_msolve_input,run,emit


def check(path,timeout,lift,method,rss):
    declarations="\n".join(from_msolve_input(path,ring_name="poleRing"))
    body=declarations+f'\noption(redSB); ideal G={method}(I);\n'+emit("basis","G")
    if lift:
        body+='\nif(size(G)==1 && G[1]==1){matrix T=lift(I,ideal(1)); matrix Z=matrix(I)*T;\n'+emit("product","Z[1,1]")+'\n}\n'
    rt=run(body,timeout=timeout,max_rss_gb=rss)
    print(rt.summary(),flush=True)
    if not rt.ok:raise SystemExit(3)
    print("basis",rt.value("basis")[:300],flush=True)
    if rt.value("basis")=="1":
        if lift:assert rt.value("product")=="1"
        print("RATIONAL_UNIT"+("_PRODUCT_ONE" if lift else ""),flush=True)
    else:
        print("NONUNIT_EXACT_BASIS",flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("file",type=Path);p.add_argument("--timeout",type=int,default=90);p.add_argument("--lift",action="store_true")
    p.add_argument("--method",choices=["std","slimgb"],default="std")
    p.add_argument("--rss",type=float,default=3.5)
    o=p.parse_args()
    check(o.file,o.timeout,o.lift,o.method,o.rss)
