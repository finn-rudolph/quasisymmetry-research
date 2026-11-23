# Last updated 2026-11-23 03:25 by M75 (Claude Fable 5.2)
"""M75 route 1: pointwise check of the linear criterion, independent of the fraction-free elimination of macelim.py.
At a point b = (r, z, A2) mod p: N(b) = the linearised matrix of mac.py (51 rows at stage 11), N_hi(b) = N(b) without
the three columns U1, U2, U3. rho(b) = rank N(b) - rank N_hi(b). rho(b) = 3 iff U1, U2, U3 are in the row space of N(b)
iff every solution Y of N(b) Y = 0 has U = 0: then NO background (A3, A4, ..) carries a kernel vector over b.
usage: rho.py Lmax p npts [mode]    mode: random | conic (points on 18 r^2 - 30 r - z + 16 = 0) | rm4 (r = -4)"""
import sys, random
sys.path.insert(0, 'swarm/M75')
import mac
from flint import nmod_mat
Lmax, p, npts = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
mode = sys.argv[4] if len(sys.argv) > 4 else 'random'
c3, order, N = mac.build(Lmax)
ucols = [k for k in order if not any(k[0])]
rnd = random.Random(11)
hist = {}
for t in range(npts):
    r, z, a2 = (rnd.randrange(1, p) for _ in range(3))
    if mode == 'conic': z = (18 * r * r - 30 * r + 16) % p
    if mode == 'rm4': r = p - 4
    M = nmod_mat(len(N), len(order), p); H = nmod_mat(len(N), len(order) - 3, p)
    hi = [k for k in order if k not in ucols]
    for i, (st, lab, row) in enumerate(N):
        for k, f in row.items():
            v = f(r, z, a2); v = (int(v.p) * pow(int(v.q), -1, p)) % p
            M[i, order.index(k)] = v
            if k in hi: H[i, hi.index(k)] = v
    key = (M.rank(), H.rank())
    hist[key] = hist.get(key, 0) + 1
print('rho check Lmax=%d p=%d mode=%s: %d points; (rank N, rank N_hi): count = %s; rho = 3 at %d points' % (
    Lmax, p, mode, npts, hist, sum(c for (a, b), c in hist.items() if a - b == 3)))
