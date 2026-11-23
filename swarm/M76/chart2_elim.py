# Last updated 2026-11-23 09:11 by M76 (Claude Opus 5.5)
"""Part B: K77 on X41's chart with (r, z) as parameters and A2 linearised (Macaulay rows A2^k row_i, k <= K) of
M75's scaled N (swarm/M75/mac.py, 51 x 29, stage <= 11). Fraction-free elimination over Z[r, z] (fmpz_mpoly),
phase 1 all columns but the targets (0, U_m), phase 2 per target; PER-ROW factor sets (uelim3.py): the set of a
target is that of its final row. Units of the chart (not recorded): r, r+8, r+16, r-2, r-8, z.
If no irreducible factor is common to the final sets of all eliminations of U_m, the points (r0, z0) of the chart at
which the hypothesis of Prop. 1 for U_m can fail at some A2 form a FINITE set (no common factor => the common zero
set of the multipliers has dimension <= 0).  usage: chart2_elim.py K seeds   (writes scratch/chart2_K<K>_<seeds>.json)"""
import sys, random, time, json
sys.path.insert(0, 'swarm/M75')
import mac
from math import lcm
from flint import fmpz_mpoly_ctx, Ordering, fmpz
K = int(sys.argv[1]); SEEDS = [int(x) for x in sys.argv[2].split(',')]
c3, order, N = mac.build(11)
R = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.degrevlex)
kidx = {k: i for i, k in enumerate(order)}
uks = [kidx[k] for k in order if not any(k[0])]
r_, z_ = R.gens()
UNITS = {str(f) for f in (r_, r_ + 8, r_ + 16, r_ - 2, r_ - 8, z_)}
base = []
for st, lab, row in N:
    ent = {}
    for k, f in row.items():
        for m, c in f.to_dict().items():
            m = tuple(int(x) for x in m)
            ent.setdefault((m[2], kidx[k]), {})[(m[0], m[1])] = c
    L = lcm(*[int(c.q) for f in ent.values() for c in f.values()])
    base.append({key: R.from_dict({mm: int(c * L) for mm, c in f.items()}) for key, f in ent.items()})
DEG = {}
def norm(f):
    if f.leading_coefficient() < 0: f = -f
    return f
def clean(row, S=frozenset()):
    row = {k: f for k, f in row.items() if not f.is_zero()}
    if not row: return row, S
    vals = sorted(row.values(), key=lambda f: (f.total_degree(), len(f)))
    g = vals[0]
    for f in vals[1:]:
        if g.is_constant(): break
        g = g.gcd(f)
    if g.is_constant():
        c = fmpz(0)
        for f in row.values():
            for co in f.to_dict().values(): c = c.gcd(co) if c else abs(co)
            if c == 1: break
        if c > 1: row = {k: f / c for k, f in row.items()}
        return row, S
    new = set()
    for f, mult in g.factor()[1]:
        if f.is_constant(): continue
        f = norm(f); sf = str(f)
        if sf not in UNITS: new.add(sf); DEG[sf] = f.total_degree()
    row = {k: f / g for k, f in row.items()}
    return row, S | frozenset(new)
def elim(rows, order_, rnd, seed):
    last = None
    for col in order_:
        cand = [(r[col].total_degree(), len(r[col]), len(r), i) for i, (r, S) in enumerate(rows) if col in r]
        if not cand: continue
        cand.sort()
        pick = cand[0] if seed == 0 else (rnd.choice(cand[:4]) if seed < 100 else rnd.choice(cand))
        prow, PS = rows.pop(pick[3]); piv = prow[col]; last = (col, prow, PS)
        new = []
        for r, S in rows:
            if col in r:
                c = r[col]; g = piv.gcd(c); a, b = piv / g, c / g
                ks = set(r) | set(prow); ks.discard(col)
                zero = R.from_dict({})
                r, S = clean({k: a * r.get(k, zero) - b * prow.get(k, zero) for k in ks}, S | PS)
            if r: new.append((r, S))
        rows = new
    return rows, last
def macaulay():
    rows = []
    for k in range(K + 1):
        for b in base: rows.append(({(ea + k, c): f for (ea, c), f in b.items()}, frozenset()))
    return rows
targets = [(0, u) for u in uks]
names = ['U%d' % (order[u][1] + 1) for u in uks]
print('chart (r, z), A2-Macaulay K=%d: %d rows; targets %s' % (K, len(base) * (K + 1), names), flush=True)
out = {'K': K, 'runs': []}
for seed in SEEDS:
    t1 = time.time(); rnd = random.Random(seed)
    rows = [clean(r, S) for r, S in macaulay()]
    allcols = sorted(set(k for r, S in rows for k in r))
    nont = [c for c in allcols if c not in targets]
    rnd.shuffle(nont)
    nont.sort(key=lambda c: c[1] in uks)
    rows, _ = elim(rows, nont, rnd, seed)
    assert all(set(r) <= set(targets) for r, S in rows)
    print('  seed %d: phase 1 done, %d rows left; %.1fs' % (seed, len(rows), time.time() - t1), flush=True)
    for t, nm in zip(targets, names):
        oth = [c for c in targets if c != t]; rnd.shuffle(oth)
        rr, last = elim([(dict(r), S) for r, S in rows], oth + [t], rnd, seed)
        ok = last is not None and last[0] == t and set(last[1]) == {t} and last[1][t].is_constant()
        fac = sorted(last[2]) if last is not None else []
        out['runs'].append({'seed': seed, 'target': nm, 'last_row_e_u': ok, 'factors': {f: 1 for f in fac}})
        print('    target %s: last row e_U: %s; %d non-unit factors, total degrees %s' % (nm, ok, len(fac), sorted(DEG[f] for f in fac)), flush=True)
    json.dump(out, open('swarm/M76/scratch/chart2_K%d_%s.json' % (K, '-'.join(map(str, SEEDS))), 'w'), indent=1)
    print('  seed %d done; %.1fs' % (seed, time.time() - t1), flush=True)
for nm in names:
    ss = [set(r['factors']) for r in out['runs'] if r['target'] == nm]
    com = set.intersection(*ss) if ss else set()
    print('==> %s: factors common to all %d eliminations: %s' % (nm, len(ss), sorted((DEG[f], f[:100]) for f in com)), flush=True)
