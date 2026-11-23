# Last updated 2026-11-23 10:18 by the referee of M76 (Claude Opus 5.5)
"""Referee's independent re-derivation of M76 Part A (theorem.md Secs. 0-2) on one line, with code written for the
review (no m75lib / m76lib / uelim.py):
 (1) N is built from X41's residual rows swarm/X41/runs/guard11_<line>.json.gz with a sympy parser (s0 column
     dropped; no deduplication of rows); bookkeeping checks: the columns of J split into s0, X41's pivot normals, the
     active normals (and ni8 on h0 = 0, absent from every residual row);
 (2) the Macaulay rows A2^k row_i (k <= K) over Z[tau] are eliminated fraction-free with a DIFFERENT column order (all
     non-target columns mixed, shuffled by the seed; the target last) and a DIFFERENT pivot rule (the sparsest
     candidate row, then the lowest pivot degree; seeds >= 10: random among the three best), with PER-ROW factor sets (S(a rho - b pi) = S(rho) u S(pi) u
     factors of the removed content); every division asserted exact;
 (3) the final row must be a nonzero constant times e_(0,u); its factor set is printed; factors are compared across
     seeds by exact equality of primitive normalised integer polynomials (own normalisation).
usage: indep_lines.py line K seeds   -> prints the factor degrees and the common factors per target
   line: g_m16, g_m8, g_2, g_8, hzero (X41's line reductions) or chart:<r0> (a rational line r = r0 of X41's chart,
   from M75's scaled N; the parameter is then z, a chart unit, and the targets are U1, U2, U3)"""
import sys, gzip, json, random, time
from fractions import Fraction
from math import lcm, gcd
import sympy
from flint import fmpz_poly

line = sys.argv[1]; K = int(sys.argv[2]); SEEDS = [int(x) for x in sys.argv[3].split(',')]
if line.startswith('chart:'):
    # a line r = r0 of X41's chart: M75's scaled N (swarm/M75/mac.py, the footing M75's referee rebuilt independently)
    # with r = r0 substituted; the parameter ('tau' below) is z, a unit of the chart (not recorded), A2 the Macaulay
    # variable; targets U1, U2, U3
    sys.path.insert(0, 'swarm/M75')
    import mac
    r0 = Fraction(line[6:])
    assert r0 * (r0 + 8) * (r0 + 16) * (r0 - 2) * (r0 - 8) != 0
    c3, order_, NN = mac.build(11)
    rows = []
    for st, lab, row0 in NN:
        row = {}
        for k, f in row0.items():
            for m, c in f.to_dict().items():
                m = tuple(int(x) for x in m)
                dd = row.setdefault((tuple(k[0]), k[1]), {})
                dd[(m[1], m[2])] = dd.get((m[1], m[2]), 0) + Fraction(int(c.p), int(c.q)) * r0 ** m[0]
        row = {k: {m: v for m, v in dd.items() if v} for k, dd in row.items()}
        row = {k: v for k, v in row.items() if v}
        if row: rows.append(row)
    nmu = len(next(iter(rows[0]))[0])
    active = sorted(set(k[1] for r in rows for k in r if not any(k[0])))
    print('chart line r = %s: active columns %s (U1, U2, U3)' % (r0, active))
else:
    d = json.loads(gzip.open('swarm/X41/runs/guard11_%s.json.gz' % line).read())
    J = json.loads(gzip.open('swarm/X41/prior/runs/J_L11.json.gz').read())
    par = d['par']; assert par[:2] == ['tau', 'a2v']
    syms = sympy.symbols(par); loc = dict(zip(par, syms))
    piv = [p[0] for p in d['pivots']]
    resid_cols = set(c for r in d['residual'] for c in r['r'])
    active = sorted(resid_cols - {'s0'})
    assert len(set(piv)) == len(piv)
    free = sorted(set(J['cols']) - {'s0'} - set(piv) - set(active))
    print('line %s: %d pivots, active %s, free (in no residual row) %s' % (line, len(piv), active, free))
    assert set(J['cols']) == {'s0'} | set(piv) | set(active) | set(free)
    assert free == (['ni8'] if line == 'hzero' else [])
    # (1) N
    rows = []
    for r in d['residual']:
        row = {}
        for c, s in r['r'].items():
            if c == 's0': continue
            P = sympy.Poly(sympy.sympify(s, locals=loc), *syms)
            for mon, co in P.terms():
                key = (tuple(mon[2:]), c)
                dd = row.setdefault(key, {})
                dd[(mon[0], mon[1])] = dd.get((mon[0], mon[1]), 0) + Fraction(int(co.p), int(co.q))
        row = {k: {m: v for m, v in dd.items() if v} for k, dd in row.items()}
        row = {k: v for k, v in row.items() if v}
        if row: rows.append(row)
    nmu = len(par) - 2
targets_keys = [((0,) * nmu, c) for c in active]
for t in targets_keys: assert any(t in r for r in rows), ('target column absent', t)
print('  %d residual rows (s0 dropped, nonzero), %d Y-columns' % (len(rows), len(set(k for r in rows for k in r))))
# (2) Macaulay rows over Z[tau]
def macaulay():
    out = []
    for k in range(K + 1):
        for r in rows:
            L = lcm(*[v.denominator for dd in r.values() for v in dd.values()])
            row = {}
            for key, dd in r.items():
                byE = {}
                for (i, j), v in dd.items(): byE.setdefault(j + k, {})[i] = int(v * L)
                for e, cs in byE.items():
                    arr = [0] * (max(cs) + 1)
                    for i, v in cs.items(): arr[i] = v
                    row[(e, key)] = fmpz_poly(arr)
            out.append((row, frozenset()))
    return out
TAU = (0, 1)
def normalise(f):
    cs = [int(f[i]) for i in range(f.degree() + 1)]
    g = 0
    for c in cs: g = gcd(g, c)
    cs = [c // g for c in cs]
    if cs[-1] < 0: cs = [-c for c in cs]
    return tuple(cs)
def clean(row, S):
    row = {k: f for k, f in row.items() if f != 0}
    if not row: return row, S
    g = None
    for f in row.values():
        g = f if g is None else g.gcd(f)
        if g.degree() == 0 and abs(int(g[0])) == 1: break
    if g.degree() == 0 and abs(int(g[0])) == 1: return row, S
    new = set()
    if g.degree() > 0:
        for f, m in g.factor()[1]:
            if f.degree() > 0:
                nf = normalise(f)
                if nf != TAU: new.add(nf)
    out = {}
    for k, f in row.items():
        q, rem = divmod(f, g); assert rem == 0, 'inexact division'
        out[k] = q
    return out, S | frozenset(new)
def run(target, seed):
    rnd = random.Random(1000 + seed)
    rr = [clean(r, S) for r, S in macaulay()]
    rr = [(r, S) for r, S in rr if r]
    cols = sorted(set(k for r, S in rr for k in r))
    nont = [c for c in cols if c != target]; rnd.shuffle(nont)
    last = None
    for col in nont + [target]:
        cand = [(len(r), r[col].degree(), i) for i, (r, S) in enumerate(rr) if col in r]
        if not cand: continue
        cand.sort(); i = cand[0][2] if seed < 10 else rnd.choice(cand[:3])[2]
        prow, PS = rr.pop(i); p = prow[col]; last = (col, prow, PS)
        new = []
        for r, S in rr:
            if col in r:
                c = r[col]; g = p.gcd(c)
                a, ra = divmod(p, g); b, rb = divmod(c, g); assert ra == 0 and rb == 0
                ks = (set(r) | set(prow)) - {col}
                zero = fmpz_poly([])
                r, S = clean({k: a * r.get(k, zero) - b * prow.get(k, zero) for k in ks}, S | PS)
            if r: new.append((r, S))
        rr = new
    col, prow, PS = last
    ok = col == target and set(prow) == {target} and prow[target].degree() == 0 and prow[target] != 0
    return ok, PS
res = {'line': line, 'K': K, 'seeds': SEEDS, 'targets': {}}
for t in targets_keys:
    sets = []
    for s in SEEDS:
        t0 = time.time(); ok, S = run((0, t), s)
        assert ok, ('final row not const * e_u', line, t, s)
        sets.append(S)
        print('  target %s seed %d: final row = const * e_u; %d factors in its set, degrees %s (%.1fs)' % (
            t[1], s, len(S), sorted(len(f) - 1 for f in S), time.time() - t0), flush=True)
    com = set.intersection(*map(set, sets))
    res['targets'][t[1]] = {'sets': [sorted(map(list, S)) for S in sets], 'common': sorted(map(list, com))}
    print('  ==> %s: common to all %d orders: %d factors, degrees %s: %s' % (t[1], len(SEEDS), len(com), sorted(len(f) - 1 for f in com),
          [str(fmpz_poly(list(f))) if len(f) <= 9 else 'degree %d' % (len(f) - 1) for f in sorted(com, key=len)]), flush=True)
