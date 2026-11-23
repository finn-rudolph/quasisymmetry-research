# Last updated 2026-11-23 08:51 by M76 (Claude Opus 5.5)
"""Part B: K77 over Q[r] on X41's chart. M75's scaled N (swarm/M75/mac.py: 51 rows x 29 columns over Q[r, z, A2],
stage <= 11, U = (U1, U2, U3)); Macaulay rows z^j A2^k row_i (j <= KZ, k <= KA) as vectors over Z[r] indexed by
(z-power, A2-power, Y-key). Phase 1: fraction-free elimination of every column except the targets (0, 0, U_m);
phase 2 per target: the other targets, then the target (last row must be const * e). Recorded: irreducible factors of
every removed content (Lemma 2 of theorem.md with R = Q[r]); r, r+8, r+16, r-2, r-8 are units of the chart.
If c(r) e_(0,0,Um) is in the span, Prop. 1's hypothesis for U_m holds at every (r0, z0, A2_0) with c(r0) != 0
(z0 = 0 included).  usage: chart_elim.py KZ KA seeds   (writes scratch/chart_KZ<KZ>_KA<KA>_<seeds>.json)"""
import sys, random, time, json
sys.path.insert(0, 'swarm/M75')
import mac
from math import lcm
from flint import fmpz_poly
KZ = int(sys.argv[1]); KA = int(sys.argv[2]); SEEDS = [int(x) for x in sys.argv[3].split(',')]
c3, order, N = mac.build(11)
kidx = {k: i for i, k in enumerate(order)}
uks = [kidx[k] for k in order if not any(k[0])]
base_rows = []
for st, lab, row in N:
    ent = {}
    for k, f in row.items():
        for m, c in f.to_dict().items():
            m = tuple(int(x) for x in m)
            ent.setdefault((m[1], m[2], kidx[k]), {})[m[0]] = c
    L = lcm(*[int(c.q) for f in ent.values() for c in f.values()])
    base_rows.append({key: {i: int(c * L) for i, c in f.items()} for key, f in ent.items()})
UNITS = {str(fmpz_poly(c)) for c in ([0, 1], [8, 1], [16, 1], [-2, 1], [-8, 1])}
DEG = {}
def macaulay():
    rows = []
    for j in range(KZ + 1):
        for k in range(KA + 1):
            for b in base_rows:
                row = {}
                for (ez, ea, c), f in b.items():
                    cs = [0] * (max(f) + 1)
                    for i, v in f.items(): cs[i] = v
                    row[(ez + j, ea + k, c)] = fmpz_poly(cs)
                rows.append(row)
    return rows
def make_clean(C):
    def clean(row):
        row = {k: f for k, f in row.items() if f != 0}
        if not row: return row
        vals = sorted(row.values(), key=lambda f: (f.degree(), abs(int(f[f.degree()])).bit_length()))
        g = vals[0]
        for f in vals[1:]:
            if g.degree() == 0 and abs(int(g[0])) == 1: break
            g = g.gcd(f)
        if g.degree() > 0 or abs(int(g[0])) != 1:
            if g.degree() > 0:
                for f, mult in g.factor()[1]:
                    if f.degree() > 0: C[str(f)] = C.get(str(f), 0) + mult; DEG[str(f)] = f.degree()
            row = {k: f // g for k, f in row.items()}
        return row
    return clean
def elim(rows, order_, rnd, seed, clean):
    last = None
    for col in order_:
        cand = [(r[col].degree(), abs(int(r[col][r[col].degree()])).bit_length(), len(r), i) for i, r in enumerate(rows) if col in r]
        if not cand: continue
        cand.sort()
        pick = cand[0] if seed == 0 else (rnd.choice(cand[:4]) if seed < 100 else rnd.choice(cand))
        prow = rows.pop(pick[3]); piv = prow[col]; last = (col, prow)
        new = []
        for r in rows:
            if col in r:
                c = r[col]; g = piv.gcd(c); a, b = piv // g, c // g
                ks = set(r) | set(prow); ks.discard(col)
                r = clean({k: a * r.get(k, fmpz_poly([])) - b * prow.get(k, fmpz_poly([])) for k in ks})
            if r: new.append(r)
        rows = new
    return rows, last
targets = [(0, 0, u) for u in uks]
names = ['U%d' % (order[u][1] + 1) for u in uks]
print('chart KZ=%d KA=%d: %d Macaulay rows; targets %s' % (KZ, KA, len(base_rows) * (KZ + 1) * (KA + 1), names), flush=True)
out = {'KZ': KZ, 'KA': KA, 'runs': []}
for seed in SEEDS:
    t1 = time.time(); rnd = random.Random(seed); C1 = {}
    clean = make_clean(C1)
    rows = [clean(r) for r in macaulay()]
    allcols = sorted(set(k for r in rows for k in r))
    nont = [c for c in allcols if c not in targets]
    rnd.shuffle(nont)
    nont.sort(key=lambda c: c[2] in uks)
    rows, _ = elim(rows, nont, rnd, seed, clean)
    assert all(set(r) <= set(targets) for r in rows)
    print('  seed %d: phase 1 done, %d rows left, %d factors (non-unit degrees %s); %.1fs' % (seed, len(rows), len(C1),
          sorted(DEG[f] for f in C1 if f not in UNITS), time.time() - t1), flush=True)
    for t, nm in zip(targets, names):
        C2 = dict(C1); cl2 = make_clean(C2)
        oth = [c for c in targets if c != t]; rnd.shuffle(oth)
        rr, last = elim([dict(r) for r in rows], oth + [t], rnd, seed, cl2)
        ok = last is not None and last[0] == t and set(last[1]) == {t} and last[1][t].degree() == 0
        out['runs'].append({'seed': seed, 'target': nm, 'last_row_e_u': ok, 'factors': {f: m for f, m in C2.items() if f not in UNITS}})
        print('    target %s: last row e_U: %s; %d non-unit factors' % (nm, ok, len(out['runs'][-1]['factors'])), flush=True)
    json.dump(out, open('swarm/M76/scratch/chart_KZ%d_KA%d_%s.json' % (KZ, KA, '-'.join(map(str, SEEDS))), 'w'), indent=1)
    print('  seed %d done; %.1fs' % (seed, time.time() - t1), flush=True)
