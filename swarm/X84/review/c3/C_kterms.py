"""fork C: how K (= c K0/(4-o) after the lane's substitution lFG = ((4-o)K/c - o omG)/2) enters the angular rows,
and whether the o = 4 faces lose a K0 dependence."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import sympy as s
from angular_system import angular, w, a, l, f, j, o, K

fs = angular('review', 5, 2)
for k, v in fs.items():
    cK = s.factor(s.expand(v).coeff(K, 1))
    if cK != 0:
        print(k, 'coefficient of K:', cK, flush=True)
        print('   at f=0:', s.factor(cK.subs(f, 0)), '| at f=0,l=1:', s.factor(cK.subs({f: 0, l: 1})), flush=True)
print('complete', flush=True)
