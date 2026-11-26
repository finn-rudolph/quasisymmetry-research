"""M93 prior-art check: scan positive weight vectors w of the unknowns for the dimension of the boundary at infinity of
the weighted closure P(1, w) of a fibre of M60's stage-11 core, modulo p (the dimension of V(top_w(f_i)) in P(w)).

usage: swarm/sw run M93 swarm/M93/prior/wscan.py CORE.pkl --at VALUES [--box 1..6] [--timeout S]
  The fibre over one parameter point (VALUES: t or t,u,v, integers or a/b, read modulo p). One Singular run loops
  over every primitive w in {lo..hi}^5 and prints, per boundary dimension, the number of vectors and examples; then,
  for the best vectors, the top-form ideal's std. Dimension -1 (empty boundary) would make the fibre's closure
  finite over the point (no escape at all in that compactification).
A measurement for the prior-art check (CLAIM level, one prime, one engine, one point).
"""
import sys, pickle, argparse, time
from math import gcd
from fractions import Fraction
from itertools import product
from qslib import singular

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('--at', required=True)
ap.add_argument('--box', default='1..6'); ap.add_argument('--timeout', type=float, default=1200)
ap.add_argument('--cores', default='0-3'); ap.add_argument('--mem', type=float, default=2.5)
A = ap.parse_args()
t0 = time.time()
D = pickle.load(open(A.core, 'rb'))
p = D['p']; names = list(D['names']); pars = list(D['params'])
unk = [n for n in names if n not in pars]
vals = [Fraction(s) for s in A.at.split(',')]
assert len(vals) == len(pars)
vals = [v.numerator * pow(v.denominator, -1, p) % p for v in vals]
iu = [names.index(n) for n in unk]; ip = [names.index(q) for q in pars]
polys = []
for P in D['polys']:
    out = {}
    for m, c in P.items():
        c = int(c) % p
        for v, i in zip(vals, ip):
            c = c * pow(v, m[i], p) % p
        k = tuple(m[i] for i in iu)
        out[k] = (out.get(k, 0) + c) % p
    out = {k: v for k, v in out.items() if v}
    if out:
        polys.append(out)


def ptxt(P):
    terms = []
    for m, c in P.items():
        mon = ['%s^%d' % (unk[i], e) if e > 1 else unk[i] for i, e in enumerate(m) if e]
        cc = c if c <= p // 2 else c - p
        terms.append(('%d' % cc) + ('*' + '*'.join(mon) if mon else ''))
    return '+'.join(terms).replace('+-', '-')


lo, hi = (int(x) for x in A.box.split('..'))
W = [w for w in product(range(lo, hi + 1), repeat=len(unk)) if gcd(*w) == 1]
sc = ['ring r = %d, (%s), dp; short = 0; option(redSB);' % (p, ','.join(unk)),
      'ideal F = ' + ',\n'.join(ptxt(P) for P in polys) + ';',
      'proc topw(poly f, intvec w) { int d = deg(f, w); return(f - jet(f, d - 1, w)); }',
      'int i; int j; intvec w; ideal T; ideal G; int dd; string s = "";',
      'list WL = %s;' % ', '.join('intvec(%s)' % ','.join(map(str, w)) for w in W),
      'for (i = 1; i <= size(WL); i++) { w = WL[i]; T = 0; for (j = 1; j <= ncols(F); j++) { T[j] = topw(F[j], w); }',
      '  G = std(T); dd = dim(G) - 1; s = s + string(dd) + ","; }',
      singular.emit('dims', 's')]
r = singular.run('\n'.join(sc), timeout=A.timeout, max_rss_gb=A.mem, cores=A.cores)
print('core %s at %s (p = %d): %d polys in %s; %d primitive weight vectors in {%d..%d}^%d; %s' % (
    A.core.split('/')[-1], A.at, p, len(polys), unk, len(W), lo, hi, len(unk), r.summary()), flush=True)
if not r.ok:
    print('NOT OK:', r.reason); sys.exit(3)
dims = [int(x) for x in r.values['dims'].strip(',').split(',')]
assert len(dims) == len(W)
by = {}
for w, d in zip(W, dims):
    by.setdefault(d, []).append(w)
for d in sorted(by):
    ex = sorted(by[d], key=lambda w: (sum(w), w))[:8]
    print('  boundary dim %d in P(w): %d vectors; e.g. %s' % (d, len(by[d]), ' '.join('(%s)' % ','.join(map(str, w)) for w in ex)), flush=True)
print('done in %.1f s' % (time.time() - t0))
