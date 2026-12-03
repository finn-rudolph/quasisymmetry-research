import pickle, numpy as np, sys
C = pickle.load(open(sys.argv[1], 'rb')); names = C['names']; params = C['params']
unk = [x for x in names if x not in params]
pid = [names.index(x) for x in params]; uid = [names.index(x) for x in unk]
w = np.array([3,2,4,3,5,1])
print('unknowns', unk, '+ param degree; weights', w)
for j, poly in enumerate(C['polys']):
    S = np.array(sorted(set(tuple(e[i] for i in uid) + (sum(e[i] for i in pid),) for e in poly)))
    d = S @ w
    pmin, pmax = S[:, -1].min(), S[:, -1].max()
    top = S[d == d.max()]; bot = S[d == d.min()]
    ud = S[:, :-1] @ w[:-1]
    print('g%-2d terms %6d top %2d bot %2d | param deg %2d..%2d | unknown wdeg %2d..%2d | top e.g. %s | bot e.g. %s' % (j, len(poly), d.max(), d.min(), pmin, pmax, ud.min(), ud.max(), top[0].tolist(), bot[0].tolist()))
