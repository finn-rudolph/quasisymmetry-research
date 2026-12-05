"""Fork B (REVIEW_3): the axial sheet at p = 3/2, m = 1/2 (N, M, K = 2, 1, 3), own solve sequence.
z <- W31, P <- W30 at the axial root, X <- H30 (root 32 c V; the lane uses the tangency DW), then every other row
and the tangencies of P, z, X on the graph; optionally w4 = omega_F - 4 fixed to 1/24 (the H4 condition).
Usage: B_axial.py order [w4value|none] [num]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'c2'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import own_conic  # noqa: E402
from own_lib import ROWNAMES  # noqa: E402
from flint import fmpq as Q  # noqa: E402
from B_last import qorder, qcoeff, to_sympy, log, solve_small, solve_unit, unit_subs  # noqa: E402

order = int(sys.argv[1])
w4v = Q(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != 'none' else None
r, ch, lam = own_conic.build(2, 1, 3, order, 1, 2, 'general')
g = r.g
q = g['q']
sub0 = {}
if w4v is not None:
    sub0 = {'w4': r.ctx.constant(w4v), 'iw4': r.ctx.constant(1 / w4v)}
if 'num' in sys.argv[3:]:  # numeric sample for all profiles other than omega_F
    import random
    rnd = random.Random(20261205)
    for n in ('b', 'hF', 'hFF', 'hFFF', 'hFFFF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG'):
        sub0[n] = r.ctx.constant(Q(rnd.randint(1, 50), rnd.randint(1, 50)) * rnd.choice((1, -1)))
    log('numeric profiles', {k: str(v) for k, v in sub0.items()})
fix = (lambda y: r.red(r.subs(y, sub0))) if sub0 else (lambda y: y)
ch.field = {k: fix(v) for k, v in ch.field.items()}
rows = {k: fix(ch.row(k)) for k in ROWNAMES if k not in ('C3', 'W11')}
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
pp, op, pv = solve_small(r, W, 'P', r.zero, order)
log('axial W30 P pivot order', op, pv, 'P mod q^%d' % (order + 1 - op))
zz = r.subs(Z, {'P': pp})
on = {k: r.subs(r.subs(v, {'z': Z}), {'P': pp}) for k, v in rows.items()}
X0 = r.red(32 * g['c'] * g['V'])
Xs, ox, px = solve_unit(r, on['H30'], 'X', X0, order)
log('H30: X pivot order', ox, px, 'X mod q^%d' % (order + 1 - ox))
log('X =', [str(qcoeff(r, Xs, k)) for k in range(0, 3)])
sub = {'P': pp, 'z': zz}
field = {k: unit_subs(r, r.subs(v, sub), 'X', Xs, order) for k, v in ch.field.items() if k not in ('P', 'z', 'X', 'iX')}


def D(y):
    return r.red(sum((r.red(y.derivative(k) * v) for k, v in field.items() if v != 0), r.zero))


ppX, zzX = (unit_subs(r, y, 'X', Xs, order) for y in (pp, zz))
tests = {'T_P': r.red(D(ppX) - unit_subs(r, r.subs(ch.field['P'], sub), 'X', Xs, order)),
         'T_z': r.red(D(zzX) - unit_subs(r, r.subs(ch.field['z'], sub), 'X', Xs, order)),
         'T_X': r.red(D(Xs) - unit_subs(r, r.subs(ch.field['X'], sub), 'X', Xs, order))}
for k, v in on.items():
    if k in ('W30', 'W31', 'H30'):
        continue
    tests[k] = unit_subs(r, v, 'X', Xs, order)
for k, v in tests.items():
    o = qorder(r, v)
    if o is None:
        log('  ', k, 'zero through q^%d' % order)
        continue
    cf = qcoeff(r, v, o)
    log('  ', k, 'first q-order', o, to_sympy(r, cf).factor() if len(cf) < 40 else f'{len(cf)} terms')
log('complete')
