import sys, numpy as np, time
from flint import nmod_mpoly_ctx, Ordering
for f in sys.argv[1:]:
    Z = np.load(f); P = int(Z['P']); D = Z['D']
    ctx = nmod_mpoly_ctx.get(('h', 's'), P, Ordering.lex)
    p = ctx.from_dict({(int(a), int(b)): int(D[a, b]) for a, b in np.argwhere(D != 0)})
    t = time.time()
    c, fl = p.factor()
    print(f.split('/')[-1], 'factors (total degree, multiplicity):', sorted([(q.total_degree(), e) for q, e in fl], reverse=True), '%.1f s' % (time.time() - t), flush=True)
