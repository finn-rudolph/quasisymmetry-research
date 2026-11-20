"""M60: search integer weights w (unknowns in 1..B, parameters weight 1) for a core: report weight vectors for which
every unknown occurs in some weighted top form, sorted by (max weighted degree, sum of weighted degrees).
usage: wsearch60.py CORE.pkl [B] [PB]   (PB: parameter weights range 1..PB, default 1)"""
import sys, pickle, itertools
import numpy as np
D = pickle.load(open(sys.argv[1], 'rb')); B = int(sys.argv[2]) if len(sys.argv) > 2 else 6
PB = int(sys.argv[3]) if len(sys.argv) > 3 else 1
names, pars = D['names'], D['params']
xi = [i for i, n in enumerate(names) if n not in pars]; pi = [names.index(q) for q in pars]
polys = []
for P in D['polys']:
    g = {}
    for m in P:
        g[tuple(int(m[i]) for i in xi + pi)] = 1
    E = np.array(list(g.keys()), dtype=np.int64)
    polys.append(E)
Wx = list(itertools.product(range(1, B + 1), repeat=len(xi)))
Wp = list(itertools.product(range(1, PB + 1), repeat=len(pi)))
W = np.array([a + b for a in Wx for b in Wp])      # (nw, nx + np)
nw = len(W)
maxd = np.zeros(nw, int); sumd = np.zeros(nw, int); cover = np.zeros((nw, len(xi)), bool)
CH = 2048
for E in polys:
    Ex = (E[:, :len(xi)] > 0).astype(np.int32)
    for c0 in range(0, nw, CH):
        wd = W[c0:c0 + CH] @ E.T               # (chunk, nterms)
        top = wd.max(axis=1)
        maxd[c0:c0 + CH] = np.maximum(maxd[c0:c0 + CH], top); sumd[c0:c0 + CH] += top
        at = (wd == top[:, None]).astype(np.int32)
        cover[c0:c0 + CH] |= (at @ Ex) > 0
ok = cover.all(axis=1)
idx = np.where(ok)[0]
print('%d of %d weight vectors put every unknown %s into some top form' % (len(idx), nw, [names[i] for i in xi]))
best = sorted(idx, key=lambda k: (maxd[k], sumd[k]))[:12]
for k in best:
    print('w=%s maxdeg %d sumdeg %d' % (dict(zip([names[i] for i in xi + pi], W[k].tolist())), maxd[k], sumd[k]))
k1 = np.where((W == 1).all(axis=1))[0][0]
print('standard: maxdeg %d sumdeg %d cover %s' % (maxd[k1], sumd[k1], cover[k1].tolist()))
