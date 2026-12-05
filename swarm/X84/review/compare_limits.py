"""Compare the referee's limiting rows at s = infinity (own_infinity.py, scratch/limits.pkl) with the lane's eight
cleared census polynomials (position_samples.inputs)."""
import pickle, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sympy as sp
from position_samples import inputs, keys
lim = {k: sp.sympify(v) for k, v in pickle.loads((Path(__file__).resolve().parent / 'scratch/limits.pkl').read_bytes()).items()}
r, u, v, z = sp.symbols('r u v z')
lane = inputs()
for k in keys:
    num = sp.factor(sp.numer(sp.together(lim[k])))
    # strip powers of (r-1),(r+1) and constants
    f = sp.Poly(num, r, u, v, z)
    for fac in (r - 1, r + 1):
        while True:
            q, rem = sp.div(f, sp.Poly(fac, r, u, v, z))
            if rem.is_zero:
                f = q
            else:
                break
    L = sp.Poly(sp.sympify(str(lane[k]).replace('^', '**')), r, u, v, z)
    ratio = sp.cancel(f.as_expr() / L.as_expr())
    print(k, 'total degree mine', f.total_degree(), 'lane', L.total_degree(), 'ratio', ratio)
