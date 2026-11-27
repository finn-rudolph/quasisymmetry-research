# Last updated 2026-11-27 09:20 by the referee of X47 (Claude Opus 5.5)
"""Referee check of BPLANE's gcd, written without flint or the lane's code (Python standard library only).
Reads the two certificate JSONs (field D: coefficients of D(z), ascending), divides each exactly by
G = z^11 (8z-1)^9 (24z-1)^4 (32z-1)^8 (312z+1) (3z-5) over Q (exact synthetic division, remainder asserted 0),
then shows gcd(D1/G, D2/G) = 1 over Q: the quotients' leading and trailing coefficients and all denominators are prime
to a random 62-bit prime q, and gcd(D1/G mod q, D2/G mod q) has degree 0 (Gauss: the monic gcd over Q has
coefficients in Z_(q) and its reduction divides the gcd mod q). Also prints the exact z-adic orders.
usage: ref_gcd.py CERT1 CERT2"""
import sys, json, hashlib, random
from fractions import Fraction

def load(path):
    raw = open(path, 'rb').read()
    print(path.split('/')[-1], 'file sha256', hashlib.sha256(raw).hexdigest(), flush=True)
    return [Fraction(c) for c in json.loads(raw)['D']]

def divide_linear(p, a, b):
    """p (ascending) / (a z + b); returns quotient, remainder (exact)."""
    hi = p[::-1]
    # synthetic division by the root -b/a, then scale by 1/a
    root = Fraction(-b, a); q = []; acc = Fraction(0)
    for c in hi:
        acc = acc * root + c; q.append(acc)
    rem = q.pop()
    q = [c / a for c in q]
    return q[::-1], rem

def strip(p):
    while p and p[-1] == 0: p = p[:-1]
    return p

def polymod_gcd(f, g, q):
    f = [c % q for c in f]; g = [c % q for c in g]
    def norm(p):
        while p and p[-1] == 0: p.pop()
        return p
    f, g = norm(f), norm(g)
    while g:
        inv = pow(g[-1], -1, q)
        while len(f) >= len(g) and f:
            c = f[-1] * inv % q; s = len(f) - len(g)
            for i, gc in enumerate(g): f[s + i] = (f[s + i] - c * gc) % q
            norm(f)
        f, g = g, f
    return f

def main(c1, c2):
    G = [(0, 1, 11), (8, -1, 9), (24, -1, 4), (32, -1, 8), (312, 1, 1), (3, -5, 1)]
    Ds = [strip(load(c1)), strip(load(c2))]
    quot = []
    for D in Ds:
        print('deg D', len(D) - 1, 'z-order', next(i for i, c in enumerate(D) if c), flush=True)
        for a, b, e in G:
            for _ in range(e):
                if a == 0:
                    assert D[0] == 0; D = D[1:]
                else:
                    D, rem = divide_linear(D, a, b); assert rem == 0, (a, b)
            # one more division must fail (exact multiplicity)
            if a == 0:
                assert D[0] != 0
            else:
                _, rem = divide_linear(D, a, b); assert rem != 0, ('multiplicity above', a, b, e)
        quot.append(D)
        print('exact multiplicities confirmed; quotient degree', len(D) - 1, flush=True)
    rng = random.Random(20261127)
    for _ in range(3):
        while True:
            q = rng.randrange(2**61, 2**62) | 1
            if all(pow(w, q - 1, q) == 1 for w in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)): break
        ok = all(c.denominator % q for D in quot for c in D) and all(D[-1].numerator % q and D[0].numerator % q for D in quot)
        red = [[c.numerator * pow(c.denominator, -1, q) % q for c in D] for D in quot]
        g = polymod_gcd(red[0], red[1], q)
        print('prime', q, 'p-units ok', ok, 'deg gcd mod q', len(g) - 1, flush=True)
        if ok and len(g) - 1 == 0:
            print('RESULT: gcd(D1, D2) = z^11 (8z-1)^9 (24z-1)^4 (32z-1)^8 (312z+1) (3z-5) up to a constant, exactly over Q')
            return
    print('RESULT: undecided'); raise SystemExit(3)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
