"""Test a proposed rational multiplier on e=0, optionally at a small specialization."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys

LANE=Path(__file__).resolve().parent
TABLES=[
    ("full7","1241708142652340bfee61fc4c2c4976fdc581ed1b6d7226ef28f6f83ddd4684",
     "full_jets",[7,"--tag","full7"]),
    ("fullg7","d65280132786c85d265dc6238d8cb6fc908e447e040e92ad790cbd99bc75e02f",
     "full_elim",[7,"--ix","--disc","--set","c21=0","--tag","fullg"]),
    ("fullscalar","725d45bc7e06a16a80b2c10d57fefa0ba67bfb964646293e14e795c4db608894",
     "full_scalar",["fullg7"])]


def verify(out,small,threads):
    data=out/"data"
    data.mkdir(parents=True,exist_ok=True)
    os.environ["X87_POLE_SCRATCH"]=str(data)
    for name,digest,script,args in TABLES:
        target=data/(name+".json")
        if not target.exists() or sha256(target.read_bytes()).hexdigest()!=digest:
            cache=LANE/"scratch"/(name+".json")
            if cache.exists() and sha256(cache.read_bytes()).hexdigest()==digest:
                target.write_bytes(cache.read_bytes())
            else:
                with (out/(script+".txt")).open("w") as log:
                    op=subprocess.run([sys.executable,str(LANE/(script+".py")),*map(str,args)],
                                      cwd=LANE.parent.parent,stdout=log,stderr=subprocess.STDOUT)
                if op.returncode:raise RuntimeError(f"{script} exited {op.returncode}")
        assert sha256(target.read_bytes()).hexdigest()==digest
        print("input",name,digest,flush=True)
    from flint import ctx as flint_config,fmpq_mpoly_ctx,Ordering
    from generic_projection import projected_forms
    from macaulay_pole import homogeneous,linear_check
    flint_config.threads=threads
    ring,forms=homogeneous(projected_forms(6,True))
    g=dict(zip(ring.names(),ring.gens()))
    u,h=g["u"],g["ht"]
    target=(12*u**2+u*h+11*h**2)**2*h**27
    if small:
        dest=fmpq_mpoly_ctx.get(["d","ht"],Ordering.degrevlex)
        d,h=dest.gens()
        images=[{"d":d,"u":2*h,"y":3*h,"ht":h}[s] for s in ring.names()]
        forms={k:q for k,p in forms.items() if (q:=p.compose(*images))}
        ring,target=dest,target.compose(*images)
        assert target==61**2*h**31
    linear_check(ring,forms,target)
    if small:
        print("SMALL_SPECIALIZATION_PRODUCT_VERIFIED", flush=True)
    else:
        print("GENERIC_ZERO_FLUX_PIVOT_PRODUCT_VERIFIED", flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("output",type=Path)
    ap.add_argument("--small",action="store_true")
    ap.add_argument("--threads",type=int,default=4)
    op=ap.parse_args()
    verify(op.output.resolve(),op.small,op.threads)
