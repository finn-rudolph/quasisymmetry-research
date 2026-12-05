"""fork C: which symbols occur in the lane's angular polynomials, overall and on each p>=2 / o=4 face."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import sympy as s
from angular_system import angular, w, a, l, f, j, o, K

fs = angular('review', 5, 2)
for k, v in fs.items():
    print(k, 'symbols', sorted(map(str, v.free_symbols)), 'terms', len(s.Add.make_args(s.expand(v))), flush=True)
faces = {
    'dominant A (p>2, 1<delta<p/2)': {a: 1, l: 0, f: 0, j: 0},
    'A=sqrt e (p>2, delta=p/2>1)': {a: 1, l: 0, f: 0},
    'dominant e (p>2, delta>p/2)': {j: 1, a: 0, l: 0, f: 0},
    'F=A (p>2, delta=1)': {a: 1, l: 0, j: 0},
    'L=sqrt e (p=2, delta>1)': {a: 0, l: 1, f: 0},
    'triple (p=2, delta=1)': {l: 1},
}
for name, sub in faces.items():
    syms = set()
    for k, v in fs.items():
        syms |= s.expand(v.subs(sub)).free_symbols
    print(name, 'symbols on face (all 13 rows)', sorted(map(str, syms)), flush=True)
    for k, v in fs.items():
        vv = s.expand(v.subs(sub))
        if vv.has(o) or vv.has(K):
            print('   ', k, 'depends on', [str(x) for x in (o, K) if vv.has(x)], flush=True)
print('complete')
