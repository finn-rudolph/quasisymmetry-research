"""Self-similar (homothetic) solutions of the line system: lambda = Lam/x, gamma_m = Gam_m / x^(m-1).

Every generator T^k_p, D^k_p of the line system (M25 tower.generators, exact over Q) is weighted homogeneous, so on the
ansatz it is (a polynomial in the constants) / x^weight.  Output: the polynomial system in the constants
(Lam, Lamb, G3, K3, G5, K5, ...) (complexified: Lamb, K_m are the conjugates), written for Singular and msolve."""
import sys, os, time, pickle
sys.path.insert(1, 'swarm/M25')
from math import factorial
from flint import fmpq_mpoly_ctx, fmpq, Ordering
from tower import generators
L = int(sys.argv[1]) if len(sys.argv) > 1 else 9
t0 = time.time()
R, S, gens = generators(L)
print('generators through stage', L, ':', len(gens), '(%.1fs)' % (time.time() - t0), flush=True)
ms = list(range(3, L + 1, 2))
cn = ['Lam', 'Lamb'] + [pre + str(m) for m in ms for pre in ('G', 'K')]
C = fmpq_mpoly_ctx.get(cn, Ordering.degrevlex)
cg = dict(zip(cn, C.gens()))
imgs = []
for n in R.names:
    if n[0] in 'LM':
        j = int(n[1:])
        imgs.append((cg['Lam'] if n[0] == 'L' else cg['Lamb']) * ((-1) ** j * factorial(j)))
    else:
        m, j = [int(v) for v in n[1:].split('_')]
        imgs.append(cg[n[0] + str(m)] * ((-1) ** j * factorial(m + j - 2) // factorial(m - 2)))
out = {}
for g in gens:
    f = g['f'].compose(*imgs, ctx=C)
    out[g['name']] = f
    print('  %-8s stage %d: %5d terms -> %4d terms, degree %d' % (g['name'], g['stage'], len(g['f']), len(f), f.total_degree() if not f.is_zero() else -1), flush=True)
pickle.dump({'names': cn, 'polys': {k: v.to_dict() for k, v in out.items()}}, open('swarm/M27/runs/selfsim_L%d.pkl' % L, 'wb'))
print('saved (%.1fs)' % (time.time() - t0))
