"""the redundant component of (C)_4 at level 5 is a multiple of E4"""
from pline import *
B = make_base()
L = LineSystem(B, verbose=False)
for n in range(1, 6):
    L.solve(n)
E4 = L.cond['E4_re21']
R = L.info[('Crest', 5)].get(3, 1)
for nm, f in (('re', R.re), ('im', R.im)):
    if f.is_zero():
        print(nm, ': 0'); continue
    q, r = divmod(f, E4)
    print(nm, ': quotient by E4 =', q, '; remainder zero:', r.is_zero())
