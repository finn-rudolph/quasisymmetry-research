"""M107 prior-art check: price of a direct computation over Q (route 2): one line of (AX0)(i) by Singular std over Q.
Last updated 2026-11-26 22:50 by the prior-art check of M107 (Claude Opus 5.5)

usage: swarm/sw run M107 swarm/M107/prior/lineq107.py COREQ.pkl --line a,b,c,d,e,f [--wk 3,2,4] [--gw 4]
       [--char 0|p] [--plane ...]
  The line (h, s, g1) = (a + b t, c + d t, e + f t) (small integers) of the exact core (coreq107.py), unknowns
  Kummer-weighted by --wk, guard zg^gw * h s g1 - 1 (no chart guard: Lemma S). Singular std in degrevlex over Q
  (--char 0: exact arithmetic, no modular method; a result 1 is a proof for this line) or over F_p (--char p) for
  the time ratio. Prints the answer (unit or not), time and memory. Plane: --plane a,b,c,d,e,f,g,i,j (h, s, g1) =
  (a + b t + c u, d + e t + f u, g + i t + j u).
A measurement for the prior-art check.
"""
import sys, os, pickle, argparse, time
from fractions import Fraction
from qslib import singular

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('--line', default=''); ap.add_argument('--plane', default='')
ap.add_argument('--wk', default='3,2,4'); ap.add_argument('--gw', type=int, default=4)
ap.add_argument('--char', type=int, default=0); ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--cores', default='4-7'); ap.add_argument('--mem', type=float, default=2.0)
ap.add_argument('--alg', default='std')
A = ap.parse_args()
t0 = time.time()
D = pickle.load(open(A.core, 'rb'))
names = list(D['names']); pars = list(D['params'])
unk = [n for n in names if n not in pars]
wk = [int(x) for x in A.wk.split(',')]
from flint import fmpq_mpoly_ctx, fmpq
if A.line:
    a, b, c, d, e, f = [int(x) for x in A.line.split(',')]
    pv = ['t']
else:
    a, b, c, d, e, f, g, i, j = [int(x) for x in A.plane.split(',')]
    pv = ['t', 'u']
vs = list(unk) + pv + ['zg']
C = fmpq_mpoly_ctx.get(vs, ordering='degrevlex')
gen = dict(zip(vs, C.gens()))
if A.line:
    img = {'h': a + b * gen['t'], 's': c + d * gen['t'], 'g1': e + f * gen['t']}
else:
    img = {'h': a + b * gen['t'] + c * gen['u'], 's': d + e * gen['t'] + f * gen['u'],
           'g1': g + i * gen['t'] + j * gen['u']}
iu = [names.index(n) for n in unk]; ip = [names.index(q) for q in pars]
pw = {q: {} for q in pars}
def ppow(q, k_):
    if k_ not in pw[q]:
        pw[q][k_] = img[q] ** k_
    return pw[q][k_]
rows = []
for P in D['polys']:
    # group by parameter exponents
    groups = {}
    for m, (num, den) in P.items():
        key = tuple(m[iv] for iv in ip)
        mono = tuple(m[iv] * wk[k_] for k_, iv in enumerate(iu)) + (0,) * (len(pv) + 1)
        groups.setdefault(key, {})[mono] = fmpq(num, den)
    expr = C.from_dict({})
    for key, dd in groups.items():
        term = C.from_dict(dd)
        for q, k_ in zip(pars, key):
            if k_:
                term = term * ppow(q, k_)
        expr += term
    if expr != 0:
        rows.append(expr)
guard = gen['zg'] ** A.gw * img['h'] * img['s'] * img['g1'] - 1
def stxt(F):
    out = []
    for m, cc in zip(F.monoms(), F.coeffs()):
        mon = '*'.join(('%s^%d' % (vs[k_], e_)) if e_ > 1 else vs[k_] for k_, e_ in enumerate(m) if e_)
        out.append('(%s)%s' % (cc, ('*' + mon) if mon else ''))
    return '+'.join(out)
txt = [stxt(r) for r in rows + [guard]]
print('line/plane %s: %d rows, terms %s; %.1f s to build' % (A.line or A.plane, len(rows), [len(r) for r in rows],
                                                              time.time() - t0), flush=True)
ch = A.char
sc = ['ring r = %d, (%s), dp; option(redSB);' % (ch, ','.join(vs)),
      'ideal I = ' + ',\n'.join(txt) + ';',
      'int t0 = timer;', 'ideal G = %s(I);' % A.alg,
      singular.emit('unit', 'size(G) == 1 && deg(G[1]) == 0'), singular.emit('n', 'size(G)'),
      singular.emit('dim', 'dim(std(G))')]
r = singular.run('\n'.join(sc), timeout=A.timeout, max_rss_gb=A.mem, cores=A.cores)
print('Singular %s over %s: %s; %s' % (A.alg, 'Q' if ch == 0 else 'F_%d' % ch,
                                        ('unit = %s, %s elements, dim %s' % (r.values['unit'], r.values['n'],
                                                                            r.values['dim'])) if r.ok else
                                        'NOT OK (%s)' % r.reason, r.summary()), flush=True)
if not r.ok:
    sys.exit(3)
