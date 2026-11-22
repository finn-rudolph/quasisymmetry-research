"""M69: is M60's stage-11 core (X38's core11.pkl, P = 2147483647) sign-homogeneous under (h, g, s) -> -(h, g, s) with
a parity on the five unknowns (K55 for CORE10)?  Tries all 32 parities; prints those under which every row has a
single parity.  If one exists, every fixed-support certificate denominator D satisfies D(-p) = +-D(p), so the set of
its irreducible factors is closed under p -> -p.
usage: python swarm/M69/prior/sign_symmetry.py
Last updated 2026-11-22 10:49 by the M69 prior-art check (Claude Opus 5.5)
"""
import pickle, itertools
D = pickle.load(open('swarm/X38/work/core11.pkl', 'rb'))
names, params = D['names'], D['params']
jets = [n for n in names if n not in params]
pidx = [names.index(x) for x in params]
jidx = [names.index(x) for x in jets]
print('unknowns', jets, 'parameters', params, 'rows', len(D['polys']))
ok = []
for par in itertools.product((0, 1), repeat=len(jets)):
    good = True
    for d in D['polys']:
        s = {(sum(m[i] for i in pidx) + sum(o * m[j] for o, j in zip(par, jidx))) % 2 for m in d}
        if len(s) != 1:
            good = False
            break
    if good:
        ok.append(par)
print('parities (odd = 1) making every row sign-homogeneous:', ok)
