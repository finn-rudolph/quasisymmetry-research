"""Referee of M134: M35 Prop. 1 (a) says the unused components of (C) at odd levels are multiples of the conditions of
the level below. Not needed for necessity (M134 engine_audit Sec. 3). Check at level 5: the (C) rest at degree 4
(slots p > q) against E4 = E4_re21 (all jets symbolic)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M35'))
from pline import make_base, LineSystem, CP
B = make_base()
L = LineSystem(B, verbose=False, verify=True)
for n in range(1, 6):
    L.solve(n)
E4 = B.red(L.cond['E4_re21'])
R = L.info[('Crest', 5)]
for k, v in sorted(R.c.items()):
    if v.iszero():
        continue
    out = []
    for part, f in (('re', v.re), ('im', v.im)):
        f = B.red(f)
        if f.is_zero():
            out.append('%s = 0' % part); continue
        q, r = divmod(f, E4)
        q, r = B.red(q), B.red(r)
        out.append('%s = (%s) * E4 + remainder with %d terms' % (part, q, len(r)))
    print('C rest at w^%d wbar^%d:' % k, '; '.join(out))
