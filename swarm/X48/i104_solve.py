# Last updated 2026-11-27 09:19 by X48
"""Construct and solve the single-low-pole residue system at 65521."""
import argparse
import pickle

from qslib import msolve, singular

from i104_sigma import CORE
from i105_exact import BASE, Laurent, P, SCRATCH
from i105_geometry import primitive
from m40_red import _coeffs_in


def equations():
    exact = Laurent(CORE)
    with (SCRATCH / "i104_footprints_None_None.pkl").open("rb") as fh:
        ns, raw, rest = pickle.load(fh)
    assert tuple(ns) == exact.names

    ring = Laurent(CORE, P)
    convert = lambda d: ring.reduce(exact.ctx.from_dict(d))
    p0, p1, z, kap, *ec9 = map(convert, rest)
    h, s = (ring.v[n] for n in BASE)
    raw = [(lab, *map(convert, fs)) for lab, *fs in raw]
    h0 = next(c10 for lab, c0, c10, c11, quot, rem in raw if lab == "H")
    beta = 2240*3600*h*s
    den, num = beta*kap, -900*h0
    rows = {}
    for lab, c0, c10, c11, quot, rem in raw:
        assert not rem, lab
        if lab == "H":
            continue
        assert not ring.norm(c10-quot*p0), lab
        f = c0 + z*(c11-quot*p1)
        if quot:
            f = den*f + z*quot*num
        rows[lab] = primitive(ring.norm(f), ring)
    return ring, rows, primitive(p0, ring), primitive(kap, ring), primitive(z, ring), [
        primitive(f, ring) for f in ec9
    ]


def eliminate(ring, fs, p0, kap, z):
    v = ring.v
    j = ring.names.index("e3_1")
    pv = p0.derivative(j)
    assert p0.degrees()[j] == 1 and kap.degrees()[j] == 0 and pv
    q, r = divmod(pv, kap)
    assert not r and ring.unit(q), "P5 pivot must be a unit times kappa"
    a = -(p0 - v["e3_1"]*pv)
    print("P5 pivot/cleared kappa", q, flush=True)

    def trans(f):
        degree = f.degrees()[j]
        if degree > 0:
            f = sum((c*a**k*pv**(degree-k)
                     for k, c in _coeffs_in(f, j, ring.ctx).items()), ring.zero)
            f = primitive(f, ring)
        while f:
            quotient, remainder = divmod(f, kap)
            if remainder:
                break
            f = quotient
        return f

    return [trans(f) for f in fs], trans(z)


def independent_singular(ring, rows, guard, variables, op, path, timeout):
    # Direct term writer, with output read independently from msolve's parser.
    def text(f):
        if not f:
            return "0"
        return "+".join("*".join([str(c)] + [
            n + ("^" + str(k) if k != 1 else "")
            for n, k in zip(ring.names, e) if k
        ]) for e, c in f.to_dict().items())

    body = f"ring cc={P},({','.join(variables)},Inv),dp;\n"
    body += "ideal aa=" + ",\n".join([*map(text, rows), f"Inv*({text(guard)})-1"]) + ";\n"
    body += 'ideal bb=std(aa); print(reduce(1,bb)); print(dim(bb));'
    if op == "length":
        body += 'print(vdim(bb));'
    result = singular.run(body, timeout=timeout, script_path=path.with_suffix(".sing"))
    print("Singular:", result.ok, result.reason, result.output.strip(), flush=True)
    if not result.ok:
        raise SystemExit(3)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--at", nargs=2, type=int)
    ap.add_argument("--line", nargs=4, type=int)
    ap.add_argument("--subsystem", choices=["EC9", "Sigma", "F12", "F1234"], default="Sigma")
    ap.add_argument("--omit-pole-guard", action="store_true")
    ap.add_argument("--weight", type=int, default=1)
    ap.add_argument("--guard-weight", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--generate", action="store_true")
    ap.add_argument("--singular", action="store_true")
    args = ap.parse_args()

    ring, rows, p0, kap, z, ec9 = equations()
    if args.subsystem == "EC9":
        selected = {}
    elif args.subsystem in {"F12", "F1234"}:
        selected = {lab: f for lab, f in rows.items()
                    if lab in set("F"+k for k in args.subsystem[1:])}
    else:
        selected = rows
    fs, z = eliminate(ring, [*ec9, *selected.values()], p0, kap, z)
    vs = [n for n in CORE if n != "e3_1"] + list(BASE)
    v = ring.v
    guard = [v["ph"]*v["ps"], kap]
    if args.subsystem != "EC9" and not args.omit_pole_guard:
        guard.append(z)
    ns = ring.names
    if args.at or args.line:
        vs = [n for n in vs if n not in BASE]
    imgs = list(ring.ctx.gens())
    if args.at:
        for n, a in zip(BASE, args.at):
            imgs[ns.index(n)] = ring.ctx.constant(a)
    if args.line:
        h0, h1, s0, s1 = args.line
        t = v["ph"]
        imgs[:2] = [h0 + h1*t, s0 + s1*t]
        vs.append("ph")
    if args.weight != 1:
        for n in CORE:
            imgs[ns.index(n)] = v[n]**args.weight
    fs = [f.compose(*imgs) for f in fs]
    guard = [f.compose(*imgs) for f in guard]
    ph = ring.ctx.constant(1)
    for f in guard:
        ph *= f
    if not ph:
        raise RuntimeError("empty guard specialization")
    assert all(all(n in vs or d <= 0 for n, d in zip(ns, f.degrees())) for f in fs if f)
    j = ns.index("e4_2")
    print("subsystem", args.subsystem, "nonzero rows (terms, e4_2 degree)",
          [(len(f), f.degrees()[j]) for f in fs if f],
          "guard term counts", list(map(len, guard)), flush=True)
    site = "_".join(map(str, args.at or args.line or [])) or "plane"
    kind = args.subsystem + ("_hskap" if args.omit_pole_guard else "")
    path = SCRATCH / f"i104_{kind}_{site}_x{args.weight}_g{args.guard_weight}.ms"
    if args.singular:
        independent_singular(ring, fs, ph, vs, "length" if args.subsystem == "EC9" else "",
                             path, args.timeout)
        return
    w = msolve.write_input(path, fs, P, vs, guards=guard, guard_weight=args.guard_weight)
    print("input sha256", w.sha256, flush=True)
    if args.generate:
        return
    r = msolve.run_msolve(path, timeout=args.timeout, mode="g2" if args.subsystem == "EC9" else "g1",
                          linalg=2, threads=4)
    print(r.summary(), flush=True)
    if not r.answer.ok:
        raise SystemExit(3)
    print("unit", r.answer.is_unit, "vdim", r.answer.vdim(), flush=True)


if __name__ == "__main__":
    main()
