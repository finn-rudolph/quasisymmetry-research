# Last updated 2026-11-27 09:56 by X48
"""Second-order h-transverse compatibility at the d=3/8 vertical graph."""
import argparse
import pickle
from itertools import combinations

from flint import nmod_mat
from qslib import msolve
from i105_exact import P, SCRATCH, Laurent
from i105_v3_tangent import setup
from i105_vertical_exact import VERTICAL_FREE
from i105_vertical_transverse import determinant
from i105_order2 import evaluate_series, row_operations, save, source_to_mod
from i105_geometry import primitive, shape
from i105_cover import singular_control


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("h", type=int, choices=[20612,44909])
    ap.add_argument("--solve", action="store_true")
    ap.add_argument("--sample", action="store_true")
    ap.add_argument("--normalized", action="store_true")
    ap.add_argument("--singular-at", type=int)
    ap.add_argument("--timeout", type=int, default=100)
    args = ap.parse_args()
    exact, names, polys, centre, normal, jac = setup()
    free = VERTICAL_FREE[3]
    ring = Laurent(free,P)
    image = [ring.ctx.constant(args.h) if n == "ph" else ring.v[n] for n in exact.names]
    def red(f):
        return ring.norm(source_to_mod(f,exact.ctx,ring).compose(*image))
    with (SCRATCH/"v3_tangent.pkl").open("rb") as inp:
        nn, pivots, ii, d, vec = pickle.load(inp)
    assert normal == nn
    delta = red(exact.ctx.from_dict(d))
    if args.normalized:
        with (SCRATCH/"v3_normalized.pkl").open("rb") as inp:
            nn,vec=pickle.load(inp)
        assert normal==nn
    nums = {n:red(exact.ctx.from_dict(v)) for n,v in zip(normal,vec)}
    nums["ph"] = ring.one if args.normalized else delta
    centre = list(map(red,centre))
    tangent = [nums.get(n,ring.zero) for n in names]
    matrix = [[red(f) for f in row[:-1]] for row in jac]
    ref = [row.copy() for row in matrix]
    active = [i for i in range(len(matrix)) if i not in {i for i,j in pivots}]
    cols = [j for j in range(len(normal)) if j not in {j for i,j in pivots}]
    for i,j in pivots:
        q = ring.inv(ref[i][j])
        ref[i] = [ring.norm(q*f) for f in ref[i]]
        for k in active+list(set(i0 for i0,j0 in pivots)-{i}):
            z = ref[k][j]
            if z:
                ref[k] = [ring.norm(f-z*g) for f,g in zip(ref[k],ref[i])]
    assert determinant([[ref[i][j] for j in cols] for i in ii],ring) == delta
    print("minor factors", [(shape(f),m) for f,m in primitive(delta,ring).factor()[1]],flush=True)

    if args.sample:
        def ev(f,images):
            v=f.compose(*images)
            return int(v.coefficient(0)) if v else 0
        for s,a,b,c in [(3,4,5,6),(7,0,0,0),(11,3,1,7),(2,7,8,19)]:
            images=[ring.ctx.constant(v) for v in [0,s,0,pow(s,-1,P),a,b,c]]
            if not ev(delta,images):
                print("sample pivot zero",s,a,b,c,flush=True)
                continue
            x0 = [ring.ctx.constant(ev(f,images)) for f in centre]
            x1 = [ring.ctx.constant(ev(f,images)) for f in tangent]
            co = [evaluate_series(f,ring,x0,x1,2) for f in polys]
            assert not any(a or b for a,b,c in co)
            M = [[ev(f,images) for f in row] for row in matrix]
            A = [row+[int(q.coefficient(0)) if q else 0] for row,(_,_,q) in zip(M,co)]
            print("sample s, free",s,a,b,c,"rank C, augmented",
                  nmod_mat(M,P).rank(),nmod_mat(A,P).rank(),flush=True)
        return

    # T is the last unit pivot. Its second-order coefficient cannot affect any residual.
    tcol = normal.index("T")
    assert pivots[-1] == (32,tcol) and all(bool(r[tcol]) == (i==32) for i,r in enumerate(matrix))
    q = []
    for i,f in enumerate(polys):
        if i == 32:
            q.append(ring.zero)
            continue
        a,b,c = evaluate_series(f,ring,centre,tangent,2)
        assert not a and not b
        q.append(c)
        print("row",i,"second-order terms",len(c),flush=True)
    q = row_operations(q,matrix,pivots,ring)
    rows = {}
    inds=[i for i in active if q[i] or any(ref[i][j] for j in cols)]
    rowsets=combinations(inds,5) if args.normalized else [(*ii,i) for i in inds if i not in ii]
    cache={}

    def minor(ids):
        sign=(-1)**sum(a>b for j,a in enumerate(ids) for b in ids[j+1:])
        key=tuple(sorted(ids))
        if key not in cache:
            cache[key]=determinant([[ref[i][j] for j in cols] for i in key],ring)
        return sign*cache[key]

    for ids in rowsets:
        f=ring.norm(sum(((-1)**j*q[i]*minor(ids[:j]+ids[j+1:]) for j,i in enumerate(ids)
                         if q[i]),ring.zero))
        if f:
            rows[ids] = primitive(f,ring)
    print("second-order projected count",len(rows),
          "first",[(i,shape(f)) for i,f in list(rows.items())[:8]],flush=True)
    tag=f"i105_v3_{args.h}_order2"+("_norm" if args.normalized else "")
    save(f"{tag}.pkl",rows,ring)
    if not (args.solve or args.singular_at):
        return
    factors = [] if args.normalized else [a for a,_ in primitive(delta,ring).factor()[1]]
    fs=[]
    for f in rows.values():
        for a in factors:
            while True:
                top,rem=divmod(f,a)
                if rem:
                    break
                f=top
        fs.append(f)
    path = SCRATCH/f"{tag}.ms"
    if args.singular_at:
        assert args.normalized
        rr=list(ring.ctx.gens())
        rr[1]=ring.ctx.constant(args.singular_at)
        singular_control(path,ring.ctx,[f.compose(*rr) for f in fs],ring.one,list(free))
        return
    w = msolve.write_input(path,fs,P,[*free,"ps"],guards=[ring.v["ps"],*factors],guard_weight=4)
    print("input sha256",w.sha256,flush=True)
    r=msolve.run_msolve(path,timeout=args.timeout,threads=4,mode="g1",linalg=2)
    print(r.summary(),flush=True)
    if not r.answer.ok:
        raise SystemExit(3)
    print("vdim",r.answer.vdim(),flush=True)


if __name__=="__main__":
    main()
