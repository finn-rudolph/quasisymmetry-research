# Last updated 2026-11-23 13:41 by the referee of M80 (Claude Opus 5.5)
"""Referee's own exact rank of A_2 over Q(r, z) (second code for M80's rho = 96; an UPPER bound included).
A_2 = rows A2^k row_i (k <= 2) of M75's N (mac.build(11)), entries cleared to Z[r, z] row by row. Elimination
column by column (ref_rho.py: natural order, pivot = the row with the fewest terms; ref_rho2.py: columns shuffled
by a seed, the three targets last, pivot = the row whose pivot entry is smallest by (total degree, length)), update
rho -> a rho - b pi with a = piv/g, b = c/g (g = gcd(piv, c)), then every row
divided by the gcd of its entries over Z[r, z] (exact division; a nonzero constant factor a keeps the Q(r, z)-span of
the remaining rows and the pivots). Zero rows dropped. rank = number of pivots when no row is left.
usage: ref_rho2.py [seed]   (ref_rho2: columns shuffled by the seed, the three targets last; pivot = smallest
entry by (total degree, length))"""
import sys, time
sys.path.insert(0, 'swarm/M75')
import mac
from math import lcm
from flint import fmpz_mpoly_ctx, Ordering
T0 = time.time()
c3, order, N = mac.build(11)
R = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.lex)
kidx = {k: i for i, k in enumerate(order)}
def content_free(row):
    row = {j: f for j, f in row.items() if not f.is_zero()}
    if not row: return row
    g = None
    for f in row.values():
        g = f if g is None else g.gcd(f)
        if g.is_constant() and abs(int(g.leading_coefficient())) == 1: break
    return {j: f / g for j, f in row.items()} if not (g.is_constant() and abs(int(g.leading_coefficient())) == 1) else row
rows = []
for k in range(3):
    for st, lab, row in N:
        ent = {}
        for key, f in row.items():
            for m, c in f.to_dict().items():
                a, b, e = (int(t) for t in m)
                ent.setdefault((e + k) * len(order) + kidx[key], {})[(a, b)] = c
        den = lcm(*[int(c.q) for d in ent.values() for c in d.values()])
        rows.append(content_free({j: R.from_dict({m: int(c * den) for m, c in d.items()}) for j, d in ent.items()}))
rows = [r for r in rows if r]
cols = sorted({j for r in rows for j in r})
import random
uks = [kidx[k] for k in order if not any(k[0])]
tg = [c for c in cols if c in uks]
nt = [c for c in cols if c not in uks]
random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 11).shuffle(nt)
cols = nt + tg   # targets (0, U_m) last, other columns shuffled
npiv = 0
for c in cols:
    cand = [i for i, r in enumerate(rows) if c in r]
    if not cand: continue
    ip = min(cand, key=lambda i: (rows[i][c].total_degree(), len(rows[i][c]), len(rows[i])))
    P = rows.pop(ip); piv = P[c]; npiv += 1
    out = []
    for r in rows:
        if c in r:
            g = piv.gcd(r[c]); a = piv / g; b = r[c] / g
            new = {}
            for j in set(r) | set(P):
                if j == c: continue
                v = a * r[j] if j in r else None
                if j in P: v = (v - b * P[j]) if v is not None else -b * P[j]
                if not v.is_zero(): new[j] = v
            r = content_free(new)
        if r: out.append(r)
    rows = out
assert not rows
print('A_2: 153 rows, %d non-empty columns; rank over Q(r, z) = %d (referee code: shuffled columns, targets last, smallest pivot entry '
      'row); %.1fs' % (len(cols), npiv, time.time() - T0))
