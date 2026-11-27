# Last updated 2026-11-27 15:26 by the referee of X49's continuation (Claude Opus 5.5)
"""Why X49's rank 14 at the P_6 z = 0 centres is an artefact (REVIEW_2.md, Errors 1).

six49.rows_and_columns(z0) builds the s-column ("second") with at0 = floor | {h: 0}, but floor's k3v0 value is
-g1/12 - h^3/3, so 'second' keeps h^3 terms (56 rows).  sixrank49.eval_grad then evaluates only the exponents of the
face coordinates and reads every power of h (and s) as 1.  This script evaluates X49's own matrix at the two
F_p-rational centres (g1 = 51786, 13735), once correctly (h = 0) and once as X49 does (h read as 1).
Run: swarm/sw run X49 swarm/X49/review/ref_c2_bug.py    (uses X49's scripts and swarm/X49/scratch/partial6.pkl)
"""
from flint import nmod_mat
from qslib import singular
from raw49 import load_raw
from scaled49 import load_partial
from six49 import rows_and_columns

P = 65521
C, G, _ = load_raw()
F = load_partial(C, G, 6)
f0s, ds, n = rows_and_columns(C, G, F, "z0")
names = list(G)
ih = names.index("h")
print("second-order entries containing h:", sum(1 for _, dt in ds if any(m[ih] for m in dt.monoms())), "of", len(ds))
print("example:", next(str(dt)[:160] for _, dt in ds if any(m[ih] for m in dt.monoms())))
for root in (51786, 13735):
    sc = [singular.ring(P, n), singular.ideal(f0s + [G["g1"] - root], char=P), "option(redSB); ideal B=std(I);",
          singular.emit("B", "string(B)")]
    ans = singular.run("\n".join(sc), timeout=60, cores="4-7", max_rss_gb=2.4)
    assert ans.ok
    pt = {}
    for t in ans.values["B"].split(","):
        v, _, c = t.strip().partition("+") if "+" in t else t.strip().partition("-")
        sign = 1 if "+" in t else -1
        pt[v] = (-sign * int(c or 0)) % P
    assert set(pt) == set(n), pt

    def ev(f, h_as_one):
        acc = 0
        for mon, c in f.terms():
            val = int(c.p) * pow(int(c.q), -1, P) % P
            for nn, e in zip(names, mon):
                if not e:
                    continue
                if nn in ("h", "s"):
                    if not h_as_one:
                        val = 0
                    continue
                val = val * pow(pt[nn], e, P) % P
            acc = (acc + val) % P
        return acc

    assert all(ev(f, False) == 0 for f in f0s)
    for h_as_one in (False, True):
        rows = [[ev(dh, h_as_one), ev(dt, h_as_one)] + [ev(f.derivative(x), h_as_one) for x in n]
                for f, (dh, dt) in zip(f0s, ds)]
        print("centre g1 = %d, %s: rank of (h, s, 12 face columns) = %d; face + s = %d; face + h = %d" % (
            root, "h read as 1 (X49)" if h_as_one else "h = 0 (correct)", nmod_mat(rows, P).rank(),
            nmod_mat([r[1:] for r in rows], P).rank(), nmod_mat([[r[0]] + r[2:] for r in rows], P).rank()))
