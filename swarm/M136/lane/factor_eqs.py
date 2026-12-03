"""M136: factor the stratum equations at the top (mod p) -- a reducible equation splits the stratum into cheaper cases."""
import pickle, sys, time
from flint import nmod_mpoly_ctx
eq = pickle.load(open(sys.argv[1], 'rb'))
names = eq['names']; p = int(sys.argv[2])
ctx = nmod_mpoly_ctx.get(names, modulus=p)
for lb, f in zip(eq['labels'], eq['eqs']):
    if lb not in sys.argv[3].split(','):
        continue
    F = ctx.from_dict(f)
    t = time.time()
    c, fs = F.factor()
    print('%s (%d terms, deg %d): %d factor(s): %s  [%.1fs]' % (lb, len(F), F.total_degree(), len(fs),
          [(len(g), g.total_degree(), e) for g, e in fs], time.time() - t), flush=True)
