# Last updated 2026-11-27 09:44 by X48
"""Test compatibility of the second-order term in the adapted normal system."""
import argparse
from itertools import combinations

from flint import nmod_mat
from qslib import msolve

from i105_exact import BASE, FREE, Laurent, P, SCRATCH, det3
from i105_order2 import load_normal, normalized_direction
from i105_geometry import primitive, read_polys, shape
from i105_cover import singular_control


def get_system(ring, at):
    _, _, normal, allrows, _, active, cols, _, _, _ = load_normal(ring)
    reduced = read_polys("i105_order2_wide.pkl", ring)
    den, nums = normalized_direction()
    x = [ring.reduce(f) for f in [*(nums[j] for j in cols), den]]
    images = list(ring.ctx.gens())
    if at:
        h, s = at
        images[:4] = [ring.ctx.constant(a) for a in [h, s, pow(h, -1, P), pow(s, -1, P)]]
    c = [[*(allrows[i][j].compose(*images) for j in cols), -allrows[i][-1].compose(*images)]
         for i in active]
    q = [reduced[i].compose(*images) for i in active]
    x = [n.compose(*images) for n in x]
    assert not any(ring.norm(sum((a*b for a,b in zip(row, x)), ring.zero)) for row in c)
    return c, q, x, [*(normal[j] for j in cols), "g"]


def sample(ring, c, q, x):
    # On each sampled point solve the rank divisor for the highest free coordinate.
    names = ring.names
    assert len(names) == 7
    d = x[-1]
    j = names.index("e6_4")
    for a,b in [(0,0),(1,1),(2,2),(3,5),(6,2),(2238,467)]:
        vals = [ring.ctx.constant(t) for t in [0,0,0,0,a,b,0]]
        def ev(f):
            value = f.compose(*vals)
            return int(value.coefficient(0)) if value else 0

        num = ev(d)
        den = ev(d.derivative(j))
        if not den:
            continue
        v = -num*pow(den, -1, P)%P
        vals[j] = ring.ctx.constant(v)
        assert not ev(d)
        v1 = [[ev(f) for f in row] for row in c]
        v2 = [row + [ev(e)] for row,e in zip(v1,q)]
        print("R=0 sample", a,b,v, "rank C, augmented", nmod_mat(v1,P).rank(), nmod_mat(v2,P).rank(),
              "direction", [ev(e) for e in x], flush=True)


def project(c, q, x, chart, ring):
    """Give compatibility on a tangent chart by the maximal minors."""
    cols = [j for j in range(len(x)) if j != chart]
    if not x[chart]:
        return []
    m = [[*(row[j] for j in cols), z] for row,z in zip(c,q)]
    inds = [i for i, row in enumerate(m) if any(row)]
    # Expand each determinant in the column of second-order residuals.
    minors = {ii: det3([[m[i][j] for j in range(3)] for i in ii], ring)
              for ii in combinations(inds,3)}
    result = []
    for ids in combinations(inds,4):
        f = ring.norm(sum(((-1)**(k+1)*m[i][-1]*minors[ids[:k]+ids[k+1:]]
                           for k,i in enumerate(ids) if m[i][-1]), ring.zero))
        if f:
            result.append(primitive(f, ring))
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--at", nargs=2, type=int)
    ap.add_argument("--samples", action="store_true")
    ap.add_argument("--chart", choices=["0","1","2","3"], default="3")
    ap.add_argument("--divisor", action="store_true")
    ap.add_argument("--singular", action="store_true")
    ap.add_argument("--timeout", type=int, default=100)
    ap.add_argument("--generate", action="store_true")
    ap.add_argument("--guard-weight", type=int, default=4)
    ap.add_argument("--jet-weight", type=int, default=1)
    ap.add_argument("--correction-weight", type=int, default=1)
    args = ap.parse_args()

    ring = Laurent(FREE, P)
    c,q,x,names = get_system(ring, args.at)
    if args.samples:
        assert args.at
        sample(ring, c,q,x)
        return
    chart = int(args.chart)
    tag = "_".join(map(str, args.at or ["plane"]))
    path = SCRATCH / (f"i105_adapted_{tag}_{chart}_{int(args.divisor)}"
                      f"_x{args.jet_weight}_y{args.correction_weight}_g{args.guard_weight}.ms")
    vars_ = list(FREE) if args.at else [*FREE,*BASE]
    guard = primitive(x[chart], ring)
    if not args.at:
        guard *= ring.v["ph"] * ring.v["ps"]
    if args.at:
        fs = project(c, q, x, chart, ring)
    else:
        # On the parameter plane keep the four-column compatibility system.
        # Fix the correction to the selected tangent coordinate at zero.
        wide = Laurent((*FREE, "y0", "y1", "y2"), P)
        dst = wide.ctx
        images = [wide.v[n] for n in ring.names]
        cols = [j for j in range(len(x)) if j != chart]
        correction = [wide.v[f"y{k}"] for k in range(3)]
        fs = [primitive(wide.norm(z.compose(*images) + sum(
              (row[j].compose(*images)*y for j,y in zip(cols, correction) if row[j]),
                wide.zero)), wide) for row,z in zip(c,q)]
        guard = guard.compose(*images)
        x = [p.compose(*images) for p in x]
        ring = wide
        vars_ = [*(f"y{k}" for k in range(3)), *vars_]
    if args.divisor:
        fs.append(primitive(x[-1], ring))
    if not fs:
        print("all second-order minors identically zero on this chart", flush=True)
        return
    print("adapted chart variable", names[chart], "equations", len(fs), "guard", shape(guard), flush=True)
    if args.singular:
        singular_control(path, ring.ctx, fs, guard, vars_)
        return
    images = [v**(args.jet_weight if n in FREE else args.correction_weight if n in {"y0","y1","y2"} else 1)
              for n,v in ring.v.items()]
    fs = [f.compose(*images) for f in fs]
    guard = guard.compose(*images)
    w = msolve.write_input(path, fs, P, vars_, guards=[guard], guard_weight=args.guard_weight)
    print("input", w.sha256, flush=True)
    if args.generate:
        return
    r = msolve.run_msolve(path, timeout=args.timeout, linalg=2, threads=4, mode="g1")
    print(r.summary(), flush=True)
    if not r.answer.ok:
        raise SystemExit(3)
    print("vdim", r.answer.vdim(), flush=True)


if __name__ == "__main__":
    main()
