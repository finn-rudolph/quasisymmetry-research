# Last updated 2026-11-27 10:30 by X48
"""All normal maximal minors on the h-transverse d=3/8 graph."""
import argparse
import pickle
from itertools import combinations

from qslib import msolve
from i105_exact import SCRATCH,Laurent,P,unit_eliminate
from i105_vertical_exact import VERTICAL_FREE
from i105_v3_tangent import setup
from i105_vertical_transverse import determinant
from i105_order2 import source_to_mod
from i105_geometry import primitive,shape


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("h",type=int,choices=[20612,44909])
    ap.add_argument("--solve",action="store_true")
    args=ap.parse_args()
    exact,_,_,_,normal,jac=setup()
    free=VERTICAL_FREE[3]
    ring=Laurent(free,P)
    images=[ring.ctx.constant(args.h) if n=="ph" else ring.v[n] for n in exact.names]
    def red(f):
        return ring.norm(source_to_mod(f,exact.ctx,ring).compose(*images))
    with (SCRATCH/"v3_tangent.pkl").open("rb") as inp:
        _,_,_,d,v=pickle.load(inp)
    delta=red(exact.ctx.from_dict(d))
    nums=[red(exact.ctx.from_dict(f)) for f in v]
    print("first numerators divisible by Delta", [a for a,f in zip(normal,nums) if not ring.divide(f,delta)[1]],flush=True)
    C=[[red(f) for f in row[:-1]] for row in jac]
    pivots,active,cols=unit_eliminate(C,list(range(len(C))),normal,ring)
    ps=[]
    g=None
    for ids in combinations(active,len(cols)):
        f=primitive(determinant([[C[i][j] for j in cols] for i in ids],ring),ring)
        if f:
            g=f if g is None else g.gcd(f)
            ps.append(f)
    print("normal minor gcd",[(shape(f),e) for f,e in g.factor()[1]],"minor count",len(ps),flush=True)
    if args.solve:
        h=ring.v["ps"]
        path=SCRATCH/f"i105_v3_rank_{args.h}.ms"
        w=msolve.write_input(path,ps,P,[*free,"ps"],guards=[h])
        print("input",w.sha256,flush=True)
        out=msolve.run_msolve(path,timeout=100,threads=4,mode="g1",linalg=2)
        print(out.summary(),flush=True)
        if not out.answer.ok:
            raise SystemExit(3)
        print("vdim",out.answer.vdim(),flush=True)


if __name__=="__main__":
    main()
