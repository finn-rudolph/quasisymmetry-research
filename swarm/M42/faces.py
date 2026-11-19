"""M42: initial forms of the stage-9 core on given weight directions (max w.e), from a core_*.json dump."""
import sys, json
from fractions import Fraction
d = json.load(open(sys.argv[1]))['stage9']
vs = d['vars']
polys = [{tuple(e): Fraction(c) for e, c in P} for P in d['polys']]
dot = lambda w, e: sum(a * b for a, b in zip(w, e))
def mono(e):
    return '*'.join('%s^%d' % (v, k) if k > 1 else v for v, k in zip(vs, e) if k) or '1'
ws = [tuple(map(int, a.split(','))) for a in sys.argv[2:]] or [(2, 3, 2, 3, 2), (2, 4, 1, 3, 2)]
for w in ws:
    print('weight', w)
    for q in polys:
        m = max(dot(w, e) for e in q)
        terms = [(c, e) for e, c in q.items() if dot(w, e) == m]
        print('  max %d, %d terms:' % (m, len(terms)), ' + '.join('(%s)*%s' % (c, mono(e)) for c, e in sorted(terms, key=lambda t: t[1])))
