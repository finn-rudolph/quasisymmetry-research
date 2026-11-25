"""M87 review: the w-initial forms of M60's plane core h0 = 3 on the rays inf_bounded and dil_inf; gcd of the x-free top forms. usage: inf_initial.py CORE3.pkl"""
import pickle, sys
import numpy as np
from flint import nmod_poly
D = pickle.load(open(sys.argv[1], 'rb')); p = D['p']; names = D['names']
def init(w):
    out = []
    for f in D['polys']:
        E = np.array(list(f.keys())); m = E @ np.array(w); sel = m == m.min()
        out.append({tuple(int(x) for x in e): f[tuple(int(x) for x in e)] for e in E[sel]})
    return out
for nm, w in [('inf_bounded', [0,0,0,0,0,-1,-1]), ('dil_inf', [-2,-2,-3,-2,-3,-1,-1])]:
    I = init(w)
    used = set(i for g in I for e in g for i in range(7) if e[i] and i < 5)
    print(nm, 'unknowns in initial forms:', [names[i] for i in sorted(used)], 'terms:', [len(g) for g in I][:12], '...')
    if nm == 'inf_bounded':
        # x-free: polynomial in t,u homogeneous; set t = 1 -> poly in u; gcd
        G = None; degs = []
        for g in I:
            assert all(sum(e[:5]) == 0 for e in g)
            c = {}
            for e, v in g.items(): c[e[6]] = (c.get(e[6], 0) + v) % p
            mx = max(c); P = nmod_poly([c.get(k, 0) for k in range(mx + 1)], p)
            mn = min(k for k in c if c[k]); degs.append((mn, mx))
            G = P if G is None else G.gcd(P)
        print('  (u-adic order, u-degree) per row, first 12:', degs[:12])
        print('  gcd of all 50 top forms (t = 1), as polynomial in u:', G)
        print('  its factors:', G.factor())
