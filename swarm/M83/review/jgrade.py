# Last updated 2026-11-24 11:12 by the referee of M83 (Claude Opus 5.5)
"""Referee of M83: joint gradings of the top K pieces (for a weight vector w of the five jets) of the plane rows of
chart N, with SEPARATE degrees for h0 and g0. Own term parser of the msolve file (exact or mod p).
Kernel of the exponent-difference matrix in (h0, g0, a2v, a3v, s1v, nr2, nr3, piece index i). A kernel vector with
(deg h0, deg g0) != (0, 0) is a scaling of the parameter plane that maps the K-piece boundary ideal to itself.
usage: jgrade.py FILE.ms w1,..,w5 Kmax"""
import sys, re
from sympy import Matrix
txt = open(sys.argv[1]).read().split('\n'); V = txt[0].split(','); body = ''.join(txt[2:]).replace(' ', '')
w = [int(x) for x in sys.argv[2].split(',')]; Kmax = int(sys.argv[3])
jets = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']
polys = [p for p in body.split(',') if p]
def terms(p):
    out = []
    for t in re.findall(r'[+-]?[^+-]+', p):
        e = dict.fromkeys(V, 0)
        for f in t.lstrip('+-').split('*'):
            if re.fullmatch(r'[0-9/]+', f): continue
            n, _, a = f.partition('^'); e[n] += int(a) if a else 1
        out.append(e)
    return out
rows = [terms(p) for p in polys]
rows = [r for r in rows if not any(e['zt'] for e in r)]
print('%s: %d rows; w = %s' % (sys.argv[1].rsplit('/', 1)[-1], len(rows), w))
for K in range(1, Kmax + 1):
    diffs = set()
    for r in rows:
        D = max(sum(a * e[n] for a, n in zip(w, jets)) for e in r)
        vs = [(e['h0'], e['g0']) + tuple(e[n] for n in jets) + (D - sum(a * e[n] for a, n in zip(w, jets)),) for e in r]
        vs = [v for v in vs if v[-1] < K]
        for v in vs[1:]:
            d = tuple(a - b for a, b in zip(v, vs[0]))
            if any(d): diffs.add(d)
    M = Matrix(sorted(diffs)); ns = M.nullspace()
    print('  K = %d: rank %d of 8; kernel (h0, g0, a2v, a3v, s1v, nr2, nr3, i): %s' % (K, M.rank(), [list(v.T) for v in ns]))
