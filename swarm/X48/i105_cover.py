# Last updated 2026-11-27 09:44 by X48
"""Whole-plane residue cover for I105 using two branches of U P5=0."""
import argparse

from flint import nmod_mpoly_ctx, Ordering
from qslib import msolve, singular
from i105_exact import BASE, FREE, P, SCRATCH, data, g_coefficient
from m40_red import _coeffs_in, _strip_units, reduce_ff


def reducer(ctx, eqs):
    """Reduce with unit monomials only; retain the induced map on other polynomials."""
    ns = list(ctx.names())
    ix = {n: i for i, n in enumerate(ns)}
    units = [ix[n] for n in BASE if n in ix]
    r = reduce_ff(eqs, ctx, units=tuple(ns[i] for i in units), param_pivots=False)

    def image(f):
        for n, num, den in r["elim"]:
            j = ix[n]
            d = f.degrees()[j]
            if d > 0:
                f = _strip_units(sum((a*num**k*den**(d-k) for k, a in _coeffs_in(f, j, ctx).items()),
                                     ctx.constant(0)), units, ctx)
        return f

    return r["polys"], image, [n for n, _, _ in r["elim"]]


def singular_control(path, ctx, polys, guard, variables, report_small=False):
    # Build a new script directly from FLINT terms, without parsing the msolve input.
    numbers = ctx.names()
    def sing(f):
        return "+".join("*".join([str(c)] + [
            n + ("^" + str(k) if k != 1 else "") for n, k in zip(numbers, e) if k
        ]) for e, c in f.to_dict().items()) or "0"

    script = f"ring cc={P},({','.join(variables)},Inv),dp;\n"
    script += "ideal aa=" + ",\n".join([*(sing(f) for f in polys), f"Inv*({sing(guard)})-1"]) + ";\n"
    script += 'option(redSB); ideal bb=std(aa); print(size(bb)); print(reduce(1,bb)); print(dim(bb));'
    if report_small:
        script += 'if(size(bb)<6){print(bb);}'
    r = singular.run(script, timeout=120, script_path=path.with_suffix(".sing"))
    print("Singular", r.ok, r.reason, r.output.strip(), flush=True)
    if not r.ok:
        raise SystemExit(3)


def run_case(path, ctx, polys, guard, args):
    if not guard:
        print(path.stem, "coverage target vanishes identically", flush=True)
        return
    g = dict(zip(ctx.names(), ctx.gens()))
    used = [n for j, n in enumerate(ctx.names()) if any(f.degrees()[j] > 0 for f in [*polys, guard])]
    print(path.stem, "variables", used, "polynomial counts",
          [(len(f), f.total_degree()) for f in polys], "target terms", len(guard), flush=True)
    if not polys:
        print("nonempty open in the free variables after elimination", flush=True)
        return
    if args.h_d:
        print("vertical residual generators", [str(f) if len(f) <= 12 else len(f)
                                              for f in polys], flush=True)
    if args.singular:
        singular_control(path, ctx, polys, guard, used, report_small=bool(args.h_d))
        return
    imgs = [g[n]**(1 if n in BASE else args.weight) for n in ctx.names()]
    fs = [f.compose(*imgs) for f in polys]
    denominator = guard.compose(*imgs)
    w = msolve.write_input(path, fs, P, used,
                           guards=[denominator], guard_weight=args.guard_weight)
    print(path.stem, "input sha256", w.sha256, flush=True)
    if not args.generate:
        r = msolve.run_msolve(path, mode="g2" if args.exact else "g1",
                              threads=4, linalg=2 if args.exact else 44, timeout=args.timeout)
        print(r.summary(), flush=True)
        if not r.answer.ok:
            raise SystemExit(3)
        if not r.answer.is_unit and not args.exact:
            print("Non-unit in probabilistic mode; exact solve needed", flush=True)
            raise SystemExit(3)
        if args.exact:
            print("vdim", r.answer.vdim(), flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("branch", choices=["U", "P5"])
    ap.add_argument("case", choices=["d", "r", "u", "p", "v", "t"])
    ap.add_argument("--at", nargs=2, type=int)
    ap.add_argument("--h-d", nargs=2, type=int)
    ap.add_argument("--weight", type=int, default=1)
    ap.add_argument("--guard-weight", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--generate", action="store_true")
    ap.add_argument("--exact", action="store_true")
    ap.add_argument("--singular", action="store_true")
    args = ap.parse_args()
    assert not (args.at and args.h_d)
    if args.h_d:
        assert args.case in {"d", "p", "u"}
    src, _, rows, kap, p5, w2 = data()
    values = (dict(zip(BASE, args.at)) if args.at else
              dict(zip(["ph", "e3_3"], args.h_d)) if args.h_d else {})
    ns = [n for n in src.names() if n != "pg" and n not in values]
    dst = nmod_mpoly_ctx.get(ns, P, Ordering.degrevlex)
    ind = [src.names().index(n) for n in ns]
    pair = [(src.names().index(n), a % P) for n, a in values.items()]

    def red(f):
        d = {}
        for e, c in f.to_dict().items():
            coeff = int(c.p)*pow(int(c.q), -1, P) % P
            for i, a in pair:
                coeff = coeff*pow(a, e[i], P) % P
            m = tuple(e[i] for i in ind)
            d[m] = (d.get(m, 0) + coeff) % P
        return dst.from_dict(d)

    v = dict(zip(ns, dst.gens()))
    v.update({n: dst.constant(a) for n, a in values.items()})
    h, s = (v[n] for n in BASE)
    d, r = v["e3_3"], v["e4_4"] - h**3*s
    eqs = [red(g_coefficient(f, 0, src)) for f in rows] + [red(kap), red(w2)]
    p = red(p5)
    targets = dict(d=d, r=r, u=v["U"], p=p, v=v["V"], t=v["T"])
    eqs.append(v["U"] if args.branch == "U" else p)
    if args.case != "d" and not args.h_d:
        eqs.append(d)
    if args.case not in ["d", "r"] and not args.h_d:
        eqs.append(r)
    polys, image, eliminated = reducer(dst, eqs)
    if args.h_d:
        print("vertical retained variables", [n for n in ns if n not in eliminated], flush=True)
    guard = h*s*image(targets[args.case])
    tag = "" if not values else "_" + "_".join(f"{n}{a}" for n, a in values.items())
    path = SCRATCH / f"cover_{args.branch}_{args.case}{tag}_x{args.weight}_g{args.guard_weight}.ms"
    run_case(path, dst, polys, guard, args)


if __name__ == "__main__":
    main()
