# Last updated 2026-11-19 05:48 by M47 (Claude Opus 5.5)
"""Census along a line of parameters from a symbolic pgen.py cache (one symbolic parameter, a small prime q):
for every value v in F_q, substitute the parameter, apply the chosen chart / zeros, eliminate with numeric pivots
(pgen.Elim), and ask msolve whether the chart system is the unit ideal.  Prints the values where it is NOT (hits)
and the ones without an answer.  A hit is an F_q-rational exceptional parameter value at this stage (CLAIM mod q);
no hit says nothing about values outside F_q.

    python swarm/M47/census.py --cache work/<key>.npz --param hh --chart ni2 [--zero2 ...] [--bvars 1]"""
import argparse
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pgen  # noqa: E402
from qslib import msolve  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--param", required=True)
    ap.add_argument("--chart", default="ni2")
    ap.add_argument("--zero2", default="")
    ap.add_argument("--bvars", type=int, default=0)
    ap.add_argument("--values", default="", help="comma-separated subset (default: all of F_q)")
    ap.add_argument("--timeout", type=float, default=60)
    ap.add_argument("--tag", default="cen")
    a = ap.parse_args()
    ctx, names, rows = pgen.load_raw(a.cache)
    q = ctx.modulus()
    gens = dict(zip(names, ctx.gens()))
    pi = names.index(a.param)
    base = [f for *_, f in rows]
    # zeros and b-variables once (they commute with the parameter substitution)
    img = list(ctx.gens())
    for v in [s for s in a.zero2.split(",") if s]:
        img[names.index(v)] = ctx.constant(0)
    base = [f.compose(*img) for f in base]
    if a.bvars:
        img = list(ctx.gens())
        for i, n in enumerate(names):
            if n[0] == "s" and n[1:].isdigit() and ("ni%d" % (int(n[1:]) + 1)) in gens:
                j = int(n[1:])
                img[i] = gens[n] - gens["ni%d" % (j + 1)] * ((j + 1) * pow(2, -1, q) % q)
        base = [f.compose(*img) for f in base]
    c = gens[a.chart]
    imgc = list(ctx.gens())
    for i, n in enumerate(names):
        if pgen.is_dev(n) and n != a.chart:
            imgc[i] = c * gens[n]
    base = [f.compose(*imgc) for f in base]
    base = [f for f in base if not f.is_zero()]
    vals = [int(v) for v in a.values.split(",")] if a.values else list(range(q))
    out = os.path.join(pgen.WORK, "census_%s" % a.tag)
    os.makedirs(out, exist_ok=True)
    hits, noans, t0 = [], [], time.time()
    for v in vals:
        img = list(ctx.gens())
        img[pi] = ctx.constant(v)
        polys = [f.compose(*img) for f in base]
        polys = [f for f in polys if not f.is_zero()]
        el = pgen.Elim(ctx, names, [], [a.chart], False, None)
        red = el.run(polys, protect=[])
        if not red:
            hits.append((v, "no condition left"))
            continue
        used = sorted({names[i] for f in red for i, d in enumerate(f.degrees()) if d}, key=names.index)
        if a.chart not in used:
            used.append(a.chart)
        path = os.path.join(out, "v%d.ms" % v)
        info = msolve.write_input(path, red, q, used, target=c)
        r = msolve.run_msolve(info.path, timeout=a.timeout, mode="g2", threads=1)
        ans = r.answer
        if not ans.ok:
            noans.append(v)
        elif not ans.is_unit:
            hits.append((v, "basis %d" % len(ans.basis)))
        for fn in (path, path + ".out"):
            if os.path.exists(fn):
                os.remove(fn)
    print("census %s over F_%d, param %s, chart %s: %d values, %d hits %s, %d without answer %s (%.0f s)" % (
        a.tag, q, a.param, a.chart, len(vals), len(hits), hits, len(noans), noans, time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
