"""Fork B (REVIEW_3): the stationary conic at sampled valuations with 1 < p < 2 (own solve sequence).

Chart: REVIEW_2's fixed-valuation chart (own_conic.build; rows from review/eng.py), t = q^N, x = X q^(-M),
D = q^(-K) E.  Here: z <- W31 (unit pivot), P <- W30 at the axial root (P0 = 0) or the affine root
(P0 = L (1 - f)/16 to leading order, L = q^(K-N)), then every other row and the tangency defects
T_P = E(P_graph) - field(P), T_z on the (P, z) graph: first q-order, the coefficient, and whether that
order is determined (P is determined modulo q^(order + 1 - op)).
Usage: B_cones.py N M K order profile [reflect]   (profile: general, Kzero, omF4)
"""
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'c2'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import own_conic  # noqa: E402
from own_lib import ROWNAMES  # noqa: E402
from flint import fmpq as Q  # noqa: E402
from B_last import qorder, qcoeff, to_sympy, log  # noqa: E402


SUBST = {}


def solve_small(r, f, var, y0, order, ch=None):
    der = r.subs(f.derivative(var), {var: y0})
    op = qorder(r, der)
    piv = qcoeff(r, der, op)
    if len(piv) != 1:
        if ch is None:
            return None, op, piv
        # a non-monomial unit pivot: the symbol S2 stands for it (as in review/c2/own_conic.py)
        ch.put('S2', ch.E(piv))
        SUBST['S2'] = piv
        ipiv = r.g['iS2']
    else:
        ipiv = r.inv_monomial(piv)
    y = y0
    for _ in range(4 * order + 8):
        res = r.subs(f, {var: y})
        k = qorder(r, res)
        if k is None:
            break
        if k <= op:
            return None, ('not a root', k, op), qcoeff(r, res, k)
        y = r.red(y - qcoeff(r, res, k) * r.g['q']**(k - op) * ipiv)
    return y, op, piv


def main():
    N, M, K, order = (int(a) for a in sys.argv[1:5])
    profile = sys.argv[5]
    reflect = 'reflect' in sys.argv[6:]
    r, ch, lam = own_conic.build(N, M, K, order, K - N, 2 * (K - N), profile, reflect)
    g = r.g
    q, X, V = g['q'], g['X'], g['V']
    log(f'p={Q(K, N)} m={Q(M, N)} delta={Q(K - M, N)}: v(L)={Q(K - N, N)} v(A)={Q(K - M, N)} '
        f'v(F)={Q(2 * (K - M) - N, N)} v(e)/2={Q(K, 2 * N)} profile {profile} reflect {reflect} order {order}')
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
    assert r.subs(f, {'z': Z}) == 0
    W = r.subs(rows['W30'], {'z': Z})
    # leading part of W30 as a polynomial in the scaled rate w = P / L
    s = K - N
    lw = W
    lo = qorder(r, r.subs(lw, {'P': r.red(g['w'] * q**s)}))
    lead = qcoeff(r, r.subs(lw, {'P': r.red(g['w'] * q**s)}), lo)
    log('W30 leading form in w = P/L at q^%d:' % lo, to_sympy(r, lead).factor())
    Fq = 2 * (K - M) - N
    if profile == 'omF4':
        f0 = r.zero
    else:
        f0 = r.red(-g['w4'] * X**2 * g['iV']) if Fq == s else r.zero  # f = F/(V L) on the F = L tie
    roots = [('axial', r.zero), ('affine', r.red((1 - f0) * q**s / 16))]
    for a in sys.argv[6:]:
        if a.startswith('w='):
            roots.append(('third', r.red(Q(a[2:]) * q**s)))
    only = [a[5:] for a in sys.argv[6:] if a.startswith('only=')]
    if only:
        roots = [x for x in roots if x[0] in only]
    for name, y0 in roots:
        SUBST.clear()
        pp, op, pv = solve_small(r, W, 'P', y0, order, ch)
        if pp is None:
            log(name, ': no simple root at', y0, op, to_sympy(r, pv).factor() if hasattr(pv, 'terms') else pv)
            continue
        known = order + 1 - op
        log(name, ': W30 P pivot order', op, pv, '; P determined modulo q^%d' % known)
        zz = r.subs(Z, {'P': pp})
        sub = {'P': pp, 'z': zz}
        field = {k: r.subs(v, sub) for k, v in ch.field.items() if k not in ('P', 'z')}

        def D(y):
            return r.red(sum((r.red(y.derivative(k) * v) for k, v in field.items() if v != 0), r.zero))
        tests = {'T_P': r.red(D(pp) - r.subs(ch.field['P'], sub)),
                 'T_z': r.red(D(zz) - r.subs(ch.field['z'], sub))}
        for k, v in rows.items():
            if k in ('W30', 'W31'):
                continue
            tests[k] = r.subs(v, sub)
        for k, v in tests.items():
            o = qorder(r, v)
            if o is None:
                log('  ', name, k, 'zero through q^%d' % order)
                continue
            cf = qcoeff(r, v, o)
            ex = to_sympy(r, cf)
            if 'S2' in SUBST:
                import sympy as sp
                pv_ = to_sympy(r, SUBST['S2'])
                ex = ex.subs({sp.Symbol('S2'): pv_, sp.Symbol('iS2'): 1 / pv_})
            log('  ', name, k, 'first q-order', o, ex.factor() if len(cf) < 200 else f'{len(cf)} terms')
    log('complete')


if __name__ == '__main__':
    main()
