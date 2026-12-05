"""Fork B (REVIEW_3): the strict-speed affine sheet on the line m = p - 1 (delta = 1) at a fixed valuation.
Own solve sequence: z <- W31, P <- W30 at the affine root (P = L/16 + ...), X <- H42 at 256/9 c V; then the lowest
coefficients of H30, H40, H41, H43, H44 on the graph (general profile).  Chart: review/c2 own_conic.build.
Usage: B_line.py N M K order
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'c2'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import own_conic  # noqa: E402
from own_lib import ROWNAMES  # noqa: E402
from flint import fmpq as Q  # noqa: E402
from B_last import qorder, qcoeff, to_sympy, log, solve_small, solve_unit, unit_subs  # noqa: E402

N, M, K, order = (int(a) for a in sys.argv[1:5])
assert K - M == N
r, ch, lam = own_conic.build(N, M, K, order, K - N, 2 * (K - N), 'general')
g = r.g
q = g['q']
log(f'p={Q(K, N)} m={Q(M, N)}: v(L)={Q(K - N, N)} v(j)={Q(2 * N - K, N)} order {order}')
rows = {k: ch.row(k) for k in ROWNAMES if k not in ('C3', 'W11')}
f = rows['W31']
piv = r.part(r.subs(f.derivative('z'), {'q': r.zero, 'P': r.zero, 'z': r.zero}), 0)
ipiv = r.inv_monomial(piv)
Z = r.zero
for _ in range(3 * order + 4):
    res = r.subs(f, {'z': Z})
    if res == 0:
        break
    Z = r.red(Z - r.low(res)[1] * ipiv)
W = r.subs(rows['W30'], {'z': Z})
pp, op, pv = solve_small(r, W, 'P', r.red(q**(K - N) / 16), order)
log('affine W30 P pivot order', op, pv, 'P mod q^%d' % (order + 1 - op))
on = {k: r.subs(r.subs(v, {'z': Z}), {'P': pp}) for k, v in rows.items()}
for k, v in on.items():
    o = qorder(r, v)
    log('  on (P,z):', k, o, to_sympy(r, qcoeff(r, v, o)).factor() if o is not None and len(qcoeff(r, v, o)) < 40 else '')
X0 = r.red(Q(256, 9) * g['c'] * g['V'])
Xs, ox, px = solve_unit(r, on['H42'], 'X', X0, order)
log('H42: X pivot order', ox, px, 'X mod q^%d' % (order + 1 - ox))
for k, v in on.items():
    if k in ('W30', 'W31', 'H42'):
        continue
    y = unit_subs(r, v, 'X', Xs, order)
    o = qorder(r, y)
    log('  on the X graph:', k, o, to_sympy(r, qcoeff(r, y, o)).factor() if o is not None and len(qcoeff(r, y, o)) < 60 else '')
log('complete')
