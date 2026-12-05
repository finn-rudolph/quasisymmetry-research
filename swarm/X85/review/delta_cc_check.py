"""X85 referee: the new-constant part of the referee's own constant-curvature rows (indep_rows.pkl) equals the
lane's normalised matrix M1, M2, M3 at kappa' = 0 (ties indep_level5.py to the full rows)."""
import pickle
from pathlib import Path
from flint import Ordering, fmpq, fmpq_mpoly_ctx

data = pickle.load(open(Path(__file__).with_name('indep_rows.pkl'), 'rb'))
V, R = data['vars'], data['rows']
ctx = fmpq_mpoly_ctx.get(V, Ordering.lex)
g = dict(zip(V, ctx.gens()))
NEW = ['e40', 'e31', 'e22', 'e13', 'e04', 'j4', 'pp2']
rows = {nm: ctx.from_dict({m: fmpq(a, b) for m, (a, b) in t.items()}) for nm, t in R.items()}
k, L, n, ni, x, T = g['k0'], g['L'], g['nu'], g['nui'], g['x'], g['h0']


def red(p):
    for r in (L * k - 1, ni * n - 1):
        p = divmod(p, r)[1]
    return p


def delta(p):
    return p - p.subs({s: 0 for s in NEW})


h = L**2
u = x
vv = red(u**2 + n**2 * h**2)
Dx = red(x**2 + n**2 * (1 - L**4) + 2 * n * L**2 * T)
Dv = red(2 * x * Dx)
r_, e_, d_ = g['pp2'], g['e22'], g['e13']
a_ = g['e40'] - e_ / 4 + r_ / 8
b_ = g['e31'] - 2 * d_ / 3
c_ = 8 * e_ - 12 * g['e04'] + r_
M1 = red(24 * n**2 * a_ + 18 * n * u * b_ + vv * c_ - 2 * h * r_)
M2 = red(3 * n**2 * b_ + fmpq(2, 3) * n * u * c_ + 5 * vv * d_)
La = red(12 * (8 * n * h * T - n**2 - 2 * vv))
Lb = red(18 * ni * (Dv / 2 - u * vv))
M3 = red(La * a_ + Lb * b_ - 15 * n**2 * e_ - (fmpq(15, 2) * n**2 + 6 * h) * r_)
ok = [red(5 * n * h * delta(rows['C42']) - M1).is_zero(), red(5 * n * h * delta(rows['C43']) - M2).is_zero(),
      red(5 * h * delta(rows['Q4']) - M3).is_zero()]
print('full constant-curvature rows: new-constant parts equal M1, M2, M3:', ok)
assert all(ok)
