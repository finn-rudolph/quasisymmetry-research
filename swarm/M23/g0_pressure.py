"""The class G = 0 with current and pressure: P = T = 0, i.e. tau = I2 - nu/kappa^2, sigma = kappa'/(nu kappa),
kappa'' = -nu^2 kappa + nu^2/kappa^3, kappa'^2 = 2 nu^2 A - nu^2 kappa^2 - nu^2/kappa^2 (A = energy constant, eta = 1).
Q2, C3, Q3 on this class as Laurent polynomials in kappa plus kappa*kappa' terms (exact)."""
from flint import fmpq, fmpq_mpoly_ctx, Ordering
from engine_p import EngineP
E = EngineP()
g = E.g
E.setB(); E.first_order()
c2, Q2 = E.level(2)
c3, Q3 = E.level(3)
zero = {('P%d' % i): fmpq(0) for i in range(E.kmax + 1)}
zero.update({('T%d' % i): fmpq(0) for i in range(E.kmax + 1)})
# ring for the reduced form: variables x = kappa^2 (Laurent via xi = 1/x), w = kappa*kappa', A, constants
cn = ['nu', 'nui', 'A', 'b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'j2', 'I2', 'pp', 'I4', 'pp2']
ctx = fmpq_mpoly_ctx.get(['xi', 'x', 'w'] + cn, Ordering.lex)
G = dict(zip(['xi', 'x', 'w'] + cn, ctx.gens()))
def reduce_class(p):
    """p polynomial in L, k0, k1, constants -> coefficients in the basis x^m (m integer), w x^m, using
    k1^2 = 2 nu^2 A - nu^2 x - nu^2/x, k1 = w/k0; total kappa-parity must be even."""
    p = E.red(p.subs(zero))
    out = ctx.from_dict({})
    iL, ik0, ik1 = E.idx['L'], E.idx['k0'], E.idx['k1']
    k1sq = 2 * G['nu'] ** 2 * G['A'] - G['nu'] ** 2 * G['x'] - G['nu'] ** 2 * G['xi']
    for m, c in p.to_dict().items():
        e = m[ik0] - m[iL]            # power of kappa
        j = m[ik1]
        term = ctx.from_dict({tuple([0] * (3 + len(cn))): c})
        for nm in cn:
            if nm in E.idx and m[E.idx[nm]]:
                term = term * G[nm] ** int(m[E.idx[nm]])
        # k1^j = (k1^2)^(j//2) * (w/kappa)^(j%2)
        term = term * k1sq ** int(j // 2)
        if j % 2:
            term = term * G['w']; e -= 1
        assert e % 2 == 0, 'odd kappa power'
        h = e // 2
        term = term * (G['x'] ** int(h) if h >= 0 else G['xi'] ** int(-h))
        out = out + term
    out = divmod(out, G['xi'] * G['x'] - 1)[1]
    return divmod(out, G['nui'] * G['nu'] - 1)[1]
def show(name, p):
    r = reduce_class(p)
    # collect by (power of x, power of w)
    d = {}
    for m, c in r.to_dict().items():
        key = (int(m[1]) - int(m[0]), int(m[2]))
        mm = list(m); mm[0] = mm[1] = mm[2] = 0
        d.setdefault(key, {})[tuple(mm)] = c
    print('==', name)
    for key in sorted(d):
        print('   kappa^%d * (kappa kappa\')^%d :' % (2 * key[0], key[1]), ctx.from_dict(d[key]))
    return d
dQ2 = show('Q2', Q2)
dC3 = show('C3', c3[2])
dQ3 = show('Q3', Q3)
