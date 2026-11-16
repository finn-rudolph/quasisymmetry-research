"""Lemma F at an axis point with h(x0) = 0: read the pickle of fx2_fuchs_sym.py (K >= 3, C >= 2, NA >= 3), substitute h0 = 0
and print the linear forms (factorised)."""
import pickle, sys
from flint import fmpq_mpoly_ctx, Ordering
fn = sys.argv[1]
d = pickle.load(open(fn, 'rb'))
rn = d['rn']
R = fmpq_mpoly_ctx.get(rn, Ordering.degrevlex)
ih = rn.index('h0')
def at_h0(dct):
    return R.from_dict({m: c for m, c in dct.items() if m[ih] == 0})
def uname(ix):
    return ('sig%d' if ix % 3 == 0 else ('nr%d' if ix % 3 == 1 else 'ni%d')) % (ix // 3)
def show(c):
    cc, fs = c.factor()
    s = str(cc) + ''.join('*(%s)%s' % (q, '' if e == 1 else '^%d' % e) for q, e in fs)
    return s if len(s) < 500 else '[%d terms]' % len(c)
for nm, (e, Ls) in d['res'].items():
    print('%s (leading exponent j%+d), at h0 = 0:' % (nm, e))
    for r, L in enumerate(Ls):
        items = [(ix, at_h0(v)) for ix, v in sorted(L.items())]
        items = [(ix, v) for ix, v in items if not v.is_zero()]
        print('   X^(j%+d): %s' % (e + r, '0' if not items else ''))
        for ix, v in items:
            print('        %-5s * %s' % (uname(ix), show(v)))
