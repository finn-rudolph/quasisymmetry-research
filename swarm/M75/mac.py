# Last updated 2026-11-23 02:30 by M75 (Claude Fable 5.2)
"""M75 route 1: the Macaulay-type linearisation of the v_s0 = 0 half on X41's chart. The scaled rows of stage <= Lmax
(m75lib) are polynomials in (r, z, A2) times monomials A3^i A4^j ... U_m; with every such monomial a new unknown the
system is LINEAR over Q[r, z, A2]: N(r, z, A2) Y = 0. A kernel vector U != 0 of the original system at any background
gives a nonzero Y (Y contains the three U_m themselves, as the monomials 1*U_m). So: rank N = #columns at a point
(r, z, A2) implies injectivity of the v_s0 = 0 half at every background with that A2 over that (r, z).
This script: builds N, prints its shape and its rank at random points mod p. usage: mac.py Lmax [p] [npts]"""
import sys, random
sys.path.insert(0, 'swarm/M75')
import m75lib
from flint import nmod_mat, fmpq_mpoly_ctx, Ordering
S = m75lib.SNAMES
def build(Lmax):
    ctx, rows = m75lib.scaled_matrix(Lmax)
    c3 = fmpq_mpoly_ctx.get(['r', 'z', 'A2'], ordering=Ordering.degrevlex)
    cols = {}; N = []
    for st, lab, ents in rows:
        row = {}
        for j, e in enumerate(ents):
            for m, c in e.to_dict().items():
                key = (tuple(int(x) for x in m[3:]), j)
                cols.setdefault(key, len(cols))
                row.setdefault(key, {})[tuple(int(x) for x in m[:3])] = c
        N.append((st, lab, {k: c3.from_dict(v) for k, v in row.items()}))
    order = sorted(cols, key=lambda k: (sum((i + 3) * 2 * e - e for i, e in enumerate(k[0])), k))
    return c3, order, N
if __name__ == '__main__':
    Lmax = int(sys.argv[1]); p = int(sys.argv[2]) if len(sys.argv) > 2 else 65521; npts = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    c3, order, N = build(Lmax)
    print('Lmax=%d: %d rows, %d columns (monomial in A3.. times U_m):' % (Lmax, len(N), len(order)))
    print('  ', ['%s*U%d' % ('*'.join('%s^%d' % (S[3 + i], e) for i, e in enumerate(k[0]) if e) or '1', k[1] + 1) for k in order])
    rnd = random.Random(5)
    for t in range(npts):
        pt = [rnd.randrange(1, p) for _ in range(3)]
        M = nmod_mat(len(N), len(order), p)
        for i, (st, lab, row) in enumerate(N):
            for k, f in row.items():
                v = f(*pt); M[i, order.index(k)] = (int(v.p) * pow(int(v.q), -1, p)) % p
        print('   point (r, z, A2) = %s mod %d: rank %d of %d columns' % (pt, p, M.rank(), len(order)))
