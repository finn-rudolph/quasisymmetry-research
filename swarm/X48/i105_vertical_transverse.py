# Last updated 2026-11-27 09:44 by X48
"""Order-one exclusion test for the simple vertical residue graph."""
import argparse
import pickle
from itertools import combinations

from qslib import msolve
from i105_exact import P, SCRATCH, Laurent, data, g_coefficient, unit_eliminate
from i105_geometry import primitive, shape
from i105_order2 import source_to_mod
from i105_vertical_exact import Quadratic, VERTICAL_FREE


def determinant(rows, ring):
    if not rows:
        return ring.one
    return ring.norm(sum(((-1)**j * a * determinant([b[:j]+b[j+1:] for b in rows[1:]], ring)
                               for j,a in enumerate(rows[0]) if a), ring.zero))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("h",type=int,choices=[20612,44909])
    ap.add_argument("--solve", action="store_true")
    ap.add_argument("--timeout",type=int,default=100)
    args = ap.parse_args()
    free = VERTICAL_FREE[1]
    ring = Laurent(free, P)
    src, _, polys, _, _, _ = data()
    with (SCRATCH/"i105_v_q1_P5.pkl").open("rb") as inp:
        ns, graph = pickle.load(inp)
    assert 4*args.h*args.h%P == P-1
    qr = Quadratic(ns[:-1])
    image = [ring.ctx.constant(args.h) if n=="ph" else ring.v.get(n,ring.zero) for n in ns]
    def load_value(d):
        return ring.norm(source_to_mod(qr.ctx.from_dict(d), qr.ctx, ring).compose(*image))
    values = dict(zip(ns, map(load_value,graph)))
    values["pg"] = ring.zero
    source_names = list(src.names())
    args_ = [values[n] for n in source_names]
    active = [n for n in source_names if n not in (*free,"ps","pg")]
    columns = [source_names.index(n) for n in active]
    matrix = []
    for f in polys:
        s0 = source_to_mod(g_coefficient(f,0,src),src,ring)
        s1 = source_to_mod(g_coefficient(f,1,src),src,ring)
        assert not ring.evaluate(s0, args_)
        matrix.append([ring.evaluate(s0.derivative(i),args_) for i in columns]+[ring.evaluate(s1,args_)])
    pivots, left, cols = unit_eliminate(matrix, list(range(len(polys))), active+["g"], ring)
    if not cols:
        print("all 28 augmented columns have Laurent-unit pivots",flush=True)
        return
    print("residual matrix shape",len(left),len(cols),flush=True)
    if not args.solve:
        return
    minors = [primitive(determinant([[matrix[i][j] for j in cols] for i in ii],ring),ring)
              for ii in combinations(left,len(cols))]
    minors = [m for m in minors if m]
    print("nonzero maximal minors",len(minors),"smallest",[shape(f) for f in sorted(minors,key=len)[:4]],
          flush=True)
    vars_ = [*free, "ps"]
    path = SCRATCH/f"i105_vertical1_rank_{args.h}.ms"
    w = msolve.write_input(path,minors,P,vars_,guards=[ring.v["ps"]],guard_weight=1)
    print("input sha256",w.sha256,flush=True)
    r = msolve.run_msolve(path,timeout=args.timeout,threads=4,mode="g1",linalg=2)
    print(r.summary(),flush=True)
    if not r.answer.ok:
        raise SystemExit(3)
    print("vdim",r.answer.vdim(),flush=True)


if __name__=="__main__":
    main()
