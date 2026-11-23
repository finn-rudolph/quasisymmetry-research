"""Structure statistics of CORE10 (the symbolic stage-10 core of (AX)(i)), from the cluster JSON.

Per row: total degree, degree in the parameters (h0, g0, s0) and in the unknowns, number of terms, the number of
distinct unknown-monomials (the size of the row as a polynomial over Q[h0, g0, s0]), the largest parameter
coefficient, the fill of the dense support, the parity under the K55 sign symmetry; then whole-system tests:
the rank of the exponent-difference lattice (weighted homogeneity), the Bezout and mixed-volume-free bounds.
Run from the repository root: python3 rounds/R10/algorithms/core10_stats.py
Last updated 2026-11-23 17:54 by the algorithms assessor of round 10 (Claude Opus 5.5)
"""
import gzip, json, math
from collections import defaultdict

PATH = 'rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz'
d = json.load(gzip.open(PATH))
names = d['names']
V = d['stage10']['vars']
idx = [names.index(v) for v in V]
P = ['h0', 'g0', 's0']
U = [v for v in V if v not in P]
ip = [V.index(x) for x in P]
iu = [V.index(x) for x in U]
print('variables', V, '| parameters', P, '| unknowns', U)
print('pivots of the top-down elimination (variable, stage, pivot):')
for e in d['elim']:
    print('   ', e)

def rows(key):
    out = []
    for poly in d[key]['polys']:
        terms = []
        for ex, c in poly:
            e = tuple(ex[i] for i in idx)
            terms.append((e, int(c)))
        out.append(terms)
    return out

R = rows('stage10')
print('\nrow  tdeg  pdeg  udeg  terms  u-monos  max|pcoef terms|  fill(u)  K55-parity  maxbits')
diffs = []
alldense = 0
for k, t in enumerate(R):
    td = max(sum(e) for e, _ in t)
    pdeg = max(sum(e[i] for i in ip) for e, _ in t)
    udeg = max(sum(e[i] for i in iu) for e, _ in t)
    um = defaultdict(int)
    for e, _ in t:
        um[tuple(e[i] for i in iu)] += 1
    nu = len(um)
    dense_u = math.comb(udeg + len(iu), len(iu))
    odd = [V.index(x) for x in ('h0', 'g0', 's0', 's1v', 's2v', 'ni2')]
    par = set(sum(e[i] for i in odd) % 2 for e, _ in t)  # K55: h,g,s,s_j,ni odd; nr even
    bits = max(abs(c).bit_length() for _, c in t)
    print(f'{k:3d}  {td:4d}  {pdeg:4d}  {udeg:4d}  {len(t):5d}  {nu:6d}  {max(um.values()):8d}        {nu/dense_u:6.3f}  {sorted(par)}  {bits}')
    e0 = t[0][0]
    for e, _ in t[1:]:
        diffs.append([a - b for a, b in zip(e, e0)])

# rank of the exponent-difference lattice: number of independent weight vectors = n - rank
import fractions
def rank(M):
    M = [list(map(fractions.Fraction, r)) for r in M]
    r = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] != 0:
                piv = i; break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
# keep a sample of differences (rank saturates quickly)
import random
random.seed(1)
sample = random.sample(diffs, min(4000, len(diffs)))
print('\nexponent-difference rank (all rows, per-row homogeneity):', rank(sample), 'of', len(V),
      '-> weight vectors making every row weighted-homogeneous:', len(V) - rank(sample))
S9 = R[:5]
print('stage-9 rows: 5 in 5 unknowns; unknown-degrees', [max(sum(e[i] for i in iu) for e, _ in t) for t in S9],
      '; Bezout bound in the unknowns', math.prod(max(sum(e[i] for i in iu) for e, _ in t) for t in S9),
      '(the generic fibre has 536 points, M68)')
tot = sum(len(t) for t in R)
print('total terms', tot)
