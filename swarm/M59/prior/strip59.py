"""D' = D / (h^a s^b), then divide by the shared curve C7 (as often as it divides), save P, D for res_modp.py
usage: strip59.py IN.npz OUT.npz"""
import sys, numpy as np
from flint import nmod_mpoly_ctx, Ordering
Z = np.load(sys.argv[1]); P = int(Z['P']); D = Z['D']
ctx = nmod_mpoly_ctx.get(('h', 's'), P, Ordering.lex)
h, s = ctx.gens()
d = {(int(a), int(b)): int(D[a, b]) for a, b in np.argwhere(D != 0)}
amin = min(a for a, b in d); bmin = min(b for a, b in d)
Dp = ctx.from_dict({(a - amin, b - bmin): c for (a, b), c in d.items()})
inv = lambda x: pow(x, -1, P)
C = [3 * h - 4 * s, 4 * h + 3 * s, 32 * h**5 + 32 * h**3 + 48 * h**2 * s + 3 * s]
mult = []
for c in C:
    k = 0
    while True:
        q, r = divmod(Dp, c)
        if r != 0:
            break
        Dp = q; k += 1
    mult.append(k)
dd = Dp.to_dict()
A = np.zeros((max(a for a, b in dd) + 1, max(b for a, b in dd) + 1), dtype=np.int64)
for (a, b), c in dd.items():
    A[a, b] = int(c)
np.savez(sys.argv[2], P=P, D=A)
print(sys.argv[1].split('/')[-2], 'guard h^%d s^%d' % (amin, bmin), 'C7 multiplicities', mult, "D'' bidegree", Dp.degrees(), 'total', Dp.total_degree(), 'terms', len(Dp))
