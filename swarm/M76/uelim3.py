# Last updated 2026-11-23 09:03 by M76 (Claude Opus 5.5)
"""uelim2.py with PER-ROW factor sets (the precise form of K77's Lemma: if S(rho) and S(pi) are the factor
sets of rows with prod(S(rho)) rho and prod(S(pi)) pi in the span, then a*rho - b*pi has the set S(rho) | S(pi), and
dividing a row by g adds the factors of g). The recorded set of a target is that of its final row only.
Otherwise as uelim2.py: several targets and staged zero normals (for qexp's raw J on a line, the footing check).
Phase 1: fraction-free elimination over Z[tau] of every Macaulay column except the targets (0, u_j) (j in TARGETS);
phase 2, per target t: eliminate the other targets, last row must be const * e_t. The recorded factors of target t:
phase 1 + phase 2(t) (K77's Lemma, swarm/M75/theorem.md, over Q[tau]). ZERO: normals already shown to vanish at
every background (their columns, all monomials and A2-powers, are deleted: Y_(mu, j) = mu(a) v_j = 0).
usage: uelim2.py line K seeds targets zero      (targets/zero: comma lists of normal names, '-' for none, 'all')"""
import sys, random, time, json
sys.path.insert(0, 'swarm/M76')
import m76lib
from math import lcm
from flint import fmpz_poly
def LOAD(line, lmax=11):
    if line.startswith('raw:'): return m76lib.load_raw(line[4:], lmax)
    if line.startswith('chart:'): return m76lib.load_chart_line(line[6:])
    return m76lib.load_line(line, lmax)
line = sys.argv[1]; K = int(sys.argv[2]); SEEDS = [int(x) for x in sys.argv[3].split(',')]
d, ucols, N = LOAD(line)
hk, uk = m76lib.columns(N); keys = hk + uk; kidx = {k: i for i, k in enumerate(keys)}
def names(s): return [] if s == '-' else ([ucols[k[1]] for k in uk] if s == 'all' else s.split(','))
TG = names(sys.argv[4]); ZERO = set(names(sys.argv[5])) if len(sys.argv) > 5 else set()
assert not (set(TG) & ZERO)
jz = {ucols.index(n) for n in ZERO}
dA = m76lib.a2deg(N)
base_rows = []
for r in N:
    r = {k: f for k, f in r.items() if k[1] not in jz}
    if not r: continue
    L = lcm(*[c.denominator for f in r.values() for c in f.values()])
    base = {}
    for k, f in r.items():
        for (i, j), c in f.items():
            base.setdefault((j, kidx[k]), {})[i] = int(c * L)
    base_rows.append(base)
TAU = fmpz_poly([0, 1]); DEG = {}
def macaulay():
    rows = []
    for kk in range(K + 1):
        for base in base_rows:
            row = {}
            for (e, c), f in base.items():
                cs = [0] * (max(f) + 1)
                for i, v in f.items(): cs[i] = v
                row[(e + kk, c)] = fmpz_poly(cs)
            rows.append(row)
    return rows
def make_clean(C):
    def clean(row, S=frozenset()):
        row = {k: f for k, f in row.items() if f != 0}
        if not row: return row, S
        vals = sorted(row.values(), key=lambda f: (f.degree(), abs(int(f[f.degree()])).bit_length()))
        g = vals[0]
        for f in vals[1:]:
            if g.degree() == 0 and abs(int(g[0])) == 1: break
            g = g.gcd(f)
        if g.degree() > 0 or abs(int(g[0])) != 1:
            if g.degree() > 0:
                new = set()
                for f, mult in g.factor()[1]:
                    if f.degree() > 0 and f != TAU: new.add(str(f)); DEG[str(f)] = f.degree()
                S = S | frozenset(new)
            row = {k: f // g for k, f in row.items()}
        return row, S
    return clean
def elim(rows, order, rnd, seed, clean):
    last = None
    for col in order:
        cand = [(r[col].degree(), abs(int(r[col][r[col].degree()])).bit_length(), len(r), i) for i, (r, S) in enumerate(rows) if col in r]
        if not cand: continue
        cand.sort()
        pick = cand[0] if seed == 0 else (rnd.choice(cand[:4]) if seed < 100 else rnd.choice(cand))
        prow, PS = rows.pop(pick[3]); piv = prow[col]; last = (col, prow, PS)
        new = []
        for r, S in rows:
            if col in r:
                c = r[col]; g = piv.gcd(c); a, b = piv // g, c // g
                ks = set(r) | set(prow); ks.discard(col)
                r, S = clean({k: a * r.get(k, fmpz_poly([])) - b * prow.get(k, fmpz_poly([])) for k in ks}, S | PS)
            if r: new.append((r, S))
        rows = new
    return rows, last
targets = [(0, kidx[k]) for k in uk if ucols[k[1]] in TG]
print('line %s K=%d: %d rows (after deleting zero normals %s), targets %s' % (line, K, len(base_rows) * (K + 1), sorted(ZERO), TG), flush=True)
out = {'line': line, 'K': K, 'targets': TG, 'zero': sorted(ZERO), 'runs': []}
sets = {t: [] for t in TG}
for seed in SEEDS:
    t1 = time.time(); rnd = random.Random(seed); C1 = {}
    clean = make_clean(C1)
    rows = [clean(r) for r in macaulay()]
    allcols = sorted(set(k for r, S in rows for k in r))
    nont = [c for c in allcols if c not in targets]
    rnd.shuffle(nont)
    nont.sort(key=lambda c: c[1] >= len(hk))           # monomial columns first, then u columns, random within
    rows, _ = elim(rows, nont, rnd, seed, clean)
    assert all(set(r) <= set(targets) for r, S in rows)
    print('  seed %d: phase 1 done, %d rows left on the targets, %d factors; %.1fs' % (seed, len(rows), len(C1), time.time() - t1), flush=True)
    for t in targets:
        C2 = dict(C1); cl2 = make_clean(C2)
        oth = [c for c in targets if c != t]; rnd.shuffle(oth)
        rr, last = elim([(dict(r), S) for r, S in rows], oth + [t], rnd, seed, cl2)
        ok = last is not None and last[0] == t and set(last[1]) == {t} and last[1][t].degree() == 0
        C2 = {f: 1 for f in last[2]} if last is not None else C2
        nm = ucols[keys[t[1]][1]]
        sets[nm].append(set(C2))
        out['runs'].append({'seed': seed, 'target': nm, 'last_row_e_u': ok, 'factors': C2})
        if not ok: print('    target %s: last row is NOT e_u' % nm, flush=True)
    print('  seed %d: all targets e_u: %s; factors per target %s; %.1fs' % (seed, all(r['last_row_e_u'] for r in out['runs'] if r['seed'] == seed),
          [len(s[-1]) for s in sets.values()], time.time() - t1), flush=True)
    json.dump(out, open('swarm/M76/scratch/uelim3_%s_K%d_%s_%s.json' % (line.replace(':', '_'), K, '-'.join(map(str, SEEDS)), 'z%d' % len(ZERO)), 'w'), indent=1)
common = {}
for nm, ss in sets.items():
    com = set.intersection(*ss); common[nm] = sorted(com)
allcom = set().union(*[set(v) for v in common.values()])
print('==> factors common to all eliminations, per target: %s' % {nm: sorted(DEG[f] for f in v) for nm, v in common.items()}, flush=True)
for f in sorted(allcom, key=lambda f: DEG[f]): print('     ', f[:200], flush=True)
out['common'] = common
json.dump(out, open('swarm/M76/scratch/uelim3_%s_K%d_%s_%s.json' % (line.replace(':', '_'), K, '-'.join(map(str, SEEDS)), 'z%d' % len(ZERO)), 'w'), indent=1)
