"""bivariate D mod p from bp_*.npz files: guard part h^a s^b, total degree, pairwise gcd and its factors"""
import sys, numpy as np, time
from flint import nmod_mpoly_ctx, Ordering
files = sys.argv[1:]
Ds = []
for f in files:
    Z = np.load(f)
    P = int(Z['P']); D = Z['D']
    ctx = nmod_mpoly_ctx.get(('h', 's'), P, Ordering.lex)
    d = {(int(a), int(b)): int(D[a, b]) for a, b in np.argwhere(D != 0)}
    amin = min(a for a, b in d); bmin = min(b for a, b in d)
    Dp = ctx.from_dict({(a - amin, b - bmin): c for (a, b), c in d.items()})
    tot = max(a + b for a, b in d) - amin - bmin
    print(f.split('/')[-2], 'P', P, 'guard h^%d s^%d' % (amin, bmin), "D' bidegree", Dp.degrees(), 'total', tot, 'terms', len(Dp), flush=True)
    Ds.append((f.split('/')[-2], Dp))
for i in range(len(Ds)):
    for j in range(i + 1, len(Ds)):
        t = time.time()
        g = Ds[i][1].gcd(Ds[j][1])
        fac = g.factor()[1] if g.total_degree() > 0 else []
        print('gcd(%s, %s): total degree %d, %.1f s' % (Ds[i][0], Ds[j][0], g.total_degree(), time.time() - t), flush=True)
        for q, e in fac:
            print('    factor^%d: %s' % (e, str(q)[:200]))
