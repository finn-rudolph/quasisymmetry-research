# Last updated 2026-11-23 18:20 by the prior-art checker of M83 (Claude Opus 5.5)
"""Pivot coefficients of a4v (row c2) and a5v (row c6) in M52's stage-9 core, after the ratio substitution
s1v -> nr2 s1v, nr3 -> nr2 nr3 (as chart72.py --ratio 1), over the plane mod p. Prints their factorisations.
usage: pivots.py P"""
import json, sys, os
from flint import nmod_mpoly_ctx, Ordering
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
p = int(sys.argv[1])
d = json.load(open(os.path.join(ROOT, 'swarm/M52/work/core_iia_L10_nr2_top_allow.json')))
names = d['names']; idx = {n: i for i, n in enumerate(names)}
ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex); g = ctx.gens(); G = dict(zip(names, g))
def conv(terms):
    dd = {}
    for m, c in terms:
        num, _, den = c.partition('/')
        dd[tuple(m)] = int(num) * pow(int(den) if den else 1, -1, p) % p
    return ctx.from_dict(dd)
img = list(g); img[idx['s1v']] = G['nr2'] * G['s1v']; img[idx['nr3']] = G['nr2'] * G['nr3']
def ratio(f):
    f = f.compose(*img)
    while True:
        q, r = divmod(f, G['nr2'])
        if not r.is_zero(): return f
        f = q
rows = {('c%d' % k): ratio(conv(t)) for k, t in enumerate(d['stage9']['polys'])}
for lab, v in (('c2', 'a4v'), ('c6', 'a5v')):
    f = rows[lab]
    print(lab, 'degree in', v, f.degrees()[idx[v]], '; rows containing', v, [l for l, h in rows.items() if h.degrees()[idx[v]] > 0])
    A = f.derivative(idx[v])
    print('  coefficient factorisation:', A.factor())
    print('  other unknowns in the coefficient:', [n for n, e in zip(names, A.degrees()) if e and n not in ('h0', 'g0')])
