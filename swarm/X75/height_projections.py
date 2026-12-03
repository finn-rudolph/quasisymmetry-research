"""Projection tests for the first three prolongations of Xi at fixed profiles.

Use X64's characteristic-zero universal polynomials. The partial degree is in
(a,u,v); the three excluded coordinates t,c,d are units on the phase chart.
Only coefficients near the highest partial degree of a resultant are assembled.
"""
from functools import lru_cache
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import sys

from flint import fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X64' / 'lane'))
from universal_r4 import universal


MOVING = (1, 4, 5)


def degree_layers(poly, indices):
    layers = {}
    for ex, co in poly.terms():
        degree = sum(ex[i] for i in indices)
        layers.setdefault(degree, {})[ex] = co
    return {d: poly.context().from_dict(row) for d, row in layers.items()}


def sylvester_terms(f, g):
    """Signed products in the Sylvester determinant; f,g are low degree first."""
    m, n = len(f) - 1, len(g) - 1
    rows = []
    for row, count in ((f, n), (g, m)):
        for i in range(count):
            rows.append([None]*i + list(row) + [None]*(count-i-1))
    for perm in permutations(range(m+n)):
        terms = tuple(rows[i][j] for i, j in enumerate(perm))
        if None in terms:
            continue
        inversions = sum(perm[i]>perm[j] for j in range(m+n) for i in range(j))
        yield (-1)**inversions, terms


def leading_resultant(f, g, layers, ring):
    products = tuple(sylvester_terms(f, g))
    maxima = {idx: max(row) for idx, row in layers.items()}
    degree = max(sum(maxima[idx] for idx in term) for _, term in products)

    @lru_cache(None)
    def coefficient(term, d):
        if not term:
            return ring.constant(int(d == 0))
        bound = sum(maxima[idx] for idx in term)
        if d > bound or d < 0:
            return ring.constant(0)
        i, *rest = term
        return sum((p * coefficient(tuple(rest), d-e) for e, p in layers[i].items()
                    if e >= d-bound+maxima[i]), ring.constant(0))

    for d in range(degree, -1, -1):
        ans = sum((sign * coefficient(term, d) for sign, term in products), ring.constant(0))
        if ans:
            return d, ans
    raise ArithmeticError('zero resultant')


def line_top(rows, base, direction):
    """Total homogeneous top parts after the phase scaling and eta of weight 2."""
    ring = fmpq_mpoly_ctx.get(('s','eta'))
    s, eta = ring.gens()
    cache = {}
    def power(i, e):
        if (i,e) not in cache:
            cache[i,e] = (base[i] + s*direction[i])**e
        return cache[i,e]
    ans = []
    for row in rows:
        out = ring.constant(0)
        term_weights = []
        for j,p in enumerate(row):
            degree = max(sum(ex[:6]) for ex,_ in p.terms())
            term_weights.append(degree+2*j)
            for ex,co in p.terms():
                if sum(ex[:6]) != degree:
                    continue
                assert not any(ex[6:-1])
                term = eta**j*co
                for i in range(6):
                    term *= power(i,ex[i])
                out += term
        assert len(set(term_weights)) == 1
        assert out.degrees()[1] == len(row)-1
        ans.append(out)
    return ans


def separate_coefficients(poly):
    """Retain coefficients free of every lower constant and evaluate delta=1."""
    ring = fmpq_mpoly_ctx.get(('t','c','d'))
    coeffs = {}
    bad = set()
    for ex,co in poly.terms():
        key = tuple(ex[i] for i in MOVING)
        if any(ex[6:-1]):
            bad.add(key)
            continue
        spatial = (ex[0],ex[2],ex[3])
        store = coeffs.setdefault(key,{})
        store[spatial] = co + store.get(spatial, 0)
    return {key: ring.from_dict(d) for key,d in coeffs.items() if key not in bad}


def at_point_top(f, point):
    deg = max(sum(ex[:6]) for ex,_ in f.terms())
    ans = Fraction(0)
    for ex,co in f.terms():
        if sum(ex[:6]) != deg:
            continue
        assert not any(ex[6:-1])
        term = Fraction(int(co.p),int(co.q))
        for i,value in enumerate(point):
            term *= value**int(ex[i])
        ans += term
    return ans


def main():
    ring, rows = universal()
    indexed = [[(i,j) for j in range(len(r))] for i,r in enumerate(rows)]
    layers = {(i,j): degree_layers(p, MOVING) for i,r in enumerate(rows) for j,p in enumerate(r)}
    gcd = None
    degrees = []
    for i,j in ((0,1),(0,2),(1,2)):
        d, lead = leading_resultant(indexed[i],indexed[j],layers,ring)
        degrees.append(d)
        coeffs = separate_coefficients(lead)
        print('R',i+1,j+1,'partial degree',d,'terms',len(lead),
              'parameter-free coefficients',len(coeffs),flush=True)
        if coeffs:
            for key,c in coeffs.items():
                gcd = c if gcd is None else gcd.gcd(c)
            print('common content (delta=1)',gcd.factor(),flush=True)
        if (i,j)==(0,1):
            assert len(coeffs) == 11
            assert gcd == gcd.context().term(exp_vec=(14,14,14))
    base = (1,2,3,5,7,11)
    direction = (0,3,0,0,11,1)
    pol = line_top(rows,base,direction)
    q = [pol[i].resultant(pol[j],1) for i,j in ((0,1),(0,2),(1,2))]
    line_degrees = [int(v.degrees()[0]) for v in q]
    line_gcd = q[0].gcd(q[1]).gcd(q[2])
    print('top on line at fixed t,c,d',base,direction,'degrees',line_degrees,
          'gcd',line_gcd.factor(),flush=True)
    assert line_degrees == degrees == [14,17,20] and line_gcd.is_one()
    # The degree-four leading part of T has factor 184*t+400*(c-d).
    t,c = Fraction(1),Fraction(3)
    d = c+184*t/400
    fixed = (t,Fraction(2),c,d,Fraction(0),Fraction(7))
    zero = at_point_top(rows[0][2],fixed)
    slope = at_point_top(rows[0][2],fixed[:4]+(1,)+fixed[5:])-zero
    assert slope
    u = -zero/slope
    point = fixed[:4]+(u,)+fixed[5:]
    value = at_point_top(rows[1][2],point)
    print('infinite eta check: top A=0 at',point,'top D0=',value,flush=True)
    assert at_point_top(rows[0][2],point)==0 and value


if __name__ == '__main__':
    main()
