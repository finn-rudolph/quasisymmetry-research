"""Addendum to M62 REVIEW (11bdaf28): specialise a qexp dump (JSON, QEng.dump format) at g0 = c * h0, after its
elimination, as X37's conditional.py does (images[g0] = -8 h0), and write it in the same format, so that the UNCHANGED
checkers chk_flint.py / chk_sing.py a1 compare it without a substitution argument (theirs takes integers only).
Rows that become zero are dropped and listed. Standard library only (json, fractions, hashlib).

usage: spec_json.py <qexp dump .json> <c> <out .json>      (g0 -> c * h0; c an integer)
"""
import sys, json, hashlib
from fractions import Fraction

src, c, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
D = json.load(open(src))
names = D['names']
ih, ig = names.index('h0'), names.index('g0')
rows, zero = [], []
for st, lab, dd in D['conds']:
    acc = {}
    for k, v in dd.items():
        e = [int(x) for x in k.split(',')]
        b = e[ig]
        e[ih] += b
        e[ig] = 0
        key = tuple(e)
        acc[key] = acc.get(key, Fraction(0)) + Fraction(v) * Fraction(c) ** b
    acc = {k: v for k, v in acc.items() if v != 0}
    if not acc:
        zero.append('%d:%s' % (st, lab))
        continue
    enc = {','.join(map(str, k)): (str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator))
           for k, v in sorted(acc.items())}
    rows.append([st, lab, enc])
E = dict(D)
E['conds'] = rows
with open(out, 'w') as f:
    json.dump(E, f)
print('read %s sha256 %s: %d rows' % (src.split('/')[-1], hashlib.sha256(open(src, 'rb').read()).hexdigest(), len(D['conds'])))
print('g0 -> %d h0: %d rows kept, %d become zero: %s' % (c, len(rows), len(zero), zero))
print('wrote %s sha256 %s' % (out.split('/')[-1], hashlib.sha256(open(out, 'rb').read()).hexdigest()))
