# Last updated 2026-11-19 11:20 by M55 (Claude Opus 5.5)
"""Rebuild each chain line file from the export with other code (python-flint fmpq_mpoly substitution, not the dict
filtering of mkline_mem.py / mkline_ax0.py) and compare as SETS of polynomials (exactly, no scalars):
  rows = {E_i with the zeroed coordinates set to 0, non-zero, and (if the file records 'vars') with all unknowns in
  that set} + {T2*gM - 1} (+ {T*c - 1} in the Rabinowitsch form); rhs = c (membership form) or 1.
usage: lines_check.py EXPORT.json[.xz] LINE1.json LINE2.json ..."""
import sys, json, lzma
from fractions import Fraction
from flint import fmpq_mpoly_ctx, fmpq, Ordering

E = json.loads(lzma.open(sys.argv[1]).read() if sys.argv[1].endswith('.xz') else open(sys.argv[1]).read())
names = E['names']
unk_all = [n for n in E['active'] if n != 'h']
allv = ['h'] + unk_all + ['T2', 'T']
ctx = fmpq_mpoly_ctx.get(allv, Ordering.degrevlex)
gens = dict(zip(allv, ctx.gens()))


def from_export(terms):
    d = {}
    for e, c in terms.items():
        e = [int(x) for x in e.split(',')]
        assert all(e[j] == 0 for j, n in enumerate(names) if n not in allv), 'variable outside the active set'
        key = tuple(e[names.index(n)] if n in names else 0 for n in allv)
        c = Fraction(c)
        d[key] = d.get(key, fmpq(0)) + fmpq(c.numerator, c.denominator)
    return ctx.from_dict(d)


EQ = [from_export(t) for t in E['equations']]
GM = from_export(E['gM'])
ok_all = True
for lf in sys.argv[2:]:
    L = json.load(open(lf))
    src = L['source']
    zero = src.get('zero', [])
    setv = {a: Fraction(v) for a, v in src.get('set', {}).items()}
    keepv = src.get('vars', [])
    c = src['target']
    jet = L['vars']
    sub = {allv.index(z): 0 for z in zero}
    for a, v in setv.items():
        sub[allv.index(a)] = fmpq(v.numerator, v.denominator)
    rows = []
    for e in EQ:
        f = e.subs(sub) if sub else e
        if f.is_zero():
            continue
        vs = {allv[j] for j, d in enumerate(f.degrees()) if d > 0} - {'h'}
        if keepv and not vs <= set(keepv):
            continue
        rows.append(f)
    g = GM.subs(sub) if sub else GM
    rows.append(gens['T2'] * g - 1)
    rhs_expect = 'rhs' in L
    if not rhs_expect:
        rows.append(gens['T'] * (gens[c] if c in gens else from_export(E['targets'][c]).subs(sub)) - 1)
    # the line file, parsed here: terms [k, [e over jet], "p/q"], t = h
    got = []
    for p in L['polys']:
        d = {}
        for k, e, cc in p['terms']:
            key = [0] * len(allv)
            key[0] = int(k)
            for n, a in zip(jet, e):
                key[allv.index(n)] += int(a)
            cc = Fraction(cc)
            d[tuple(key)] = d.get(tuple(key), fmpq(0)) + fmpq(cc.numerator, cc.denominator)
        got.append(ctx.from_dict(d))
    A = sorted(str(f) for f in rows)
    B = sorted(str(f) for f in got)
    same = A == B
    rhs_ok = True
    if rhs_expect:
        rr = L['rhs']
        rhs_ok = len(rr) == 1 and rr[0][2] == '1' and (([jet[j] for j, a in enumerate(rr[0][1]) if a] == [c] and
                                                        sum(rr[0][1]) == 1) or (c == '1' and sum(rr[0][1]) == 0))
    print('%s: rebuilt %d rows, file %d rows: %s; rhs %s: %s; zero %s, vars %s' % (
        lf, len(A), len(B), 'SET-EQUAL' if same else 'DIFFERENT', c if rhs_expect else '1 (T*%s-1 row)' % c,
        'OK' if rhs_ok else 'WRONG', zero + ['%s=%s' % kv for kv in setv.items()], 'all' if not keepv else len(keepv)))
    ok_all &= same and rhs_ok
print('RESULT: %s' % ('every line file = the export with the zeroed coordinates, as sets' if ok_all else 'MISMATCH'))
sys.exit(0 if ok_all else 1)
