# Last updated 2026-11-23 12:20 by M80 (Claude Opus 5.5): copy of swarm/M76/uelim.py (M76, ACCEPTED method), output path changed to swarm/M80/scratch/
"""K77 (swarm/M75/theorem.md, Lemma and Prop. 2) in ONE parameter: on a line, the Macaulay rows A2^k * row_i
(k = 0..K) of the linearised v_s0 = 0 system N(tau, A2) Y = 0 are vectors over Z[tau] indexed by (A2-power e, Y-key).
Fraction-free elimination over Z[tau] (row := a*row - b*pivot with a = piv/g, b = c/g, g = gcd(piv, c); every row
divided by its content, the content's irreducible factors recorded), all columns except (0, u_m) first, (0, u_m)
last. If the last pivot row is a nonzero constant times e_(0, u_m), then c(tau) e_um lies in the row module of N over
Q[tau, A2] for c = product of the recorded factors (Lemma), so Prop. 1's hypothesis for u_m holds at every
(tau0, A2) with c(tau0) != 0. The irreducible factors common to all eliminations (exact gcds in Q[tau]) are the only
possible exceptional tau (tau itself is a unit on the punctured line).
usage: uelim.py line K seeds [m=all] [lmax=11]   seed 0: smallest pivot entry; s>0: random among the 4 smallest;
seed >= 100: random among all candidates. Prints per (m, seed) the factors; writes scratch/uelim_<line>_K<K>.json"""
import sys, random, time, json
sys.path.insert(0, 'swarm/M76')
import m76lib
def LOAD(line, lmax=11):
    if line.startswith('raw:'): return m76lib.load_raw(line[4:], lmax)
    if line.startswith('chart:'): return m76lib.load_chart_line(line[6:])
    if line.startswith('curve:'): return m76lib.load_chart_curve(line[6:].split(','))
    if line.startswith('chartalg:'): return m76lib.load_chart_line_alg(line[9:].split(','))
    if line.startswith('curvequad:'):
        a, b, c = line[10:].split('/'); return m76lib.load_chart_curve_quad(a.split(','), b.split(','), c.split(','))
    if line.startswith('curverat:'):
        P, Q = line[9:].split('/'); return m76lib.load_chart_curve_rat(P.split(','), Q.split(','))
    return m76lib.load_line(line, lmax)
from math import lcm
from flint import fmpz_poly, fmpz
line = sys.argv[1]; K = int(sys.argv[2]); SEEDS = [int(x) for x in sys.argv[3].split(',')]
MS = None if len(sys.argv) <= 4 or sys.argv[4] == 'all' else [int(x) for x in sys.argv[4].split(',')]
LMAX = int(sys.argv[5]) if len(sys.argv) > 5 else 11
d, ucols, N = LOAD(line, LMAX)
hk, uk = m76lib.columns(N); keys = hk + uk; kidx = {k: i for i, k in enumerate(keys)}
dA = m76lib.a2deg(N); ne = K + dA + 1
base_rows = []
for r in N:
    L = lcm(*[c.denominator for f in r.values() for c in f.values()])
    base = {}
    for k, f in r.items():
        for (i, j), c in f.items():
            base.setdefault((j, kidx[k]), {})[i] = int(c * L)
    base_rows.append(base)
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
TAU = fmpz_poly([0, 1]); DEG = {}
def run(m, seed):
    rnd = random.Random(seed); C = {}
    def clean(row):
        row = {k: f for k, f in row.items() if f != 0}
        if not row: return row
        vals = sorted(row.values(), key=lambda f: (f.degree(), len(str(f))))
        g = vals[0]
        for f in vals[1:]:
            if g.degree() == 0 and abs(int(g[0])) == 1: break
            g = g.gcd(f)
        if g.degree() > 0 or abs(int(g[0])) != 1:
            if g.degree() > 0:
                cf, fac = g.factor()
                for f, mult in fac:
                    if f.degree() > 0 and f != TAU: C[str(f)] = C.get(str(f), 0) + mult; DEG[str(f)] = f.degree()
            row = {k: f // g for k, f in row.items()}
        return row
    rows = [clean(r) for r in macaulay()]
    target = (0, kidx[uk[m]])
    allcols = sorted(set(k for r in rows for k in r))
    hic = [c for c in allcols if c[1] < len(hk)]
    loc = [c for c in allcols if c[1] >= len(hk) and c != target]
    rnd.shuffle(hic); rnd.shuffle(loc)
    order = hic + loc + [target]
    last = None
    for col in order:
        cand = [(r[col].degree(), r[col].height().bit_length() if hasattr(r[col], 'height') else 0, len(r), i) for i, r in enumerate(rows) if col in r]
        if not cand: continue
        cand.sort()
        pick = cand[0] if seed == 0 else (rnd.choice(cand[:4]) if seed < 100 else rnd.choice(cand))
        i = pick[3]
        prow = rows.pop(i); piv = prow[col]; last = (col, prow)
        new = []
        for r in rows:
            if col in r:
                c = r[col]; g = piv.gcd(c); a, b = piv // g, c // g
                keys2 = set(r) | set(prow); keys2.discard(col)
                r = clean({k: a * r.get(k, fmpz_poly([])) - b * prow.get(k, fmpz_poly([])) for k in keys2})
            if r: new.append(r)
        rows = new
    col, prow = last
    ok = col == target and set(prow) == {target} and prow[target].degree() == 0
    return ok, C, (col, {str(k): str(v)[:80] for k, v in list(prow.items())[:3]})
out = {'line': line, 'K': K, 'ucols': ucols, 'runs': []}
print('line %s K=%d: %d base rows, Macaulay %d rows, u=%s' % (line, K, len(N), len(N) * (K + 1), ucols), flush=True)
common = {}
for m in (MS if MS is not None else range(len(uk))):
    sets = []
    for seed in SEEDS:
        t1 = time.time(); ok, C, lastinfo = run(m, seed)
        sets.append(set(C))
        out['runs'].append({'m': ucols[m], 'seed': seed, 'last_row_e_u': ok, 'factors': C})
        print('  u=%s seed=%d: last row e_u: %s; %d content factors (tau-degrees %s); %.1fs' % (
            ucols[m], seed, ok, len(C), sorted(DEG[f] for f in C), time.time() - t1), flush=True)
        if not ok: print('    last pivot:', lastinfo)
    com = set.intersection(*sets) if sets else set()
    common[ucols[m]] = sorted(com)
    print('  ==> u=%s: irreducible content factors common to all %d eliminations: %d, tau-degrees %s%s' % (ucols[m], len(SEEDS), len(com), sorted(DEG[f] for f in com), ''.join('\n      ' + f[:150] for f in sorted(com, key=lambda f: DEG[f]) if DEG[f] <= 8)), flush=True)
out['common'] = common
json.dump(out, open('swarm/M80/scratch/uelim_%s_K%d_%s.json' % (line.replace(":", "_").replace("/", "o"), K, '-'.join(map(str, SEEDS))), 'w'), indent=1)
