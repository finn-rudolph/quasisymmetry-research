"""Cross-check: own rows (own_rows.py, raw files only) against the lane's critical_second.Two().second layers
(p, q, h) for all eleven level-five-or-lower rows.  Lane code imported from the archive copy only here."""
import sys
import sympy as sp
sys.path.insert(0, __import__('os').environ.get('WT', '.') + '/swarm/X78')
from own_common import rows, c, d, x, U, V, Z, b, P
from critical_second import Two

names = ['H30', 'H31', 'H32', 'H33', 'W30', 'W31', 'H40', 'H41', 'H42', 'H43', 'H44']
mine = rows(names)
m = Two()
lane = m.second(tuple(names))
S = {'c': c, 'C': 1 / c, 'd': d, 'D': 1 / d, 'x': x, 'U': U, 'V': V, 'Z': Z, 'b': b, **P}


def ls(f):
    acc = []
    for e, co in f.terms():
        tm = sp.Rational(int(co.numerator), int(co.denominator))
        for k, n in zip(m.r.names(), e):
            if n:
                tm *= S[k]**n
        acc.append(tm)
    return sp.Add(*acc)


allok = True
for nm in names:
    res = []
    for k in range(3):
        diff = sp.expand(mine[nm][k] - ls(lane[nm][k]))
        res.append(diff == 0)
    allok &= all(res)
    print(nm, 'layers p,q,h equal:', res, flush=True)
print('ALL EQUAL' if allok else 'MISMATCH')
