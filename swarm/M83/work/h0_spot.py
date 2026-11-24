# Last updated 2026-11-23 20:02 by M83 (Claude Fable 5.2)
"""M83 spot check of (H0) / of recon_rows.py: the core polynomials of M52's core over Q that contain none of the
eliminated unknowns a4v, a5v, a6v are rows of chart N up to the ratio substitution (s1v -> nr2 s1v, nr3 -> nr2 nr3),
the removal of a power of nr2 and a scalar. Exact (Fractions): on g0 = 6 their K top w-pieces must be proportional
to reconstructed rows.
usage: h0_spot.py ROWS_Q.json"""
import sys, json
from fractions import Fraction
R = json.load(open(sys.argv[1])); w = R['w']; K = R['K']
d = json.load(open('swarm/M52/work/core_iia_L10_nr2_top_allow.json')); names = d['names']; ix = {n: i for i, n in enumerate(names)}
jets = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']
recon = []
for r in R['rows']:
    recon.append((r['label'], {(k,) + tuple(e): Fraction(c) for k, e, c in r['terms']}))
nmatch = 0
for kk, poly in enumerate(d['stage10']['polys']):
    if any(m[ix[v]] for m, c in poly for v in ('a4v', 'a5v', 'a6v')): continue
    f = {}
    for m, c in poly:
        e = [m[ix[v]] for v in jets]
        e[3] += e[2] + e[4]                       # ratio substitution
        key = (m[ix['h0']],) + tuple(e)
        f[key] = f.get(key, 0) + Fraction(c) * 6 ** m[ix['g0']]
    f = {a: v for a, v in f.items() if v}
    mn = min(a[4] for a in f)
    f = {a[:4] + (a[4] - mn,) + a[5:]: v for a, v in f.items()}
    D = max(sum(x * y for x, y in zip(w, a[1:])) for a in f)
    top = {a: v for a, v in f.items() if D - sum(x * y for x, y in zip(w, a[1:])) < K}
    hit = None
    for lab, rr in recon:
        if set(rr) == set(top):
            a0 = next(iter(top)); lam = rr[a0] / top[a0]
            if all(rr[a] == lam * top[a] for a in top): hit = (lab, lam); break
    print('core c%d (%d terms; %d in the %d top pieces): %s' % (kk, len(poly), len(top), K, ('equals %s times reconstructed row %s' % (hit[1], hit[0])) if hit else 'NO MATCH'))
    nmatch += hit is not None
print('matches:', nmatch)
