"""Exact coefficient minors over Z[G] and modular rank witnesses."""
from math import isqrt
from flint import fmpz, fmpz_mpoly_ctx, nmod_mpoly_ctx, fmpq, fmpz_poly
from coefficients import present, matrix
from matfast import interpolate

# G = cc*g and G^2 = c0 + c1*G.
ring = fmpz_mpoly_ctx.get(("D", "W"))


class Quad:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def __len__(self):
        return len(self.a) + len(self.b)

    def __bool__(self):
        return bool(self.a) or bool(self.b)

    def __mul__(self, t):
        bd = self.b*t.b
        return Quad(self.a*t.a+bd*c0, self.a*t.b+self.b*t.a+bd*c1)

    def __sub__(self, t):
        return Quad(self.a-t.a, self.b-t.b)

    def cut(self, t):
        x = self * Quad(t.a+t.b*c1, -t.b)
        norm = t.a*t.a + (t.a*c1-t.b*c0)*t.b
        p, r = divmod(x.a, norm)
        q, s = divmod(x.b, norm)
        assert not r and not s
        return Quad(p, q)

    def mod(self):
        def red(poly):
            return modular.from_dict({k: int(v % prime) for k, v in poly.to_dict().items()})
        return red(self.a) + red(self.b)*(lift % prime)


zero = Quad(ring.constant(0), ring.constant(0))
one = Quad(ring.constant(1), ring.constant(0))


def setup(case):
    global c0, c1, cc, prime, lift, modular
    a, eq, roots = present(case)
    aa, bb, cc = [int(a.coeff(a.poly, g=j).to_dict().popitem()[1]) for j in range(3)]
    c0, c1 = -aa*cc, -bb
    disc = c1**2 + 4*c0
    assert disc > isqrt(disc)**2
    prime, root = {3: (65519, 30538), 1: (65449, 28575)}[case]
    assert fmpz(prime).is_prime()
    lift = root*cc
    assert (lift**2-c0-c1*lift) % prime == 0
    modular = nmod_mpoly_ctx.get(("D", "W"), prime)
    print(case, "quadratic ring", c0, c1, "reduction", prime, root, flush=True)
    return a, eq, roots


def coeffs(a, eq):
    """Clear denominators by one positive integer per row."""
    def convert(v):
        tab = {}
        den = fmpz(1)
        for m, c in v.to_dict().items():
            col = tuple(int(m[a.idx[s]]) for s in "RCF")
            xy = tuple(int(m[a.idx[s]]) for s in "DW")
            entry = tab.setdefault(col, [{}, {}])
            c = c/cc**int(m[0])
            assert xy not in entry[int(m[0])]
            entry[int(m[0])][xy] = c
            den = den.lcm(c.q)
        return {key: Quad(*(ring.from_dict({k: int(c*den) for k, c in u.items()})
                           for u in pair)) for key, pair in tab.items()}

    data = [convert(v) for v in matrix(a, eq)]
    cols = sorted(set(col for v in data for col in v))
    assert cols[0] == (0, 0, 0)
    return [[v.get(col, zero) for col in cols] for v in data]


def bareiss(mat, unit=one):
    """Fraction-free elimination, tracking pivot permutation signs."""
    m = [line[:] for line in mat]
    d = unit
    n = len(m)
    parity = False
    assert all(len(line) == n for line in m)
    for i in range(n-1):
        pivot = min(((len(q), j, k) for j in range(i, n)
                     for k, q in enumerate(m[j]) if i <= k and q), default=None)
        if pivot is None:
            return unit-unit
        _, u, v = pivot
        parity ^= (u != i) ^ (v != i)
        m[i], m[u] = m[u], m[i]
        for row in m:
            row[i], row[v] = row[v], row[i]
        p = m[i][i]
        for j in range(i+1, n):
            t = m[j][i]
            for k in range(i+1, n):
                if m[j][k] or t and m[i][k]:
                    m[j][k] = (p*m[j][k] - t*m[i][k]).cut(d)
        d = p
    return unit-unit-m[-1][-1] if parity else m[-1][-1]


def minor(mat, omit):
    return bareiss([row for i, row in enumerate(mat) if i not in omit])


def spec(p, value):
    """D maps to value. Keep W as a dense polynomial."""
    def univ(v):
        coeff = [0]*(int(v.degrees()[1])+1)
        for (i, j), c in v.to_dict().items():
            coeff[j] += c*value**int(i)
        return fmpz_poly(coeff)
    return Quad(univ(p.a), univ(p.b))


def dense(mat, omit):
    """Recover a bivariate determinant by interpolation in D."""
    square = [row for i, row in enumerate(mat) if i not in omit]
    degree = sum(max(int(q.degrees()[0]) for p in row for q in (p.a, p.b))
                 for row in square)
    def evaluate(i):
        return bareiss([[spec(v, i) for v in row] for row in square], spec(one, i))
    values = []
    for i in range(degree+1):
        if i % 20 == 0:
            print("D interpolation", omit, i, "of", degree, flush=True)
        values.append(evaluate(i))
    def recover(v):
        terms = {}
        for j in range(max(len(p) for p in v)):
            u = interpolate([p[j] for p in v])
            for i, z in enumerate(u.coeffs()):
                if z:
                    terms[i, j] = z
        return ring.from_dict(terms)
    p = Quad(recover([v.a for v in values]), recover([v.b for v in values]))
    assert not (spec(p, -1) - evaluate(-1))
    return p


def coord(a, v):
    """u + w G, both rational and p-integral."""
    z = []
    for i in range(2):
        c = a.coeff(v, g=i)
        assert not c or c.is_constant()
        q = c.to_dict().get((0,)*len(a.names), fmpq(0))/cc**i
        assert q.q % prime
        z.append(q)
    return z


def red_root(u):
    x, y = u
    return (int(x.p)*pow(int(x.q), -1, prime) +
            lift*int(y.p)*pow(int(y.q), -1, prime)) % prime


def check_mult(row, u, n):
    """Check n successive root conditions by monic synthetic division."""
    a, b = u
    for _ in range(n):
        x, y = fmpq(0), fmpq(0)
        q = []
        for i, j in reversed(row):
            q.append((x, y))
            x, y = i+a*x+c0*b*y, j+b*x+(a+c1*b)*y
        assert not x and not y
        row = q[:0:-1]


def bounds(p):
    return (max(int(t.total_degree()) for t in (p.a, p.b)),
            max(int(t.degrees()[1]) for t in (p.a, p.b)))


def normalized(p, roots, first):
    """Check exact factors, bounds and top W coefficients, then reduce."""
    t, w = bounds(p)
    coeff = [s.to_dict() for s in (p.a, p.b)]
    for j in range(w+1):
        row = [tuple(z.get((k, j), 0) for z in coeff) for k in range(t-j+1)]
        check_mult(row, roots[0], 42 + max(0, j-w+(1 if first else 2)))
        check_mult(row, roots[1], 1 + (j == w))
    d = modular.gens()[0]
    h = (d-red_root(roots[0]))**42 * (d-red_root(roots[1]))
    q, rem = divmod(p.mod(), h)
    assert not rem and q.total_degree() == t-43 and q.degrees()[1] == w
    print("normalized minor, total and W degrees", t-43, w, flush=True)
    return q


def generic(a, eq, roots, determinant=minor):
    mat = coeffs(a, eq)
    assert len(mat[0]) == 20
    roots = [coord(a, v) for v in roots]
    reductions = [red_root(x) for x in roots]
    assert reductions[0] != reductions[1]
    print("D exceptions modulo p", reductions, flush=True)
    f = normalized(determinant(mat, (20, 21)), roots, True)
    t, w = f.total_degree(), f.degrees()[1]
    gcd = None
    for omit in [(0, 1), (18, 21)]:
        h = normalized(determinant(mat, omit), roots, False)
        u, z = h.total_degree(), h.degrees()[1]
        res = f.resultant(h, 1)
        if gcd is None:
            assert res.degrees() == (t*z+u*w-w*z, 0)
        gcd = res if gcd is None else gcd.gcd(res)
        print("resultant degree", res.total_degree(), flush=True)
    d = modular.gens()[0]
    assert gcd == (d-reductions[0])**2 * (d-reductions[1])
    print("generic, resultant gcd", gcd.factor(), flush=True)


def exceptional(a, eq, roots):
    """At the second exceptional D, F^3 drops out of all 22 rows."""
    eq = {k: a.sub(p, D=roots[1]) for k, p in eq.items()}
    mat = coeffs(a, eq)
    assert len(mat[0]) == 19
    gcd = None
    for omit in [(19, 20, 21), (0, 1, 2)]:
        p = minor(mat, omit)
        h = p.mod()
        t, w = bounds(p)
        assert t == w == h.total_degree() and h.degrees()[0] == 0
        gcd = h if gcd is None else gcd.gcd(h)
        print("exceptional, omit", omit, "W degree", w, "gcd degree",
              gcd.total_degree(), flush=True)
        if gcd.total_degree() == 0:
            return
    raise AssertionError("exceptional gcd nonconstant")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", type=int, choices=[3, 1])
    args = parser.parse_args()
    for case in ([args.case] if args.case else (3, 1)):
        problem = setup(case)
        exceptional(*problem)
        generic(*problem, determinant=dense)
        print(case, "present, both tests passed", flush=True)
