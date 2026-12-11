"""X128 brief: is X88's raw W11 (the row the M158 referee's chart A uses, swarm/X88/raw.py 'L4_W11') in the
differential ideal of the frozen field residuals?  Test: raw W11 = alpha*W11f + gamma*D(C3f) + beta*C3f with
    C3f  = (r2 + s2)/2 - A          (field residual of the u, v components; field.txt A, eta = (r2 - s2)/2)
    W11f = D(eta) - D_e             (field residual of eta)
in the jet alphabet t, c, d, a, u, v, r_j, s_j (D r_j = r_{j+1} - u r_j, D s_j = s_{j+1} - v s_j, D of t, c, d, a
by field.txt).  alpha, gamma are read off the r3, s3 coefficients; beta exists iff the remainder vanishes on C3f = 0.
"""
import os
import sys

import sympy as sp

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M158', 'review'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'X88'))
import eng  # noqa: E402
import raw as x88  # noqa: E402

S = sp.symbols
t, c, d, a, u, v, e, P = S('t c d a u v e P')
r = {j: S('r%d' % j) for j in range(2, 5)}
s = {j: S('s%d' % j) for j in range(2, 5)}


def to_sym(terms):
    out = 0
    for co, mon in terms:
        m = sp.Rational(co.numerator, co.denominator)
        for k, ex in mon.items():
            if k in ('ti', 'ci', 'di'):
                m *= S(k[0]) ** (-ex)
            else:
                m *= S(k) ** ex
        out += m
    return sp.expand(out)


def main():
    fld = {k: to_sym(eng.parse_poly(v)) for k, v in eng.parse_file(os.path.join(eng.ROWS, 'field.txt')).items()}
    eta = (r[2] - s[2]) / 2
    Dmap = {t: fld['D_t'], c: fld['D_c'], d: fld['D_d'], a: fld['D_a'], u: r[2] - u ** 2, v: s[2] - v ** 2}
    for j in (2, 3):
        Dmap[r[j]] = r[j + 1] - u * r[j]
        Dmap[s[j]] = s[j + 1] - v * s[j]

    def Dj(f):
        return sp.expand(sum(sp.diff(f, k) * vk for k, vk in Dmap.items()))

    A = fld['A'].subs(e, eta)
    De = fld['D_e'].subs(e, eta)
    C3f = sp.expand((r[2] + s[2]) / 2 - A)
    W11f = sp.expand(Dj(eta) - De)
    DC3f = Dj(C3f)
    ch, terms = x88.row('L4_W11')
    rw = 0
    for mon, co in terms:
        m = sp.Rational(int(co.p), int(co.q))
        for k, ex in mon:
            m *= S('dl' if k == 'delta' else k) ** ex
        rw += m
    rw = sp.expand(rw)
    print('raw W11 terms', len(sp.Add.make_args(rw)), '| W11f terms', len(sp.Add.make_args(W11f)),
          '| C3f', len(sp.Add.make_args(C3f)), '| DC3f', len(sp.Add.make_args(DC3f)), flush=True)
    pr = sp.Poly(rw, r[3], s[3])
    assert pr.total_degree() <= 1
    cr3 = sp.expand(rw.coeff(r[3]))
    cs3 = sp.expand(rw.coeff(s[3]))
    # W11f has r3/2 - s3/2, DC3f has r3/2 + s3/2
    assert sp.expand(W11f.coeff(r[3]) - sp.Rational(1, 2)) == 0 and sp.expand(W11f.coeff(s[3]) + sp.Rational(1, 2)) == 0
    assert sp.expand(DC3f.coeff(r[3]) - sp.Rational(1, 2)) == 0 and sp.expand(DC3f.coeff(s[3]) - sp.Rational(1, 2)) == 0
    alpha = sp.expand(cr3 - cs3)
    gamma = sp.expand(cr3 + cs3)
    print('alpha =', sp.factor(alpha), '| gamma =', sp.factor(gamma), flush=True)
    rem = sp.expand(rw - alpha * W11f - gamma * DC3f)
    assert rem.coeff(r[3]) == 0 and rem.coeff(s[3]) == 0
    # remainder on C3f = 0: r2 = A + e', s2 = A - e' with eta = e' (A depends on eta only through e)
    ep = S('ep')
    Aep = fld['A'].subs(e, ep)
    on = sp.expand(rem.subs({r[2]: Aep + ep, s[2]: Aep - ep}, simultaneous=True))
    print('remainder terms', len(sp.Add.make_args(rem)), '| remainder on C3f = 0:', sp.simplify(on))
    if on == 0:
        beta = sp.cancel(rem / C3f)
        print('beta =', sp.factor(beta) if len(str(beta)) < 300 else str(beta)[:300])
        assert sp.expand(rw - alpha * W11f - gamma * DC3f - beta * C3f) == 0
        print('IDENTITY (checked exactly): raw W11 = alpha*W11f + gamma*D(C3f) + beta*C3f')
    else:
        print('NOT of this form')


if __name__ == '__main__':
    main()
