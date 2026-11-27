# Last updated 2026-11-27 15:28 by X51
"""A-pole residues using the exact X48 Laurent coefficients."""
import argparse
import hashlib
import pickle
from pathlib import Path
import sys

LANE = Path(__file__).resolve().parent
sys.path[:0] = [str(LANE.parent / name) for name in ("X45", "X48", "M40")]
from i104_sigma import CORE, series_chart
from i105_exact import BASE, Laurent, P, data, g_coefficient
from i105_cover import reducer, singular_control
from qslib import msolve

DROP = (9, (0, 4, 1))
CACHE = LANE.parent / "X48/scratch/i104_footprints_None_None.pkl"
HASH = "7a32c1b6dc6e86ef8b1bd4c4183bee9d5a0241d435da728b647eb86e1a36577c"


def footprints():
    qr = Laurent(CORE)
    assert hashlib.sha256(CACHE.read_bytes()).hexdigest() == HASH
    ns, raw, rest = pickle.loads(CACHE.read_bytes())
    assert tuple(ns) == qr.names
    return (qr, [(lab, *(qr.ctx.from_dict(f) for f in fs)) for lab, *fs in raw],
            [qr.ctx.from_dict(f) for f in rest])


def build(which):
    qr, raw, (p0, p1, z, kap, *ec9) = footprints()
    ring = Laurent(CORE, P)
    h, s = [ring.v[n] for n in BASE]
    data_ctx, _, _, _, _, w2raw = data()
    lower, _, _ = series_chart(qr, None)
    w2 = qr.evaluate(g_coefficient(w2raw, 0, data_ctx),
                     [lower(n)[0] if w2raw.degrees()[i] > 0 else qr.zero
                      for i, n in enumerate(data_ctx.names())])
    chart = set()
    slope = {}
    constant = {}
    multiplier = {}
    for label, c0, c10, c11, u, rem in raw:
        assert not rem
        if label != "H":
            assert c10 == qr.norm(u*p0)
            if u:
                chart.add(label)
            slope[label] = qr.norm(c11-u*p1)
        else:
            slope[label] = c10
        constant[label] = c0
        multiplier[label] = u
    assert chart == {DROP, "F4"}
    u = multiplier[DROP]
    assert qr.unit(u)
    print("input footprint", HASH, "P pivot", u, "F4 multiplier", multiplier["F4"], flush=True)
    corrected = {label: qr.norm(constant[label] + z*slope[label]) if which == "A1" else constant[label]
                 for label in constant if label != "H"}
    corrected["F4"] = qr.norm(corrected["F4"] - multiplier["F4"]*qr.inv(u)*corrected.pop(DROP))
    fs = [*ec9, *corrected.values(), p0, kap]
    if which == "A1":
        fs += [slope["H"]]
    else:
        fs += [z]
    clean = lambda f: ring.clear(ring.reduce(f))[0]
    fs, image, pivots = reducer(ring.ctx, [clean(f) for f in fs if f])
    print("residue pivots", pivots, "rows", [(len(f), f.total_degree()) for f in fs], flush=True)
    return ring, fs, image(clean(w2)), image(clean(z)), image(clean(constant[DROP]))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("which", choices=["A1", "A2"])
    ap.add_argument("case", choices=["all", "w2", "d", "r", "vertical", "off-vertical", "P"])
    ap.add_argument("--at", type=int, nargs=2)
    ap.add_argument("--singular", action="store_true")
    ap.add_argument("--probabilistic", action="store_true")
    ap.add_argument("--guard-weight", type=int, default=1)
    ap.add_argument("--timeout", type=int, default=240)
    ap.add_argument("--generate", action="store_true")
    args = ap.parse_args()
    ring, fs, w2, z, pole_product = build(args.which)
    h, s = (ring.v[n] for n in BASE)
    d, r = (ring.v[n] for n in ("e3_3", "e4_4"))
    vertical = 4*h*h+1
    target = {"all": ring.one, "w2": w2, "d": d, "r": r-h**3*s,
              "vertical": ring.one, "off-vertical": vertical, "P": pole_product}[args.case]
    if args.case == "vertical":
        fs += [vertical]
    guard = h*s*target*(z if args.which == "A1" else ring.one)
    if args.at:
        imgs = list(ring.ctx.gens())
        for i, x in enumerate(args.at):
            imgs[i] = ring.ctx.constant(x)
        fs = [f.compose(*imgs) for f in fs]
        guard = guard.compose(*imgs)
    if not guard:
        print("guard vanishes identically")
        return
    used = [n for i, n in enumerate(ring.names) if any(f and f.degrees()[i] > 0 for f in fs+[guard])]
    assert not set(used) & {"ih", "is"}
    site = "_".join(map(str, args.at or [])) or "plane"
    path = LANE / "scratch" / f"{args.which}_{args.case}_{site}_g{args.guard_weight}.ms"
    print("variables", used, "guard terms", len(guard), flush=True)
    if args.singular:
        singular_control(path, ring.ctx, fs, guard, used, report_small=True)
        return
    written = msolve.write_input(path, fs, P, used, guards=[guard], guard_weight=args.guard_weight)
    print("input sha256", written.sha256, flush=True)
    if args.generate:
        return
    run = msolve.run_msolve(path, mode="g2", threads=4,
                            linalg=44 if args.probabilistic else 2, timeout=args.timeout)
    print(run.summary(), flush=True)
    answer = run.answer
    if not answer.ok or (args.probabilistic and not answer.is_unit):
        raise SystemExit(3)
    print("unit", answer.is_unit, "vdim", answer.vdim(), flush=True)
    if not answer.is_unit and path.with_suffix(".ms.out").is_file():
        print("basis elements", len(answer.basis), flush=True)
        for f in answer.basis:
            if len(str(f)) < 180:
                print(f)


if __name__ == "__main__":
    main()
