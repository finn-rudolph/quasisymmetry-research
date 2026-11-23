# Last updated 2026-11-23 11:06 by M80 (Claude Opus 5.5)
"""Exact generic rank rho of A_K (A2-Macaulay rows A2^k row_i, k <= K, of M75's scaled N, swarm/M75/mac.py) over
Q(r, z): fraction-free elimination over Z[r, z] of ALL columns (row := a*row - b*pivot, a = piv/g != 0, rows divided by
the gcd of their entries; every division exact in fmpz_mpoly). Pivot rows are in echelon form (independent over
Q(r, z)); the operations keep the Q(r, z)-row space; at the end the pool is empty (asserted), so rho = #pivots.
Also: the U-columns (targets) are processed LAST, so the count before them is rho minus rank of the remainder.
usage: rho.py K [seed]"""
import sys, random, time
sys.path.insert(0, 'swarm/M75')
import mac
from math import lcm
from flint import fmpz_mpoly_ctx, Ordering, fmpz
K = int(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
c3, order, N = mac.build(11)
R = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.degrevlex)
kidx = {k: i for i, k in enumerate(order)}
uks = [kidx[k] for k in order if not any(k[0])]
base = []
for st, lab, row in N:
    ent = {}
    for k, f in row.items():
        for m, c in f.to_dict().items():
            m = tuple(int(x) for x in m)
            ent.setdefault((m[2], kidx[k]), {})[(m[0], m[1])] = c
    L = lcm(*[int(c.q) for f in ent.values() for c in f.values()])
    base.append({key: R.from_dict({mm: int(c * L) for mm, c in f.items()}) for key, f in ent.items()})
def clean(row):
    row = {k: f for k, f in row.items() if not f.is_zero()}
    if not row: return row
    vals = sorted(row.values(), key=lambda f: (f.total_degree(), len(f)))
    g = vals[0]
    for f in vals[1:]:
        if g.is_constant(): break
        g = g.gcd(f)
    if not g.is_constant(): row = {k: f / g for k, f in row.items()}
    return row
rows = []
for k in range(K + 1):
    for b in base: rows.append(clean({(ea + k, c): f for (ea, c), f in b.items()}))
rows = [r for r in rows if r]
t0 = time.time(); rnd = random.Random(seed)
allcols = sorted(set(k for r in rows for k in r))
targets = [c for c in allcols if c[0] == 0 and c[1] in uks]
nont = [c for c in allcols if c not in targets]; rnd.shuffle(nont)
npiv = 0; npiv_nont = None
for col in nont + targets:
    if col == targets[0]: npiv_nont = npiv
    cand = [(r[col].total_degree(), len(r[col]), len(r), i) for i, r in enumerate(rows) if col in r]
    if not cand: continue
    cand.sort(); prow = rows.pop(cand[0][3]); piv = prow[col]; npiv += 1
    new = []
    for r in rows:
        if col in r:
            c = r[col]; g = piv.gcd(c); a, b = piv / g, c / g
            ks = set(r) | set(prow); ks.discard(col)
            zero = R.from_dict({})
            r = clean({k: a * r.get(k, zero) - b * prow.get(k, zero) for k in ks})
        if r: new.append(r)
    rows = new
assert not rows, 'pool not empty'
print('K=%d seed=%d: %d Macaulay rows, %d columns; pivots: %d (of them %d in non-target columns, %d in the 3 target columns (0,U_m)); pool empty; rho = %d; %.1fs' % (
    K, seed, len(base) * (K + 1), len(allcols), npiv, npiv_nont, npiv - npiv_nont, npiv, time.time() - t0), flush=True)
