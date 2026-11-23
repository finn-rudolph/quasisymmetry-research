# Last updated 2026-11-23 09:05 by M76 (Claude Opus 5.5)
"""Footing (brief A4): an independent replay of X41's line reductions swarm/X41/runs/guard11_<line>.json.gz from
qexp's raw J (swarm/X41/prior/runs/J_L11.json.gz), with this lane's own code (own loader and elimination; only the
pivot SEQUENCE (normal, row label) is taken from X41's file). On the line (h0, g0) = (hf tau, gf tau) every row is a
vector over Q[tau, a2..a8] in all 22 normal columns (s0 included). Step t: the row labelled lab_t must have, in column
n_t, a single monomial c tau^k (a unit on the punctured line; asserted); every other row R with an n_t entry d becomes
c tau^k R - d P (P = the pivot row). Afterwards each row is normalised canonically (divided by the largest power of
tau dividing it and by the coefficient of its first term in a fixed order), exact duplicates are dropped, and the
pivot rows and the residual rows are compared with X41's stored ones, normalised the same way.
usage: replay.py [lines]  (default: all five)"""
import sys, gzip, json, time
from fractions import Fraction
from flint import fmpq_mpoly_ctx, Ordering, fmpq
LINES = {'g_m16': (1, -16), 'g_m8': (1, -8), 'g_2': (1, 2), 'g_8': (1, 8), 'hzero': (0, 1)}
J = json.loads(gzip.open('swarm/X41/prior/runs/J_L11.json.gz').read())
names = J['names']; av = J['avars']; cols = J['cols']
VARS = ['tau'] + av
ctx = fmpq_mpoly_ctx.get(VARS, ordering=Ordering.lex)
ih, ig = names.index('h0'), names.index('g0'); slots = [names.index(v) for v in av]
def raw_rows(hf, gf):
    out = {}
    for st, lab, orig in J['rows']:
        row = {}
        for c, terms in orig.items():
            dd = {}
            for pw, co in terms.items():
                ee = list(map(int, pw.split(',')))
                assert all(e == 0 for i, e in enumerate(ee) if i not in slots and i not in (ih, ig))
                if hf == 0 and ee[ih]: continue
                v = Fraction(co) * Fraction(hf) ** ee[ih] * Fraction(gf) ** ee[ig]
                if not v: continue
                m = (ee[ih] + ee[ig],) + tuple(ee[i] for i in slots)
                dd[m] = dd.get(m, 0) + v
            f = ctx.from_dict({m: fmpq(v.numerator, v.denominator) for m, v in dd.items() if v})
            if not f.is_zero(): row[c] = f
        out[lab] = (st, row)
    return out
def parse_x41(row):
    return {c: ctx.from_dict({tuple(m): fmpq(v.numerator, v.denominator) for m, v in parse(s).items()}) for c, s in row.items()}
def parse(s):
    out = {}
    s = s.replace(' ', '')
    import re
    for sign, body in re.findall(r'([+-]?)([^+-]+)', s):
        co = Fraction(-1 if sign == '-' else 1); mon = [0] * len(VARS)
        for fac in body.split('*'):
            if '^' in fac: nm, pw = fac.split('^'); pw = int(pw)
            else: nm, pw = fac, 1
            if nm in VARS: mon[VARS.index(nm)] += pw
            else: co *= Fraction(nm)
        out[tuple(mon)] = out.get(tuple(mon), 0) + co
    return {k: v for k, v in out.items() if v}
def canon(row):
    row = {c: f for c, f in row.items() if not f.is_zero()}
    if not row: return None
    k = min(m[0] for f in row.values() for m in f.to_dict())
    first = min((cols.index(c), tuple(-x for x in m), c, m) for c, f in row.items() for m in f.to_dict())
    lead = row[first[2]].to_dict()[first[3]]
    tk = ctx.gen(0) ** k
    row = {c: (f / tk) / lead for c, f in row.items()}
    return tuple(sorted((c, str(f)) for c, f in row.items()))
def replay(line):
    t0 = time.time()
    hf, gf = LINES[line]
    d = json.loads(gzip.open('swarm/X41/runs/guard11_%s.json.gz' % line).read())
    assert d['source_sha256'] == '2c1d48c575cbbf9f62db468c1945f9de3961edac3b19a5a3d9beadaea1c9fb35'
    R = raw_rows(hf, gf)
    rows = {lab: row for lab, (st, row) in R.items() if row}
    ok_piv = 0
    for n, prow_x41 in d['pivots']:
        lab = prow_x41['lab']
        P = rows.pop(lab)
        co = P[n]; terms = co.to_dict()
        assert len(terms) == 1 and not any(next(iter(terms))[1:]), ('pivot not a unit', line, n, lab, str(co))
        if canon(P) == canon(parse_x41(prow_x41['r'])): ok_piv += 1
        else: print('   pivot row differs:', line, n, lab)
        new = {}
        for l2, row in rows.items():
            if n in row:
                c = row[n]
                r2 = {k: co * row.get(k, ctx.from_dict({})) - c * P.get(k, ctx.from_dict({})) for k in set(row) | set(P) if k != n}
                r2 = {k: f for k, f in r2.items() if not f.is_zero()}
                if r2: new[l2] = r2
            else: new[l2] = row
        rows = new
    mine = set(canon(r) for r in rows.values()); mine.discard(None)
    theirs = set(canon(parse_x41(r['r'])) for r in d['residual']); theirs.discard(None)
    print('%s: %d pivots replayed (all units), pivot rows equal to X41\'s: %d/%d; residual rows: mine %d distinct, X41 %d, equal sets: %s (%.1fs)' % (
        line, len(d['pivots']), ok_piv, len(d['pivots']), len(mine), len(theirs), mine == theirs, time.time() - t0), flush=True)
    return mine == theirs and ok_piv == len(d['pivots'])
lines = sys.argv[1:] or list(LINES)
res = {l: replay(l) for l in lines}
print('ALL EQUAL:', all(res.values()), res)
