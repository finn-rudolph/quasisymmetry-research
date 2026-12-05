"""Fork B follow-up (REVIEW_3): the F = L tie at (p, m) = (4/3, 2/3) (N, M, K = 3, 2, 4), own solve sequence.
q^3 = t, L = q, A = q^2 X, F = -w4 X^2 q, f = F/(V L) = -w4 X^2 / V.  Rows: review/eng.py; chart: own_conic.build.
Profiles numeric (omega_F = 4 + W4N, K0 = 0 unless 'Kfree'); units c, d, V, X symbolic.

mode generic: z <- W31, P <- W30 at the axial (P0 = 0) and the affine root (P0 = L(1-f)/16; non-monomial pivot via
  the symbol S2), then the lowest coefficients of every other row and of T_P, T_z.
mode ratio=<f0>: V = V0 (1 + mu), V0 = -w4 X^2/f0, mu a new small unknown with its induced field; z <- W31,
  P <- the row given by Prow (default H30) near L(1-f0)/16, mu <- the row given by murow (default W30); then the
  lowest coefficients of every other row and of the tangencies of P, z, mu.
Usage: B_ftie.py order mode [Kfree] [numcdx] [Prow=H30] [murow=W30]
"""
import sys
import random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'c2'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import own_conic  # noqa: E402
from own_lib import ROWNAMES  # noqa: E402
from flint import fmpq as Q  # noqa: E402
import sympy as sp  # noqa: E402
from B_last import qorder, qcoeff, to_sympy, log  # noqa: E402

order = int(sys.argv[1])
mode = sys.argv[2]
opts = sys.argv[3:]
kfree = 'Kfree' in opts
Prow = next((a[5:] for a in opts if a.startswith('Prow=')), 'H30')
murow = next((a[6:] for a in opts if a.startswith('murow=')), 'W30')
W4N = next((Q(a[2:]) - 4 for a in sys.argv[3:] if a.startswith('o=')), Q(-7, 2))  # omega_F = 1/2 by default
N, M, K = 3, 2, 4
r, ch, lam = own_conic.build(N, M, K, order, 1, 2, 'general')
g = r.g
q, X = g['q'], g['X']
rnd = random.Random(51220261)
num = {n: Q(rnd.randint(1, 40), rnd.randint(1, 40)) * rnd.choice((1, -1))
       for n in ('b', 'hF', 'hFF', 'hFFF', 'hFFFF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG')}
if not kfree:
    num['lFG'] = -(4 + W4N) * num['omG'] / 2
sub = {k: r.ctx.constant(v) for k, v in num.items()}
sub['w4'] = r.ctx.constant(W4N)
sub['iw4'] = r.ctx.constant(1 / W4N)
log('omega_F', 4 + W4N, 'K0', 2 * num['lFG'] + (4 + W4N) * num['omG'], 'profiles', {k: str(v) for k, v in num.items()})
EXTRA = {}


def fix(y):
    return r.red(r.subs(y, sub))


ch.field = {k: fix(v) for k, v in ch.field.items()}
rows = {k: fix(ch.row(k)) for k in ROWNAMES if k not in ('C3', 'W11')}
NUMCDX = 'numcdx' in opts
if NUMCDX:  # numeric c, d, X (rows on the graph only; no tangency tests)
    pt = {'c': Q(3, 7), 'd': Q(-5, 4), 'X': Q(2, 3)}
    fv = next((Q(a[2:]) for a in opts if a.startswith('f=')), None)
    if fv is not None:  # V numeric too: V = -w4 X^2 / f
        pt['V'] = -W4N * pt['X']**2 / fv
    nsub = {}
    for k, v in pt.items():
        nsub[k] = r.ctx.constant(v)
        nsub['i' + k] = r.ctx.constant(1 / v)
    rows = {k: r.red(r.subs(v, nsub)) for k, v in rows.items()}
    X = r.ctx.constant(pt['X'])
    log('numeric c, d, X', {k: str(v) for k, v in pt.items()})


def inverse(y, order):
    y0 = qcoeff(r, y, 0)
    iv = r.inv_monomial(y0)
    h = r.red((y - y0) * iv)
    v = t = r.one
    for _ in range(order + 2):
        t = r.red(-t * h)
        if t == 0:
            break
        v += t
    return r.red(v * iv)


if mode.startswith('ratio='):
    f0 = Q(mode[6:])
    # V = V0 (1 + mu): substitute in rows and fields; mu (symbol 'Y3' is taken; use the free param 'w') -> use 'z'?
    # the build has params Y, Y3, w; 'w' is unused after build, so it serves as mu (weight 0 param: give it a weight)
    r.small['w'] = 1
    r.wix = [(r.names.index(s), wt) for s, wt in r.small.items()]
    mu = g['w']
    V0 = r.red(-W4N * X**2 / f0)
    Vexpr = r.red(V0 * (1 + mu))
    iVexpr = r.red(r.inv_monomial(V0) * sum(((-mu)**k for k in range(order + 1)), r.zero))
    vfield = ch.field['V']
    xfield = ch.field['X']

    def sv(y):
        return r.red(r.subs(y, {'V': Vexpr, 'iV': iVexpr}))
    newf = {k: sv(v) for k, v in ch.field.items() if k not in ('V', 'iV')}
    # E mu = E V / V0 - (1 + mu) * 2 * E X / X
    newf['w'] = r.red(sv(vfield) * r.inv_monomial(V0) - (1 + mu) * 2 * sv(xfield) * g['iX'])
    ch.field = newf
    rows = {k: sv(v) for k, v in rows.items()}
    log('ratio', f0, 'V0', V0)


def solve_small(f, var, y0, tag):
    der = r.subs(f.derivative(var), {var: y0})
    op = qorder(r, der)
    piv = qcoeff(r, der, op)
    if len(piv) == 1:
        ipiv = r.inv_monomial(piv)
    elif NUMCDX and mode.startswith('ratio='):
        # the pivot is c0 + (terms in the small mu): invert as a truncated geometric series
        c0 = r.subs(piv, {'w': r.zero})
        assert len(c0) == 1, c0
        ic0 = r.inv_monomial(c0)
        h = r.red((piv - c0) * ic0)
        ipiv, t = r.one, r.one
        for _ in range(order + 2):
            t = r.red(-t * h)
            if t == 0:
                break
            ipiv += t
        ipiv = r.red(ipiv * ic0)
    else:
        ch.put(tag, ch.E(piv))
        EXTRA[tag] = piv
        ipiv = g['i' + tag]
    y = y0
    for _ in range(4 * order + 8):
        res = r.subs(f, {var: y})
        k = qorder(r, res)
        if k is None:
            break
        assert k > op, ('not a root at the pivot order', var, k, op, to_sympy(r, qcoeff(r, res, k)).factor())
        y = r.red(y - qcoeff(r, res, k) * q**(k - op) * ipiv)
    return y, op, piv


def show(name, v):
    o = qorder(r, v)
    if o is None:
        log('  ', name, 'zero through q^%d' % order)
        return None
    cf = qcoeff(r, v, o)
    ex = to_sympy(r, cf)
    for tag, pv in EXTRA.items():
        pe = to_sympy(r, pv)
        ex = ex.subs({sp.Symbol(tag): pe, sp.Symbol('i' + tag): 1 / pe})
    ex = sp.factor(ex)
    log('  ', name, 'first q-order', o, ex if len(str(ex)) < 900 else f'{len(cf)} terms')
    return o, ex


f = rows['W31']
piv = r.part(r.subs(f.derivative('z'), {'q': r.zero, 'P': r.zero, 'z': r.zero, 'w': r.zero}), 0)
ipiv = r.inv_monomial(piv)
Z = r.zero
for _ in range(3 * order + 4):
    res = r.subs(f, {'z': Z})
    if res == 0:
        break
    Z = r.red(Z - r.low(res)[1] * ipiv)
assert r.subs(f, {'z': Z}) == 0
log('W31 z pivot', piv)
out = {}
if mode == 'generic':
    W = r.subs(rows['W30'], {'z': Z})
    fr = r.red(-W4N * X**2 * (r.ctx.constant(1 / pt['V']) if NUMCDX and 'V' in pt else g['iV']))
    for name, y0 in (('axial', r.zero), ('affine', r.red((1 - fr) * q / 16))):
        EXTRA.clear()
        pp, op, pv = solve_small(W, 'P', y0, 'S2')
        log(name, ': W30 P pivot order', op, to_sympy(r, pv).factor(), '; P mod q^%d' % (order + 1 - op))
        zz = r.subs(Z, {'P': pp})
        s = {'P': pp, 'z': zz}
        field = {k: r.subs(v, s) for k, v in ch.field.items() if k not in ('P', 'z')}

        def D(y):
            return r.red(sum((r.red(y.derivative(k) * v) for k, v in field.items() if v != 0), r.zero))
        tests = {} if NUMCDX else {'T_P': r.red(D(pp) - r.subs(ch.field['P'], s)), 'T_z': r.red(D(zz) - r.subs(ch.field['z'], s))}
        for k, v in rows.items():
            if k not in ('W30', 'W31'):
                tests[k] = r.subs(v, s)
        out[name] = {k: show(name + ' ' + k, v) for k, v in tests.items()}
else:
    Rr = r.subs(rows[Prow], {'z': Z})
    pp, op, pv = solve_small(Rr, 'P', r.red((1 - f0) * q / 16), 'S2')
    log(Prow, ': P pivot order', op, to_sympy(r, pv).factor(), '; P mod q^%d' % (order + 1 - op))
    zz = r.subs(Z, {'P': pp})
    on = {k: r.subs(r.subs(v, {'z': Z}), {'P': pp}) for k, v in rows.items()}
    show('before the mu solve: ' + murow, on[murow])
    mm, om, pm = solve_small(on[murow], 'w', r.zero, 'S1')
    log(murow, ': mu pivot order', om, to_sympy(r, pm).factor(), '; mu mod q^%d' % (order + 1 - om))
    log('mu =', [str(to_sympy(r, qcoeff(r, mm, k))) for k in range(0, 3)])
    s = {'P': r.subs(pp, {'w': mm}), 'z': r.subs(zz, {'w': mm}), 'w': mm}
    field = {k: r.subs(v, s) for k, v in ch.field.items() if k not in ('P', 'z', 'w')}

    def D(y):
        return r.red(sum((r.red(y.derivative(k) * v) for k, v in field.items() if v != 0), r.zero))
    tests = {} if NUMCDX else {'T_P': r.red(D(s['P']) - r.subs(ch.field['P'], s)),
                               'T_z': r.red(D(s['z']) - r.subs(ch.field['z'], s)),
                               'T_mu': r.red(D(mm) - r.subs(ch.field['w'], s))}
    for k, v in on.items():
        if k not in ('W31', Prow, murow):
            tests[k] = r.subs(v, {'w': mm})
    for k, v in tests.items():
        show(k, v)
log('complete')
