"""Fork B (REVIEW_3): own solve sequence at the last supercritical point p = 3/2, m = 1/2 (N, M, K = 2, 1, 3).

Rows: referee engine review/eng.py; chart: REVIEW_2's fixed-valuation chart (own_conic.build), q^2 = t, E = q^3 D,
X = q x.  Everything below (normal choices, root solves, tests) is written for this review; no lane code.

stage 'explore': z <- W31, P <- W30 (affine root P = q/16 + ...), then the lowest q-coefficients of every other
row on the (P, z) graph, general profile (omega_F = 4 + w4, all other profiles symbolic).
stage 'conditions': in addition X <- H42 (the lane uses H41), then the lowest coefficients of H41, H30 and the
sum on the graph, as polynomials in c, d, V, w4, K0; and the elimination that yields the necessary conditions.
stage 'final': o and K0 at the derived values, V <- the H41 condition (the lane uses H30), X <- H42; tests H30,
the tangencies of X, V, P, z and the rows H40, H43, H44, H31, H32, H33 on the graph, with determinacy orders.
Usage: B_last.py stage order [reflect]
"""
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'c2'))
import own_conic  # noqa: E402
from own_lib import ROWNAMES  # noqa: E402
from flint import fmpq as Q  # noqa: E402
import sympy as sp  # noqa: E402

T0 = time.time()


def log(*a):
    print(*a, f"[{time.time() - T0:.0f}s]", flush=True)


def qcoeff(r, f, k):
    return r.coeff(f, 'q', k)


def qorder(r, f):
    """least q-power with a nonzero coefficient (None if f = 0)"""
    i = r.names.index('q')
    ks = sorted({int(e[i]) for e, c in f.terms()})
    return ks[0] if ks else None


def solve_small(r, f, var, y0, order):
    """root of f(var) = 0 for a small symbol var, starting at y0; pivot = lowest q-part of df/dvar at y0, a unit
    monomial times q^op.  Returns (series, op); the series is determined modulo q^(order + 1 - op)."""
    der = r.subs(f.derivative(var), {var: y0})
    op = qorder(r, der)
    piv = qcoeff(r, der, op)
    ipiv = r.inv_monomial(piv)
    y = y0
    for _ in range(4 * order + 8):
        res = r.subs(f, {var: y})
        k = qorder(r, res)
        if k is None:
            break
        assert k > op, ("not a root at the pivot order", var, k, op, qcoeff(r, res, k))
        y = r.red(y - qcoeff(r, res, k) * r.g['q']**(k - op) * ipiv)
    assert r.subs(f, {var: y}) == 0
    return y, op, piv


def inverse(r, y, order):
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


def unit_subs(r, f, key, val, order):
    return r.subs(f, {key: val, 'i' + key: inverse(r, val, order)})


def ldiff(r, f, key):
    """derivative in a unit symbol key with its inverse symbol"""
    return r.red(f.derivative(key) - r.g['i' + key]**2 * f.derivative('i' + key))


def to_sympy(r, f):
    sy = {n: sp.Symbol(n) for n in r.names}
    for u in r.units:
        sy['i' + u] = 1 / sy[u]
    return sum((sp.Rational(int(c.p), int(c.q)) * sp.Mul(*[sy[n]**k for n, k in zip(r.names, e) if k])
                for e, c in f.terms()), sp.Integer(0))


def base(order, profile, reflect):
    r, ch, lam = own_conic.build(2, 1, 3, order, 1, 2, profile, reflect)
    g = r.g
    q, P = g['q'], g['P']
    rows = {k: ch.row(k) for k in ROWNAMES if k not in ('C3', 'W11')}
    sgn = -1 if reflect else 1  # the reflected chart feeds d as c: W-odd rows change sign (REVIEW_2)
    # z <- W31 (unit pivot at weight 0)
    f = rows['W31']
    piv = r.part(r.subs(f.derivative('z'), {'q': r.zero, 'P': r.zero, 'z': r.zero}), 0)
    ipiv = r.inv_monomial(piv)
    Z = r.zero
    for _ in range(3 * order + 4):
        res = r.subs(f, {'z': Z})
        if res == 0:
            break
        Z = r.red(Z - r.low(res)[1] * ipiv)
    assert r.subs(f, {'z': Z}) == 0
    log('W31 z pivot', piv)
    W = r.subs(rows['W30'], {'z': Z})
    pp, op, ppiv = solve_small(r, W, 'P', r.red(q / 16), order)
    log('W30 affine root: P pivot order', op, 'coefficient', ppiv, '; P determined modulo q^%d' % (order + 1 - op))
    log('P =', [str(qcoeff(r, pp, k)) for k in range(0, 4)])
    zz = r.subs(Z, {'P': pp})
    on = {k: r.subs(v, {'z': Z}) for k, v in rows.items()}
    on = {k: r.subs(v, {'P': pp}) for k, v in on.items()}
    return r, ch, lam, pp, zz, on, op, sgn


def explore(order, reflect):
    r, ch, lam, pp, zz, on, op, sgn = base(order, 'general', reflect)
    for k, v in on.items():
        o = qorder(r, v)
        log(k, 'first q-order', o, (to_sympy(r, qcoeff(r, v, o)).factor() if o is not None and len(qcoeff(r, v, o)) < 60
                                    else (len(qcoeff(r, v, o)) if o is not None else '')))


def solve_unit(r, f, key, y0, order):
    """root of f = 0 for the unit symbol key near y0 (a unit monomial); Hensel in q.
    Returns (series, op): pivot q^op; the series is determined modulo q^(order + 1 - op) by f mod q^(order+1)."""
    der = unit_subs(r, ldiff(r, f, key), key, y0, order)
    op = qorder(r, der)
    piv = qcoeff(r, der, op)
    ipiv = r.inv_monomial(piv)
    y = y0
    for _ in range(4 * order + 8):
        res = unit_subs(r, f, key, y, order)
        k = qorder(r, res)
        if k is None:
            break
        assert k > op, ("not a root at the pivot order", key, k, op, qcoeff(r, res, k))
        y = r.red(y - qcoeff(r, res, k) * r.g['q']**(k - op) * ipiv)
    return y, op, piv


def conditions(order, reflect, xrow='H42'):
    r, ch, lam, pp, zz, on, op, sgn = base(order, 'general', reflect)
    g = r.g
    X0 = r.red(Q(256, 9) * g['c'] * g['V'])
    Xs, ox, px = solve_unit(r, on[xrow], 'X', X0, order)
    log(xrow, 'X pivot order', ox, 'coefficient', px, '; X determined modulo q^%d (rows mod q^%d)' % (order + 1 - ox, order + 1))
    log('X =', [str(qcoeff(r, Xs, k)) for k in range(0, 3)])
    out = {}
    for k, v in on.items():
        if k == xrow:
            continue
        w = unit_subs(r, v, 'X', Xs, order)
        o = qorder(r, w)
        out[k] = (o, qcoeff(r, w, o) if o is not None else None)
        log(k, 'on the X graph: first q-order', o,
            to_sympy(r, out[k][1]).factor() if o is not None and len(out[k][1]) < 80 else (len(out[k][1]) if o is not None else ''))
    return r, out


SIG2 = Q(-297, 370688)
NUMPROF = False
W4 = Q(1657, 352) - 4


def final(order, reflect, xrow='H42'):
    """o = 1657/352, K0 = 0 substituted after building the general chart; V = S1/c with S1^2 = SIG2."""
    r, ch, lam = own_conic.build(2, 1, 3, order, 1, 2, 'general', reflect)
    g = r.g
    iS = r.names.index('S1')
    old = r.red

    def red(y, order=None):  # reduce S1^2 -> SIG2 and iS1 -> S1/SIG2
        p = old(y, order)
        if p == 0:
            return p
        data = {}
        for ex, cf in p.terms():
            m = list(ex)
            k = m[r.names.index('iS1')]
            m[r.names.index('iS1')] = 0
            m[iS] += k
            cf = cf / SIG2**k
            v = m[iS] // 2
            m[iS] %= 2
            key = tuple(m)
            data[key] = data.get(key, Q(0)) + cf * SIG2**v
        return r.ctx.from_dict({k: v for k, v in data.items() if v != 0})
    r.red = red
    prof_sub = {'w4': r.ctx.constant(W4), 'iw4': r.ctx.constant(1 / W4),
                'lFG': r.red(-(4 + W4) * g['omG'] / 2)}
    if NUMPROF:  # random rational profiles with K0 = 0 and o lGG + mFGG = 0 (the H40 condition)
        import random
        rnd = random.Random(5122026)
        vals = {n: Q(rnd.randint(1, 50), rnd.randint(1, 50)) * rnd.choice((1, -1))
                for n in ('b', 'hF', 'hFF', 'hFFF', 'hFFFF', 'omG', 'lFF', 'lGG', 'mFFF', 'mFFG', 'mGGG')}
        vals['lFG'] = -(4 + W4) * vals['omG'] / 2
        vals['mFGG'] = -(4 + W4) * vals['lGG']
        log('numeric profile', {k: str(v) for k, v in vals.items()})
        prof_sub.update({k: r.ctx.constant(v) for k, v in vals.items()})

    def fix(y):
        return r.red(r.subs(y, prof_sub))
    ch.field = {k: fix(v) for k, v in ch.field.items()}
    rows = {k: fix(ch.row(k)) for k in ROWNAMES if k not in ('C3', 'W11')}
    q, P = g['q'], g['P']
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
    pp, op, ppiv = solve_small(r, W, 'P', r.red(q / 16), order)
    log('W30: P pivot order', op, ppiv, '; P mod q^%d' % (order + 1 - op))
    zz = r.subs(Z, {'P': pp})
    on = {k: r.subs(r.subs(v, {'z': Z}), {'P': pp}) for k, v in rows.items()}
    X0 = r.red(Q(256, 9) * g['c'] * g['V'])
    Xs, ox, px = solve_unit(r, on[xrow], 'X', X0, order)
    log(xrow, ': X pivot order', ox, px, '; X mod q^%d' % (order + 1 - ox))
    onx = {k: unit_subs(r, v, 'X', Xs, order) for k, v in on.items()}
    H = onx['H30']
    k5 = qorder(r, H)
    log('H30 on the X graph: first order', k5, to_sympy(r, qcoeff(r, H, k5)).factor())
    V0 = r.red(g['S1'] * g['ic'])
    H0 = unit_subs(r, H, 'V', V0, order)
    log('H30 at V = S1/c: first order', qorder(r, H0))
    # H30 is known modulo q^order only (X enters H30 at the order of its pivot): truncate one order lower
    Hcut = r.red(H, order - 1)
    Vs, ov, pv = solve_unit(r, Hcut, 'V', V0, order - 1)
    log('H30: V pivot order', ov, pv, '; V mod q^%d' % (order - ov))
    prec = order - ov - 1  # last q-order of V that is determined
    log('V =', [str(qcoeff(r, Vs, k)) for k in range(prec + 1)])

    rows_done = {}
    if NUMPROF:
        # the remaining rows on the full graph, at the full truncation (profiles numeric: see NUMPROF)
        for k, v in onx.items():
            if k in (xrow, 'W30', 'W31'):
                continue
            y = unit_subs(r, v, 'V', Vs, order)
            o = qorder(r, y)
            rows_done[k] = o
            log('row', k, 'on the full graph: first q-order', o, '(truncation q^%d)' % order,
                to_sympy(r, qcoeff(r, y, o)).factor() if o is not None and len(qcoeff(r, y, o)) < 60 else
                (len(qcoeff(r, y, o)) if o is not None else ''))
    # tangency tests need everything modulo q^(prec+1) only
    Xs, Vs, pp, zz, Z = (r.red(y, prec) for y in (Xs, Vs, pp, zz, Z))
    r.order = prec

    def both(y):
        return r.red(unit_subs(r, unit_subs(r, r.red(y), 'X', Xs, prec), 'V', Vs, prec), prec)
    Xg = both(Xs)
    Pg, Zg = both(pp), both(zz)
    log('X graph =', [str(qcoeff(r, Xg, k)) for k in range(prec + 1)])
    field = {k: both(r.subs(r.subs(v, {'z': Z}), {'P': pp})) for k, v in ch.field.items()
             if k not in ('z', 'P', 'X', 'iX', 'V', 'iV')}

    def D(y):
        return r.red(sum((r.red(y.derivative(k) * v, prec) for k, v in field.items() if v != 0), r.zero), prec)

    def fld(k, v):
        return both(r.subs(r.subs(ch.field[k], {'z': Z}), {'P': pp}))
    tests = {'TX': r.red(D(Xg) - fld('X', None), prec), 'TV': r.red(D(r.red(Vs, prec)) - fld('V', None), prec),
             'TP': r.red(D(Pg) - fld('P', None), prec), 'Tz': r.red(D(Zg) - fld('z', None), prec)}
    for k, v in tests.items():
        o = qorder(r, v)
        log(k, 'first q-order (determined through q^%d)' % prec, o,
            to_sympy(r, qcoeff(r, v, o)).factor() if o is not None and len(qcoeff(r, v, o)) < 60 else '')

def sens(order, reflect):
    """q-order of the total P-derivative (P and z = Z(q, P)) of every row on the (P, z) graph, and of the
    X- and V-derivatives of H30, H41, H42 there (X at 256/9 c V): the precision bookkeeping of the final stage."""
    r, ch, lam = own_conic.build(2, 1, 3, order, 1, 2, 'general', reflect)
    g = r.g
    q = g['q']
    rows = {k: ch.row(k) for k in ('W31', 'W30', 'H30', 'H41', 'H42', 'H40', 'H43', 'H44')}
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
    pp, op, ppiv = solve_small(r, W, 'P', r.red(q / 16), order)
    ZP = r.subs(Z.derivative('P'), {'P': pp})
    zz = r.subs(Z, {'P': pp})
    X0 = r.red(Q(256, 9) * g['c'] * g['V'])
    for k, v in rows.items():
        dP = r.subs(r.subs(v.derivative('P'), {'z': zz, 'P': pp}) + r.subs(v.derivative('z'), {'z': zz, 'P': pp}) * ZP, {})
        dP = unit_subs(r, r.red(dP), 'X', X0, order)
        val = unit_subs(r, r.subs(r.subs(v, {'z': Z}), {'P': pp}), 'X', X0, order)
        dX = unit_subs(r, ldiff(r, r.subs(r.subs(v, {'z': Z}), {'P': pp}), 'X'), 'X', X0, order)
        dV = unit_subs(r, ldiff(r, r.subs(r.subs(v, {'z': Z}), {'P': pp}), 'V'), 'X', X0, order)
        log(k, 'v(d/dP)', qorder(r, dP), ' v(d/dX)', qorder(r, dX), ' v(d/dV)', qorder(r, dV), ' v(row at X0)', qorder(r, val))


def main():
    stage, order = sys.argv[1], int(sys.argv[2])
    global NUMPROF
    NUMPROF = 'numprof' in sys.argv[3:]
    if stage == 'final':
        final(order, 'reflect' in sys.argv[3:], next((a for a in sys.argv[3:] if a.startswith('H')), 'H42'))
    reflect = 'reflect' in sys.argv[3:]
    if stage == 'explore':
        explore(order, reflect)
    elif stage == 'sens':
        sens(order, reflect)
    elif stage == 'conditions':
        conditions(order, reflect, sys.argv[3] if len(sys.argv) > 3 and sys.argv[3].startswith('H') else 'H42')
    log('complete')


if __name__ == '__main__':
    main()
