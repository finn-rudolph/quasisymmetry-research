# Last updated 2026-11-27 15:26 by the referee of X49's continuation (Claude Opus 5.5)
"""Referee's fan-free cross-check of two of X49's initial-form exclusions (earlier.md, "Earlier poles"):
  (a) only z = k3v3 unbounded among the core coordinates x, z, w (x, w integral, g1 a unit, h, s in m): M48's 17-row
      core (X47's coreq.pkl); at every sampled weight (v(h), v(s), -v(1/z)) some row has a single-term initial form in
      the torus coordinates h, s, z, g1 alone (so it cannot vanish);
  (b) first raw pole at level 4 (5) with k4v4 (k5v4) of maximal pole order: the referee's own projections P5', P6'
      (ref_c2.py), not X49's; t = 1/pivot, the other coordinates of that level divided by the pivot; initial systems at
      sampled weights (v(h), v(s), v(t)), h set to 1 (weighted homogeneity), guard t*s*g1; msolve -l 2 on each
      distinct system.
Weights: the integer grid [1, G]^3 (it meets the lower-dimensional cones with small normals) and random integer
weights up to 1000. No fan code is used: this checks the fans' completeness by sampling, not by proof.
Run: swarm/sw run X49 swarm/X49/review/ref_c2c.py <dir of ref_c2.py>
"""
import pickle
import random
import sys
import time
from itertools import product
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx
from qslib import msolve

P = 65521
OUT = Path(sys.argv[1])
T0 = time.time()
random.seed(20261127)


def say(*a):
    print("[%6.1fs]" % (time.time() - T0), *a, flush=True)


def level(n):
    return int(n[1]) if n.startswith("k") else 0


def weights(G, nrand):
    ws = list(product(range(1, G + 1), repeat=3))
    ws += [tuple(random.randint(1, 1000) for _ in range(3)) for _ in range(nrand)]
    return ws


# ---- (a) z alone
core = pickle.loads(Path("swarm/X47/scratch/coreq.pkl").read_bytes())
cn = core["names"]
ih, is_, iz, ix, iw, ig = (cn.index(n) for n in ("h", "s", "k3v3", "k3v1", "k4v4", "g1"))
rows = [[(tuple(int(e) for e in m), fmpq(*c)) for m, c in r.items()] for r in core["polys"]]
bad = []
ws = weights(16, 4000)
for a, b, c in ws:
    hit = False
    for r in rows:
        wt = [a * m[ih] + b * m[is_] - c * m[iz] for m, _ in r]
        lo = min(wt)
        ini = [m for (m, _), w in zip(r, wt) if w == lo]
        if len(ini) == 1 and ini[0][ix] == 0 and ini[0][iw] == 0:
            hit = True
            break
    if not hit:
        bad.append((a, b, c))
say("(a) z alone: weights sampled", len(ws), "; weights where no row has a torus-monomial initial form:", bad[:20],
    "count", len(bad))

# ---- (b) raw first pole at level 4 / 5 with the v4 coordinate as pivot
d = pickle.loads((OUT / "proj.pkl").read_bytes())
low = d["names"]
R0 = fmpq_mpoly_ctx.get(tuple(low), ordering="degrevlex")


def ms_unit(tag, polys, variables, guards):
    path = OUT / ("%s.ms" % tag)
    msolve.write_input(path, polys, P, variables, guards=list(guards), keep_unused=True)
    run = msolve.run_msolve(path, mode="g2", linalg=2, threads=4, timeout=120, max_rss_gb=2.4, cores="4-7")
    if not run.answer.ok:
        say("NO ANSWER", tag, run.summary())
        raise SystemExit(3)
    return run.answer.is_unit


for lev, key, pivot in ((4, "P5", "k4v4"), (5, "P6", "k5v4")):
    F = [R0.from_dict(f) for f in d[key]]
    assert not any(f.degrees()[low.index(n)] for f in F for n in low if level(n) > lev)
    cols = [low.index(n) for n in low if level(n) == lev]
    jh, js, jg, jp = (low.index(n) for n in ("h", "s", "g1", pivot))
    act = [n for n in low if 0 < level(n) <= lev and n != pivot]
    names = tuple(act) + ("t", "s", "g1")
    R = fmpq_mpoly_ctx.get(names, ordering="degrevlex")
    data = []
    for f in F:
        dl = max(sum(m[j] for j in cols) for m in f.monoms())
        terms = []
        for m, c in f.terms():
            tdeg = dl - sum(m[j] for j in cols)
            key_m = tuple(m[low.index(n)] for n in act) + (tdeg, m[js], m[jg])
            terms.append(((m[jh], m[js], tdeg), key_m, c))
        data.append(terms)
    systems = {}
    ws = weights(7, 300)
    for a, b, c in ws:
        sysrows = []
        unit_now = False
        for terms in data:
            wt = [a * e[0] + b * e[1] + c * e[2] for e, _, _ in terms]
            lo = min(wt)
            f = R.from_dict({}) if False else None
            dct = {}
            for (e, km, cf), w in zip(terms, wt):
                if w == lo:
                    dct[km] = dct.get(km, 0) + cf
            f = R.from_dict({k: v for k, v in dct.items() if v})
            if not f:
                continue
            mc = f.term_content().monoms()[0]
            mono = tuple(k if i >= len(act) else 0 for i, k in enumerate(mc))
            f = f / R.from_dict({mono: 1})
            if f.is_constant():
                unit_now = True
            sysrows.append(f)
        k = "unit" if unit_now else tuple(sorted(str(f) for f in sysrows))
        systems.setdefault(k, (sysrows, []))[1].append((a, b, c))
    gl = dict(zip(names, R.gens()))
    nonunit = []
    for i, (k, (sysrows, wl)) in enumerate(systems.items()):
        if k == "unit":
            continue
        if not ms_unit("rawtop_%s_%d" % (pivot, i), sysrows, list(names), guards=[gl["t"] * gl["s"] * gl["g1"]]):
            nonunit.append(wl[:3])
    say("(b) level", lev, "pivot", pivot, ": weights", len(ws), "; distinct initial systems",
        len(systems) - ("unit" in systems), "+ direct units for", len(systems.get("unit", ((), []))[1]),
        "weights; systems not unit:", len(nonunit), nonunit[:5])
say("done")
