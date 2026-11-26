"""M101 prior-art check, test 3 (exact mod p, M40's engine via m63lib/m96lib, unchanged): why kappa_311 = kappa_131 = 0
at s = 0. At the orbits of degree <= maxdeg of a slice (h, g, s) mod p: for the target vectors e_311, e_131,
e_311 - e_131, e_302 - 3 e_122 (stage-9 rows of the odd system), the smallest level k such that the target lies in the
span of the odd columns of levels >= k (C restricted to o_k.. o_8; 9 = never). At s != 0 as a control.
usage (repository root): swarm/sw run M101 swarm/M101/prior/s0_k311.py p maxdeg h g s
Last updated 2026-11-26 13:25 by the prior-art checker of M101 (Claude Opus 5.5)
"""
import sys, os, time
sys.path.insert(0, os.path.join(os.getcwd(), 'swarm', 'M96'))
import m96lib as m  # noqa: E402
from m96lib import L, mp  # noqa: E402

p, maxdeg = int(sys.argv[1]), int(sys.argv[2])
h, g, s = sys.argv[3:6]
t0 = time.time()
sl = L.Slice(p, h, g, s, verbose=True)
cx = m.Ctx(sl)
for ob in sorted(sl.orbits, key=lambda o: o.deg):
    if ob.deg > maxdeg or ob.coords is None:
        continue
    K = ob.K
    J = cx.jet(ob, with_F=False)
    mat, cols, idx = J['mat'], J['cols'], J['idx']
    n = len(mat)

    def unit(*terms):
        v = [K(0)] * n
        for lab, c in terms:
            v[idx[lab]] += K(c)
        return v
    targets = {'e311': unit(('311', 1)), 'e131': unit(('131', 1)), 'e311-e131': unit(('311', 1), ('131', -1)),
               'e302-3e122': unit(('302', 1), ('122', -3))}
    out = {}
    for name, tv in targets.items():
        best = 9
        for k in range(8, 2, -1):
            sub = [j for j, c in enumerate(cols) if c.startswith('o') and int(c[1]) >= k]
            Cs = [[r[j] for j in sub] for r in mat]
            r0 = mp.rank_K(Cs, K)
            r1 = mp.rank_K([row + [tv[i]] for i, row in enumerate(Cs)], K)
            if r1 == r0:
                best = k
                break
        out[name] = best
    print('  orbit deg %d: rank C %d; smallest level k with target in span(o_k .. o_8): %s' % (ob.deg, J['rkC'], out),
          flush=True)
print('done (%.1fs)' % (time.time() - t0))
