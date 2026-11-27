"""M107 prior-art check: M48's model-J stage-10 core of (AX0)(i) as a pickle in M93's format (swarm/M93/prior/*.py).
Last updated 2026-11-26 22:20 by the prior-art check of M107 (Claude Opus 5.5)

usage: swarm/sw run M107 swarm/M107/prior/core107.py --prime P --out FILE.pkl [--cache swarm/M48/cache/c10sym_p65521.out]
The core is built as swarm/M106/gen106.py builds it (j48.build_raw + j48.eliminate, or M48's cache), then every row's
parameter-monomial content is stripped and duplicates removed, exactly as gen106.py does before forming chart AN.
No chart guard is added: by M83's Lemma S the core with h s g1 inverted is the unit ideal mod p iff charts AN and B
both are (ec049f39, 43c16443). Writes {'p', 'names' (unknowns then h, s, g1), 'params': ['h','s','g1'], 'polys':
[{exponent tuple over names: coefficient mod p}], 'pivots', 'guards'} and prints per row: terms, total degree,
degree in each variable.
"""
import argparse, os, pickle, sys, time, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT); os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M48'))
from flint import nmod_mpoly_ctx
import j48

ap = argparse.ArgumentParser()
ap.add_argument('--prime', type=int, default=65521)
ap.add_argument('--out', required=True)
ap.add_argument('--cache', default='')
ap.add_argument('--stage', type=int, default=10)
A = ap.parse_args()
p = A.prime
t0 = time.time()
if A.cache:
    D = pickle.load(open(A.cache, 'rb'))
    assert D['p'] == p
    order, pars, polys = list(D['order']), list(D['pars']), D['polys']
    pivots, guards = D.get('pivots'), D.get('guards')
    print('core: read %s' % A.cache, flush=True)
else:
    Cr, names, eqs, par_idx, info = j48.build_raw(A.stage, 'sym', 'sym', p, quiet=True)
    core, pivots, guards, nonmono = j48.eliminate(eqs, Cr, names, par_idx, order='top', verbose=False, t0=t0)
    assert not nonmono
    used = j48.active(core, names)
    pars = [names[j] for j in par_idx if names[j] in used]
    order = [n for n in used if n not in pars] + pars
    polys = j48.to_dicts(core, names, order)
    print('core: built in %.0f s' % (time.time() - t0), flush=True)
C = nmod_mpoly_ctx.get(order, p, ordering='degrevlex')
F = [C.from_dict(d) for d in polys]
pset = {order.index(n) for n in pars}
F = j48.dedupe([j48.strip_par_content(f, C, pset)[0] for f in F])
out = {'p': p, 'names': order, 'params': pars, 'polys': j48.to_dicts(F, order, order), 'pivots': pivots,
       'guards': guards}
pickle.dump(out, open(A.out, 'wb'))
print('names %s params %s; %d rows; guards %s' % (order, pars, len(F), guards))
print('pivots: %s' % [(a, b) for a, b, c in pivots] if pivots else 'pivots: -')
for i, f in enumerate(F):
    print('row %2d: %6d terms, total degree %2d, degrees %s' % (i, len(f), f.total_degree(),
                                                               dict(zip(order, [int(x) for x in f.degrees()]))))
h = hashlib.sha256(repr(sorted((sorted(P.items())) for P in out['polys'])).encode()).hexdigest()
print('content sha256 %s; %.0f s' % (h, time.time() - t0))
