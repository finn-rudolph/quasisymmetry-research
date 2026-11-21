# Last updated 2026-11-21 08:32 by the brief writer of X38 (Claude Opus 5.5)
"""Upper bounds for the t-degree of det A_s (the pivot system of a cert_line.py structure): the sum over rows of the
largest t-degree in the row, the same over columns, and the minimum.  Also: how many cofactors and which polynomials the
pivot unknowns use, and the x-degree range of the pivot monomials.
usage: degbound.py SYS STRUCT"""
import sys
from collections import Counter
sys.path.insert(0, 'swarm/M53')
from cert_line import load_struct

S, polys, st, piv_unk, ent, one, n = load_struct(sys.argv[1], sys.argv[2])
rmax, cmax = [0] * n, [0] * n
for r, c, tp in ent:
    k = max(tp)
    rmax[r] = max(rmax[r], k)
    cmax[c] = max(cmax[c], k)
print('n', n, 'entries', len(ent), 'row bound', sum(rmax), 'column bound', sum(cmax), '-> deg det <=',
      min(sum(rmax), sum(cmax)))
print('pivot unknowns per polynomial:', sorted(Counter(i for i, m in piv_unk).items()))
print('cofactor x-degrees:', sorted(Counter(sum(m) for i, m in piv_unk).items()))
print('row (monomial) x-degrees:', sorted(Counter(sum(m) for m in st['pivot_monomials']).items()))
