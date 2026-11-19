# Last updated 2026-11-19 05:48 by M47 (Claude Opus 5.5)
"""Second solver leg (KNOWLEDGE K40): Singular `std` on systems written by THIS file (not by qslib.msolve).

    python swarm/M47/sing.py --cache work/<key>.npz [--zero2 ni2] [--chart ni2] [--subs 'p0=1/2'] [--timeout 600]

Reads the raw engine conditions from a pgen.py cache (npz), applies the same post-generation substitutions and chart
scaling as pgen.py (re-implemented here on exponent dictionaries, independent of pgen's Elim), NO linear elimination,
and asks Singular whether the ideal + (inverse of the chart variable and of the guards) is the unit ideal (std = 1).
Prints UNIT / NOT UNIT / NO ANSWER."""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
import time

import numpy as np
import json


def load(path):
    z = np.load(path)
    meta = json.loads(bytes(z["meta"]).decode())
    names, p = meta["names"], meta["p"]
    polys = []
    for i in range(len(meta["rows"])):
        mons, cofs = z["m%d" % i], z["c%d" % i]
        polys.append({tuple(int(e) for e in m): int(c) % p for m, c in zip(mons, cofs)})
    return names, p, polys


def is_dev(n):
    return (n[0] == "s" and n[1:].isdigit()) or (n[:2] in ("nr", "ni") and n[2:].isdigit())


def term_str(c, e, names):
    parts = [str(c)]
    for i, k in enumerate(e):
        if k == 1:
            parts.append(names[i])
        elif k > 1:
            parts.append("%s^%d" % (names[i], k))
    return "*".join(parts)


def poly_str(d, names):
    if not d:
        return "0"
    return "+".join(term_str(c, e, names) for e, c in d.items())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--zero2", default="")
    ap.add_argument("--chart", default="")
    ap.add_argument("--fix", default="", help="numeric values for symbolic parameters: 'p0=1/2,h0=3' (mod p)")
    ap.add_argument("--guard", default="", help="extra polynomial (Singular syntax) assumed non-zero")
    ap.add_argument("--target", default="", help="Rabinowitsch target variable (no scaling)")
    ap.add_argument("--timeout", type=float, default=600)
    ap.add_argument("--keep", default="")
    ap.add_argument("--elim", type=int, default=0, help="1: apply pgen.Elim (numeric / chart-monomial pivots) first")
    a = ap.parse_args()
    names, p, polys = load(a.cache)
    zero = set(v for v in a.zero2.split(",") if v)
    fix = {}
    for item in [s for s in a.fix.split(",") if s]:
        v, val = item.split("=")
        num, _, den = val.partition("/")
        fix[v] = int(num) * pow(int(den or 1), -1, p) % p
    # substitutions on exponent dicts: zeros, numeric fixes, chart scaling (multiply deviations by chart variable)
    ci = names.index(a.chart) if a.chart else None
    out = []
    for d in polys:
        nd = {}
        for e, c in d.items():
            if any(e[names.index(v)] for v in zero if v in names):
                continue
            e = list(e)
            for v, val in fix.items():
                i = names.index(v)
                c = c * pow(val, e[i], p) % p
                e[i] = 0
            if ci is not None:
                extra = sum(e[i] for i, n in enumerate(names) if is_dev(n) and i != ci)
                e[ci] += extra
            e = tuple(e)
            nd[e] = (nd.get(e, 0) + c) % p
        nd = {e: c for e, c in nd.items() if c}
        if not nd:
            continue
        if ci is not None:                       # divide by the largest power of the chart variable
            m = min(e[ci] for e in nd)
            if m:
                nd = {tuple(k - (m if i == ci else 0) for i, k in enumerate(e)): c for e, c in nd.items()}
        out.append(nd)
    if a.elim:                                   # reduce with pgen's elimination (numeric / chart pivots only)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import pgen
        from flint import nmod_mpoly_ctx, Ordering
        ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex)
        el = pgen.Elim(ctx, names, [], [a.chart] if a.chart else [], False, None)
        red = el.run([ctx.from_dict(d) for d in out], protect=[a.target] if a.target else [])
        out = [{tuple(m): int(c) for m, c in zip(f.monoms(), f.coeffs())} for f in red]
        print("eliminated %d variables with numeric/chart pivots: %d polynomials left" % (len(el.log), len(out)))
    used = [n for i, n in enumerate(names) if any(e[i] for d in out for e in d)]
    idx = [names.index(n) for n in used]
    def restrict(d):
        return {tuple(e[i] for i in idx): c for e, c in d.items()}
    gens = [poly_str(restrict(d), used) for d in out]
    inv = []
    if a.chart:
        inv.append("%s*tt-1" % a.chart if a.chart in used else None)
        inv = [x for x in inv if x]
        if a.chart not in used:
            print("chart variable absent after scaling: the chart system does not involve it")
    if a.guard:
        inv.append("(%s)*tg-1" % a.guard)
    if a.target:
        if a.target not in used:
            used.append(a.target)
        inv.append("%s*tz-1" % a.target)
    ring_vars = used + (["tt"] if a.chart else []) + (["tg"] if a.guard else []) + (["tz"] if a.target else [])
    script = "option(redSB);\nring r = %d, (%s), dp;\nideal I = %s;\nideal G = std(I);\n" % (
        p, ",".join(ring_vars), ",\n".join(gens + inv))
    script += 'if (size(G) == 1 && deg(G[1]) == 0) { print("RESULT UNIT"); } else { print("RESULT NOT UNIT " + string(size(G)) + " dim " + string(dim(G))); }\nquit;\n'
    with tempfile.NamedTemporaryFile("w", suffix=".sing", delete=False) as fh:
        fh.write(script)
        sp = fh.name
    if a.keep:
        with open(a.keep, "w") as fh:
            fh.write(script)
    t0 = time.time()
    try:
        r = subprocess.run(["Singular", "-q", sp], capture_output=True, text=True, timeout=a.timeout)
        res = [ln for ln in r.stdout.splitlines() if ln.startswith("RESULT")]
        print("%s: %d generators in %d variables: %s (%.1f s)" % (os.path.basename(a.cache), len(gens), len(ring_vars),
              res[0] if res else "NO ANSWER (rc %d) %s" % (r.returncode, r.stderr[-300:]), time.time() - t0))
    except subprocess.TimeoutExpired:
        print("NO ANSWER: timeout %.0f s" % a.timeout)
    finally:
        os.unlink(sp)


if __name__ == "__main__":
    main()
