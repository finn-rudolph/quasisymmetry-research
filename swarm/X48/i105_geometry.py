# Last updated 2026-11-27 09:14 by X48
"""Inspect and solve the I105 rank and order-two loci after chart restriction."""
import argparse
import pickle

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
    ap.add_argument("mode", choices=["rank", "rankextra", "kernelzero", "order2"])
    ap.add_argument("--solve", action="store_true")
    ap.add_argument("--singular", action="store_true")
    ap.add_argument("--at", type=int, nargs=2)
    ap.add_argument("--timeout", type=int, default=300)
    args = ap.parse_args()
    ring = Laurent(FREE, P)
    _, _, normal, _, _, _, columns, delta, _, _ = load_normal(ring)
    v = ring.v
    delta = primitive(delta, ring)
    rank = args.mode in {"rank", "rankextra", "kernelzero"}
    polys = read_polys(f"i105_{'rank' if rank else 'order2'}.pkl", ring)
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
    if rank:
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
    if args.mode == "order2" and polys[33]:
        print("order-two scalar multiplication row factors", factor(pols[0]), flush=True)
    if not args.solve:
        return
    ns = list(ring.names)
    images = list(ring.ctx.gens())
    params = v["ph"]*v["ps"]
    if args.at:
        for n, a in zip(BASE, args.at):
            images[ns.index(n)] = ring.ctx.constant(a)
        params = ring.one
    guard = params if rank else params*delta.compose(*images)
    pols = [f.compose(*images) for f in pols]
    vs = [n for n in (*FREE, *BASE) if any(f.degrees()[ns.index(n)] > 0 for f in [*pols, guard])]
    if not vs:
        print("Constant ideal", [f.constant_coefficient() for f in pols], flush=True)
        return
    # The full list for rank and every compatiblity for order two.
    key = "" if args.at is None else "_" + "_".join(map(str, args.at))
    path = SCRATCH / f"i105_{args.mode}_locus{key}.ms"
    if args.singular:
        singular_control(path, ring.ctx, pols, guard, vs)
        return
    w = msolve.write_input(path, pols, P, vs, guards=[guard])
    print("locus input", w.sha256, flush=True)
    r = msolve.run_msolve(path, mode="g1", threads=4, linalg=2, timeout=args.timeout)
    print(r.summary(), flush=True)
    if not r.answer.ok:
        raise SystemExit(3)
    if not r.answer.is_unit:
        print("leading monomials", len(r.answer.leading_monomials()), flush=True)


if __name__ == "__main__":
    main()
