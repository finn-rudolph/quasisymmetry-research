"""M46: basic facts on the symbolic stage-10 core (19 polynomials): B-degrees, term counts of the layers, joint
homogeneity of the B-tops in all 8 variables, B-degrees attained at p0, s-degrees.  Exact."""
import time
from m46lib import load_core, layers, bdeg, specialise, P0, B
t0 = time.time()
F = load_core()
print('loaded %d polys %.1fs' % (len(F), time.time() - t0))
for j, q in enumerate(F):
    d, lay = layers(q)
    top = lay[0]
    # joint degree of each term of the B-top in (p, x) with weights 1
    jd = {sum(e) + sum(a) for e, cp in top.items() for a in cp}
    # joint degree for every layer
    jdl = {k: sorted({sum(e) + sum(a) for e, cp in L.items() for a in cp}) for k, L in sorted(lay.items())[:4]}
    sp = specialise(q, P0)
    d0 = max(bdeg(e) for e in sp)
    top0 = {e for e in sp if bdeg(e) == d0}
    print(j, 'bdeg', d, 'at p0', d0, 'xmons', len(q), 'top xmons', len(top), 'top at p0', len(top0),
          'x-supp same at p0', len(sp) == len(q), 'joint deg of top', sorted(jd), 'layers 0-3', jdl,
          'nlayers', len(lay), 'kmax', max(lay))
