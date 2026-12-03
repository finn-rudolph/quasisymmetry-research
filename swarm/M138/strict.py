"""M138: strict transform of a core60 pickle on a line through the origin: divide every generator by the largest
power of the line parameter t dividing it (t^e_j; every term of the stage-11 core has parameter degree >= 1, so the
whole unknown space lies over the origin).  On t != 0 the zero set is unchanged.  usage: strict.py CORE.pkl OUT.pkl"""
import sys, pickle
C = pickle.load(open(sys.argv[1], 'rb')); P = C['p']; names = C['names']; params = C['params']
assert params == ['t'], params
it = names.index('t')
polys, es = [], []
for poly in C['polys']:
    d = {e: c for e, c in poly.items() if c % P}
    e0 = min(e[it] for e in d)
    es.append(e0)
    polys.append({tuple(x - (e0 if i == it else 0) for i, x in enumerate(e)): c for e, c in d.items()})
D = dict(C); D['polys'] = polys; D['meta'] = dict(C.get('meta', {})); D['meta']['strict'] = es
pickle.dump(D, open(sys.argv[2], 'wb'))
print('divided by t^e, e =', es, '; sum', sum(es), 'max', max(es))
