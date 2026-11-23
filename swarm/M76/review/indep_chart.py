# Last updated 2026-11-23 10:02 by the referee of M76 (Claude Opus 5.5)
"""Referee's independent re-derivation of M76 Theorem B (theorem.md Sec. 5) with code written for the review (not
chart2_elim.py): the A2-Macaulay rows A2^k row_i (k <= K) of M75's scaled N (swarm/M75/mac.py, the footing M75's
referee rebuilt independently) as vectors over Z[r, z]; fraction-free elimination with PER-ROW factor sets (Lemma 2'),
the referee's column order (phase 1: every non-target column, all mixed and shuffled by the seed; phase 2 per target:
the other targets, then the target) and pivot rule (sparsest candidate row, then lowest total degree of the pivot
entry; seeds >= 10: random among the three best); every division exact (flint raises otherwise). Chart units r, r+8,
r+16, r-2, r-8, z are not recorded. Prints per target the final row's factor set (as total degrees); with
--json FILE the sets as strings. Then the factors common to all orders by a GCD test (not by string equality):
phi is common iff for every order some recorded factor psi has a non-constant gcd with phi.
usage: indep_chart.py K seeds [--json FILE]"""
import sys, random, time, json
sys.path.insert(0, 'swarm/M75')
import mac
from math import lcm
from flint import fmpz_mpoly_ctx, Ordering

K = int(sys.argv[1]); SEEDS = [int(x) for x in sys.argv[2].split(',')]
JS = sys.argv[sys.argv.index('--json') + 1] if '--json' in sys.argv else None
c3, order, N = mac.build(11)
R = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.lex)
r_, z_ = R.gens()
UNITS = [r_, r_ + 8, r_ + 16, r_ - 2, r_ - 8, z_]
keys = sorted(set(k for st, lab, row in N for k in row))
targets_keys = [k for k in keys if not any(k[0])]
assert len(targets_keys) == 3
base = []
for st, lab, row in N:
    ent = {}
    for k, f in row.items():
        for m, c in f.to_dict().items():
            m = tuple(int(x) for x in m)
            ent.setdefault((m[2], k), {})[(m[0], m[1])] = c
    L = lcm(*[int(c.q) for dd in ent.values() for c in dd.values()])
    base.append({key: R.from_dict({mm: int(c * L) for mm, c in dd.items()}) for key, dd in ent.items()})
POLY = {}
def is_unit(f):
    return f.is_constant() or any(f == u or f == -u for u in UNITS)
def clean(row, S):
    row = {k: f for k, f in row.items() if not f.is_zero()}
    if not row: return row, S
    g = None
    for f in row.values():
        g = f if g is None else g.gcd(f)
        if g == 1 or g == -1: break
    if g.is_constant():        # an integer content is a unit over Q: divide, record nothing
        return ({k: f / g for k, f in row.items()} if not (g == 1 or g == -1) else row), S
    new = set()
    for f, m in g.factor()[1]:
        if not is_unit(f):
            if f.leading_coefficient() < 0: f = -f
            POLY[str(f)] = f; new.add(str(f))
    return {k: f / g for k, f in row.items()}, S | frozenset(new)
def elim(rows, cols, rnd, seed):
    last = None
    for col in cols:
        cand = [(len(r), r[col].total_degree(), len(r[col]), i) for i, (r, S) in enumerate(rows) if col in r]
        if not cand: continue
        cand.sort(); i = cand[0][3] if seed < 10 else rnd.choice(cand[:3])[3]
        prow, PS = rows.pop(i); p = prow[col]; last = (col, prow, PS)
        new = []
        for r, S in rows:
            if col in r:
                c = r[col]; g = p.gcd(c); a, b = p / g, c / g
                ks = (set(r) | set(prow)) - {col}
                zero = R.from_dict({})
                r, S = clean({k: a * r.get(k, zero) - b * prow.get(k, zero) for k in ks}, S | PS)
            if r: new.append((r, S))
        rows = new
    return rows, last
targets = [(0, t) for t in targets_keys]
out = {}
print('chart (r, z), A2-Macaulay K=%d: %d rows, targets %s' % (K, len(base) * (K + 1), [t[1][1] for t in targets]), flush=True)
for seed in SEEDS:
    t0 = time.time(); rnd = random.Random(2000 + seed)
    rows = []
    for k in range(K + 1):
        for b in base:
            r, S = clean({(e + k, key): f for (e, key), f in b.items()}, frozenset())
            if r: rows.append((r, S))
    cols = sorted(set(c for r, S in rows for c in r) - set(targets)); rnd.shuffle(cols)
    rows, _ = elim(rows, cols, rnd, seed)
    assert all(set(r) <= set(targets) for r, S in rows)
    print('  seed %d: phase 1 done, %d rows left (%.0fs)' % (seed, len(rows), time.time() - t0), flush=True)
    for t in targets:
        oth = [c for c in targets if c != t]; rnd.shuffle(oth)
        _, last = elim([(dict(r), S) for r, S in rows], oth + [t], rnd, seed)
        col, prow, PS = last
        assert col == t and set(prow) == {t} and prow[t].is_constant() and not prow[t].is_zero(), ('no e_U', seed, t)
        out.setdefault('U%d' % (t[1][1] + 1), []).append(sorted(PS))
        print('    target U%d: final row = const * e_U; %d factors, total degrees %s' % (t[1][1] + 1, len(PS),
              sorted(POLY[f].total_degree() for f in PS)), flush=True)
    print('  seed %d done (%.0fs)' % (seed, time.time() - t0), flush=True)
for nm, sets in sorted(out.items()):
    com = [f for f in sets[0] if all(any(not POLY[f].gcd(POLY[h]).is_constant() for h in S) for S in sets[1:])]
    print('==> %s: factors of order 1 meeting a factor of every other order (gcd test), %d orders: %s' % (
        nm, len(sets), [f if POLY[f].total_degree() <= 4 else 'total degree %d' % POLY[f].total_degree() for f in com]), flush=True)
if JS: json.dump(out, open(JS, 'w'))
