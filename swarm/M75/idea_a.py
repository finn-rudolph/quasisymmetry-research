# Last updated 2026-11-23 03:20 by M75 (Claude Fable 5.2)
"""M75, Idea A (test only): the monomial linearisation for the NORMALIZED system (v_s0 = 1). Rows of stage <= 11 of
X41's reduction WITH the s0 column, scaled; unknowns Y+ = (monomial in A3..A7) * {1, U1, U2, U3} over b = (r, z, A2);
the monomial 1 * 1 is the constant. A normalized resonance over b gives a vector (1, Y+) in the kernel of N+(b), so
it needs: e_const NOT in the row space of N+(b), i.e. rank N+(b) = rank (N+(b) without the constant column).
Prints the two ranks at random b mod p and at given points (r z A2 triples). usage: idea_a.py p npts [r z A2 ...]"""
import sys, random
sys.path.insert(0, 'swarm/M75')
import m75lib
from flint import nmod_mat, fmpq_mpoly_ctx, Ordering
p, npts = int(sys.argv[1]), int(sys.argv[2])
pts = [tuple(int(x) % p for x in sys.argv[3 + 3 * i: 6 + 3 * i]) for i in range((len(sys.argv) - 3) // 3)]
COLS = ['s0'] + m75lib.UCOLS
ctx, rows = m75lib.scaled_matrix(11, COLS)
c3 = fmpq_mpoly_ctx.get(['r', 'z', 'A2'], ordering=Ordering.degrevlex)
cols = {}; N = []
for st, lab, ents in rows:
    row = {}
    for j, e in enumerate(ents):
        for m, c in e.to_dict().items():
            key = (tuple(int(x) for x in m[3:]), j)
            cols.setdefault(key, len(cols))
            row.setdefault(key, {})[tuple(int(x) for x in m[:3])] = c
    N.append({k: c3.from_dict(v) for k, v in row.items()})
order = sorted(cols)
const = (tuple([0] * 6), 0)
assert const in cols
print('normalized linearisation: %d rows, %d monomial unknowns (constant included)' % (len(N), len(order)))
def ranks(pt):
    M = nmod_mat(len(N), len(order), p); H = nmod_mat(len(N), len(order) - 1, p)
    rest = [k for k in order if k != const]
    for i, row in enumerate(N):
        for k, f in row.items():
            v = f(*pt); v = (int(v.p) * pow(int(v.q), -1, p)) % p
            M[i, order.index(k)] = v
            if k != const: H[i, rest.index(k)] = v
    return M.rank(), H.rank()
rnd = random.Random(3); hist = {}
for t in range(npts):
    k = ranks([rnd.randrange(1, p) for _ in range(3)]); hist[k] = hist.get(k, 0) + 1
print('random b mod %d: (rank N+, rank without the constant column): count = %s' % (p, hist))
for pt in pts: print('point (r, z, A2) = %s mod %d: ranks %s' % (pt, p, ranks(pt)))
