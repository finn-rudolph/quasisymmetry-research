# Last updated 2026-11-27 09:44 by X48
"""Inspect and solve the I105 rank and order-two loci after chart restriction."""
import argparse
import pickle
from itertools import combinations

from qslib import msolve
from i105_exact import BASE, FREE, P, SCRATCH, Laurent
from i105_order2 import load_normal, normalized_direction
from i105_cover import singular_control
from m40_red import _strip_units, reduce_ff


def read_polys(name, ring):
    with (SCRATCH / name).open("rb") as inp:
        return {label: ring.ctx.from_dict(f) for label, f in pickle.load(inp)}


def primitive(f, ring):
    f, _ = ring.clear(f)
    return _strip_units(f, [0, 1], ring.ctx)


def shape(f):
    return str(f) if len(f) <= 12 else (len(f), f.total_degree(), f.degrees())


def factor(f):
    return [(shape(a), k) for a, k in f.factor()[1]]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode", choices=["rank", "rankextra", "rankbelow25", "kernelzero", "order2"])
    ap.add_argument("--solve", action="store_true")
    ap.add_argument("--singular", action="store_true")
    ap.add_argument("--at", type=int, nargs=2)
    ap.add_argument("--line", type=int, nargs=4)
    ap.add_argument("--generate", action="store_true")
    ap.add_argument("--weight", type=int, default=1)
    ap.add_argument("--guard-weight", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=300)
    args = ap.parse_args()
    ring = Laurent(FREE, P)
    _, _, normal, matrix, _, active, columns, delta, _, _ = load_normal(ring)
    v = ring.v
    delta = primitive(delta, ring)
    rank = args.mode != "order2"
    if args.mode == "rankbelow25":
        polys = {(i,k,a,b): ring.norm(matrix[i][a]*matrix[k][b]-matrix[k][a]*matrix[i][b])
                 for i,k in combinations(active, 2) for a,b in combinations(columns, 2)}
    else:
        polys = read_polys(f"i105_{'rank' if rank else 'order2_norm'}.pkl", ring)
    pols = []
    for j, f in sorted(polys.items(), key=lambda kv: len(kv[1])):
        if not f:
            continue
        x = primitive(f, ring)
        if args.mode == "order2":
            for a, _ in delta.factor()[1]:
                while not (qr := divmod(x, a))[1]:
                    x = qr[0]
        if not pols:
            gcd = x
        elif not gcd.is_constant():
            gcd = gcd.gcd(x)
        pols.append(x)
        if len(pols) <= 12:
            print("row", j, shape(x), flush=True)
    assert pols
    print(args.mode, "global gcd", factor(gcd), "polynomials", len(pols), flush=True)
    if rank and args.mode != "rankbelow25":
        print("rank divisor:", gcd, flush=True)
        print("rank divisor e6_4 derivative:", gcd.derivative(ring.names.index("e6_4")), flush=True)
    if args.mode == "rankextra":
        pols = [x/gcd for x in pols]
    if args.mode == "kernelzero":
        divisor, direction = normalized_direction()
        pols = [primitive(ring.reduce(f), ring)
                for f in [divisor, *(direction[j] for j in columns)]]
        print("extended rank conditions", [(n, shape(f)) for n, f
                                             in zip(["R", *(normal[j] for j in columns)], pols)],
              flush=True)
    if not args.solve and not args.generate:
        return
    ns = list(ring.names)
    images = list(ring.ctx.gens())
    params = v["ph"]*v["ps"]
    if args.at:
        for n, a in zip(BASE, args.at):
            images[ns.index(n)] = ring.ctx.constant(a)
        params = ring.one
    if args.line:
        assert not args.at
        h0,h1,s0,s1 = args.line
        images[:2] = [h0+h1*v["ph"], s0+s1*v["ph"]]
        params = params.compose(*images)
    for n in FREE:
        images[ns.index(n)] **= args.weight
    guards = [params]
    if not rank:
        guards.extend(f.compose(*images) for f, _ in delta.factor()[1])
    guard = ring.one
    for f in guards:
        guard *= f
    pols = [f.compose(*images) for f in pols]
    vs = [n for n in (*FREE, *BASE) if any(f.degrees()[ns.index(n)] > 0 for f in [*pols, guard])]
    if not vs:
        print("Constant ideal", [f.coefficient(0) for f in pols if f], flush=True)
        return
    # The full list for rank and every compatiblity for order two.
    key = "_" + "_".join(map(str, args.at or args.line or ["plane"]))
    path = SCRATCH / f"i105_{args.mode}_locus{key}_x{args.weight}_g{args.guard_weight}.ms"
    if args.singular:
        singular_control(path, ring.ctx, pols, guard, vs)
        return
    w = msolve.write_input(path, pols, P, vs, guards=guards, guard_weight=args.guard_weight)
    print("locus input", w.sha256, flush=True)
    if args.generate:
        return
    r = msolve.run_msolve(path, mode="g1", threads=4, linalg=2, timeout=args.timeout)
    print(r.summary(), flush=True)
    if not r.answer.ok:
        raise SystemExit(3)
    if not r.answer.is_unit:
        mons = r.answer.leading_monomials()
        supports = [set(term.split("^")[0] for term in mon.split("*")) for mon in mons]
        height = next(k for k in range(len(r.answer.variables) + 1)
                      if any(all(set(part) & support for support in supports)
                             for part in combinations(r.answer.variables, k)))
        print("leading monomials", len(mons), "dimension", len(r.answer.variables)-height,
              "vdim", r.answer.vdim(), flush=True)


if __name__ == "__main__":
    main()
