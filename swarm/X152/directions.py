"""Exact checks for finite non-isotropic directions, directions.md.

Uses the principal system and correction columns of cones.py. The
modular pivots below select a subsystem only. Check the proposed ideal
membership on all monomials, exactly over Q.
"""
from itertools import permutations
from math import lcm

from flint import fmpq, fmpq_poly, fmpz_mat, nmod_mat

from cones import Principal, transverse


def products(fs, second, bound=11):
    """Even monomial multipliers without z in a weighted degree bound."""
    weights = [1, 1, 2]+([3, 3] if second else [1, 1])
    parity = [0, 1, 1, int(second), int(not second)]

    def degree(m):
        return sum(i*v for i, v in zip(m, weights))

    def odd(m):
        return sum(i*v for i, v in zip(m, parity)) % 2

    def monomials(d, size):
        if not size:
            yield ()
            return
        w = weights[size-1]
        for i in range(1+d//w):
            for mm in monomials(d-i*w, size-1):
                yield (*mm, i)

    out = []
    for f in fs:
        den = lcm(*(int(c.q) for c in f.to_dict().values()))
        assert all(m[:2] == (0, 0) for m in f.to_dict())
        v = {tuple(map(int, m[2:])): int(c*den) for m, c in f.to_dict().items()}
        assert all(not odd(m) for m in v)
        for pp in monomials(bound-max(map(degree, v)), 5):
            if odd(pp) or pp[-1]:
                continue
            out.append({tuple(x+y for x, y in zip(m, pp)): c for m, c in v.items()})
    return out


def pivots(c):
    r, b = c.rref()
    piv = []
    pos = 0
    for i in range(b):
        while not r[i, pos]:
            pos += 1
        piv.append(pos)
        pos += 1
    return piv


def horizontal(data, D, second):
    fs = []
    for key in ('f', 'v', 'm', 'b'):
        f = data[key]
        for _ in range(1 if key == 'f' else 7):
            fs.append(f.subs(dict(p=1, y=0)))
            f = D(f)
    V = products(fs, second)
    target = (0, 0, 0, 2, 0)  # j^2
    mons = sorted(set().union(*(v.keys() for v in V))-{target})+[target]
    index = {m: k for k, m in enumerate(mons)}
    c = nmod_mat(len(V), len(mons), 65521)
    for k, v in enumerate(V):
        for m, d in v.items():
            c[k, index[m]] = d
    i0, j0 = pivots(c.transpose()), pivots(c)
    assert len(i0) == len(j0)
    b = fmpz_mat([[V[i].get(mons[j], 0) for i in i0] for j in j0])
    d = fmpz_mat([[int(mons[j] == target)] for j in j0])
    x = b.solve(d)
    v = fmpz_mat([[V[i].get(m, 0) for i in i0] for m in mons])
    assert (v*x).entries() == [0]*(len(mons)-1)+[1]
    print('Pair', 1+int(second), 'zero-slope identity j^2 checked over Q.',
          len(V), 'products,', len(mons), 'monomials,', len(i0), 'pivots,',
          sum(bool(t) for t in x.entries()), 'nonzero multipliers.')


def rank(M, indices):
    """Fraction-free rank over Q(t)."""
    V = [[row[i] for i in indices] for row in M]
    r = 0
    for j in range(len(indices)):
        piv = next((k for k in range(r, len(V)) if V[k][j]), None)
        if piv is None:
            continue
        V[r], V[piv] = V[piv], V[r]
        for k in range(r+1, len(V)):
            row = [v*V[r][j]-u*V[k][j] for v, u in zip(V[k], V[r])]
            if any(row):
                d = next(x for x in row if x)
                for f in row:
                    d = d.gcd(f)
                V[k] = [f//d for f in row]
            else:
                V[k] = row
        r += 1
    return r


def det(cols):
    d = fmpq_poly([])
    for jj in permutations(range(5)):
        v = fmpq_poly([(-1)**sum(a > b for i, a in enumerate(jj) for b in jj[i+1:])])
        for i, j in enumerate(jj):
            v *= cols[i][j]
        d += v
    return d


def correction(pr):
    R = transverse(pr)
    T = fmpq_poly([0, 1])

    def value(f, x, y, w):
        return sum((x**int(a)*y**int(b)*w**int(d)*c
                    for (a, b, _, d, _), c in f.to_dict().items()), fmpq_poly([]))

    for args in [(T*T+4*T+2, T*T-2, -4*T*(T+1)), (1, 1, 0), (1, -1, 0)]:
        x, y, w = args
        assert (w+2*y)**2 == 2*(x*x+y*y)
        M = [[value(f, *args) for f in row] for row in R]
        I = [0, 1, 2, 3, 5]
        profile = [rank(M, ix) for ix in
                   [I[:3], I[:3]+[4], I[:4]+[6], I[:3]+[5], I,
                    [*I, 4, 6, 7, 9], I+[8], list(range(10))]]
        if x == 1:
            assert profile == [3, 3, 3, 4, 4, 4, 5, 5]
        else:
            assert profile == [3, 3, 4, 4, 5, 5, 6, 6]
        print('Conic', args, 'ranks', profile)

    Q, D = pr.q1
    assert Q['f'].subs(dict(p=1, a=fmpq(2, 3), j=0, z=0, w=0, h=0)) == (
        4*(117*pr.C.gen(1)**2+145)/81)
    assert Q['C43'].subs(dict(p=1, a=fmpq(2, 3), j=0, z=0, w=0, h=0)) == (
        -64*(39*pr.C.gen(1)**2+155)/405)
    for t in (1, -1):
        y, w = t+T, -T+t*T*T/4
        assert not ((w+2*y)**2-2*(1+y*y)) % (T**3)
        M = [[value(row[k], 1, y, w) % (T**3) for row in R[:5]] for k in range(10)]
        for i in (3, 4):
            for j in (7, 8, 9):
                q = det(M[:3]+[M[i], M[j]]) % (T**3)
                assert q == (226492416*t*T*T if (i, j) == (3, 8) else 0)

        def at(f):
            terms = f.subs(dict(p=1, y=t, a=0, w=0, h=0, j=0, z=0)).to_dict()
            return sum(terms.values(), fmpq(0))

        # The first directional derivative is affine in X and the
        # second is quadratic. Three evaluations suffice for both.
        for X in range(3):
            def direction(f):
                return (f.derivative('a')/8-t*f.derivative('w')/16+
                        t*f.derivative('h')/8+f.derivative('j')+X*f.derivative('z'))
            f, col = Q['f'], []
            for i in range(5):
                assert not at(direction(f))
                col.append(at(direction(direction(f)))/2)
                f = D(f)
            for j in (7, 8, 9):
                v = det(M[:3]+[col, M[j]])[0]
                assert v == (-9437184*t if j == 8 else 0)
        print('Slope', t, 'quadratic determinants give j ~ 24 (y-t)^2.')


def main():
    pr = Principal()
    horizontal(*pr.q1, False)
    horizontal(*pr.q2, True)
    correction(pr)
    print('PASS. Finite non-isotropic directions.')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
