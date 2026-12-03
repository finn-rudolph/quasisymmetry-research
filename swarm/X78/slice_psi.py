"""Middle-quartic compatibility on a fixed-position fibre of the sevenfold.

The source state is X75's polynomial Taylor ring. All lower and recovered
profiles are held fixed under Bishop differentiation. On V(G) this agrees
with differentiating the recovered lower-level state functions.
"""
from collections import defaultdict
from math import factorial
from proj6 import load_rows

QUARTIC = frozenset(('nFFFF','nFFFG','nFFGG','nFGGG','nGGGG'))


def psi(data, positions, lower, rows6=None):
    R, ts, i = data['R'], data['ts'], data['i']
    p = ts.prime
    a = R.gen(0)
    one, zero = R.constant(1), R.constant(0)
    t, c, d = positions
    delta = 1
    b = a + delta*t
    h = lower['hF'] if isinstance(lower,dict) else lower[0]
    alpha = (h-a*a-2*delta*t*c)*pow(delta*t % p, -1, p)
    eta = (h-b*b+2*delta*t*d)*pow(delta*t % p, -1, p)
    upper = dict(data['m'], hFFF=(data['Xi'], one), hFFFF=data['h4'])
    if rows6 is None:
        rows6 = load_rows()

    # Combine by the frozen coefficient monomial before substituting the
    # recovered rational functions. This preserves cancellations between rows.
    groups = defaultdict(lambda: zero)
    for j in (1, 2, 3):
        polynomials = defaultdict(list)
        nffff = []
        for num, den, mon in rows6[f'L6_W{j}{4-j}']:
            qpart = [(v,e) for v,e in mon if v in QUARTIC]
            if qpart:
                if qpart == [('nFFFF',1)]:
                    nffff.append((num,den,[(v,e) for v,e in mon if v != 'nFFFF']))
                continue
            assert all(v != 'hFFFFF' for v,e in mon)
            key = tuple((v,e) for v,e in mon if v in upper)
            rem = [(v,e) for v,e in mon if v not in upper]
            polynomials[key].append((num,den,rem))
        normalizer = 2*i*pow(t, -j, p)*pow(factorial(j)*factorial(4-j), -1, p) % p
        assert ts.evaluate(ts.prepare(nffff,i),0) == -one*normalizer
        if j == 2:
            log_scale = 2*(a-2*c+b-2*d)
            assert ts.evaluate(ts.prepare(nffff,i),1) == -normalizer*log_scale
        scale = pow(normalizer,-1,p)
        for k, terms in polynomials.items():
            poly = ts.prepare(terms,i)
            v = ts.evaluate(poly,0)*scale
            if j == 1:
                groups[k] += 2*eta*v
            elif j == 3:
                groups[k] -= 2*alpha*v
            else:
                groups[k] += ts.evaluate(poly,1)*scale + (2*(alpha-eta)-log_scale)*v

    terms = []
    common = one
    for k,poly in groups.items():
        if not poly:
            continue
        numerator, den = one, one
        for v,e in k:
            n, d0 = upper[v]
            numerator *= n**e
            den *= d0**e
        terms.append((poly*numerator,den))
        common *= den//common.gcd(den)
    numerator = sum((n*(common//d0) for n,d0 in terms),zero)
    g = numerator.gcd(common)
    return numerator//g, common//g
