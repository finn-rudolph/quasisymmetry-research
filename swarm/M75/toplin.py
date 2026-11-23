# Last updated 2026-11-23 03:20 by M75 (Claude Fable 5.2)
"""M75: how the background a_(w-4) enters the RAW linearisation J at stage w (qexp's J, swarm/X41/prior/runs/J_L11.json.gz;
no reduction): for every raw row of stage w, the coefficient of a_(w-4) (degree 1) in each normal column, as a
polynomial in (h0, g0) (and lower a's, if any). Prints the columns involved: at every stage 6..11 only s0, s1v, nr2, ni2 (exact, read off the raw J), linearly
for w >= 7. It also tests a guess of mine, that the coefficient vector on (s1v, nr2, ni2) is proportional to
(3, -20 h0, 2) in every row: FALSE (true in 3-4 rows per stage only); the single linear form lambda(v) of theorem.md
Sec. 3 appears only after X41's elimination of the high normals and ni2. usage: toplin.py"""
import sys
sys.path.insert(0, '.'); sys.path.insert(0, 'swarm/X41/prior')
import jrank
from flint import fmpq_mpoly_ctx, Ordering, fmpq
par, cols, rows = jrank.load(11)
ctx = fmpq_mpoly_ctx.get(par, ordering=Ordering.degrevlex)
h0 = ctx.gens()[0]
for w in range(6, 12):
    top = 'a%dv' % (w - 4)
    if top not in par: continue
    k = par.index(top)
    nrows = 0; ok = 0; colset = set(); bad = []; deg2 = False
    for st, lab, r in rows:
        if st != w: continue
        co = {}
        for c, terms in r.items():
            d = {}
            for e, v in terms:
                if e[k] == 1: d[e[:k] + (0,) + e[k+1:]] = fmpq(v.numerator, v.denominator)
                if e[k] > 1: deg2 = True
            if d: co[c] = ctx.from_dict(d)
        if not co: continue
        nrows += 1; colset |= set(co)
        z = 0 * h0
        a, b, c2 = co.get('s1v', z), co.get('nr2', z), co.get('ni2', z)
        if (2 * a - 3 * c2).is_zero() and (b + 10 * h0 * c2).is_zero() and set(co) <= {'s0', 's1v', 'nr2', 'ni2'}: ok += 1
        else: bad.append((lab, {c: str(f)[:60] for c, f in co.items()}))
    print('stage %d, background %s: %d rows contain it; columns %s; proportional to (3, -20 h0, 2) on (s1v, nr2, ni2): %d of %d' % (
        w, top, nrows, sorted(colset), ok, nrows) + ("; degree >= 2 occurs" if deg2 else ""))
    for x in bad[:3]: print('    not proportional:', x)
