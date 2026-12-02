"""M132: polynomial first integrals and equations of the candidate's orbit, exactly mod a large prime p.

The candidate lies in Q(sqrt D) (exact_point.json). At a prime p = 1 mod 4 where D and gam^2 are squares mod p and
no denominator vanishes, it reduces to an F_p-point (both embeddings sigma+-). For orders n < p the Hurwitz sequences
mod p are faithful (n! invertible), so the derivative sequences of the orbit through the point (hz.Model) give, by
linear algebra over F_p:
  - the space of polynomials f of degree <= d in the 9 state variables with f(x(s)) constant (orders 1..N vanish);
  - the space of f with f(x(s)) = 0 identically (orders 0..N).
A kernel vector is checked to persist when N grows (it must, if it is a true integral).
Usage: python orbit_ideal.py DEG N [EMB=1] [--vars all|...]
"""
import json, sys, itertools, time
from fractions import Fraction
from math import comb
from pathlib import Path
from sympy import isprime, sqrt_mod, legendre_symbol
from flint import nmod_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hz

DEG = int(sys.argv[1]) if len(sys.argv) > 1 else 2
N = int(sys.argv[2]) if len(sys.argv) > 2 else 80
EMB = int(sys.argv[3]) if len(sys.argv) > 3 else 1
ex = json.loads((HERE / 'exact_point.json').read_text())
D = ex['D']
NAMES = ('K', 'Kb', 'g', 'gb', 'Q', 'Qb', 'Q1', 'Qb1', 'J')


def coords_mod(p, r):
    out = {}
    for k, (a, b, _) in ex['coords'].items():
        a, b = Fraction(a), Fraction(b)
        if a.denominator % p == 0 or b.denominator % p == 0:
            return None
        out[k] = (a.numerator * pow(a.denominator, -1, p) + r * b.numerator * pow(b.denominator, -1, p)) % p
    return out


def pick_prime(start):
    p = start
    while True:
        p += 1
        if p % 4 != 1 or not isprime(p) or legendre_symbol(D % p, p) != 1:
            continue
        r = int(sqrt_mod(D, p))
        # embedding: sigma+ <-> r, sigma- <-> -r (as abstract conjugates; reality is a property of sigma+ over R)
        cm = coords_mod(p, r if EMB == 1 else (-r) % p)
        if cm is None or legendre_symbol(cm['gam*gam'], p) != 1:
            continue
        return p, cm


def point(p, cm):
    gam = int(sqrt_mod(cm['gam*gam'], p))
    bet = cm['gam*bet'] * pow(gam, -1, p) % p
    assert bet * bet % p == cm['bet*bet']
    return gam, bet


if __name__ == '__main__':
    p, cm = pick_prime(10 ** 15)
    gam, bet = point(p, cm)
    I = int(sqrt_mod(-1, p))
    c = [cm[k] for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG')]
    t0 = time.time()
    mdl = hz.Model()
    xi, A = mdl.run(hz.fix_state(gam, bet, cm['rho'], I, p), c, N, p, I)
    print('p = %d, EMB %+d; orbit to order %d in %.0fs; X^j Xi_4 zero for j = 1..%d: %s' % (
        p, EMB, N, time.time() - t0, N, all(v == 0 for v in xi[1:])), flush=True)
    xs = [A[i][:N + 1] for i in range(9)]

    def hmul(a, b):
        return [sum(comb(n, j) * a[j] * b[n - j] for j in range(n + 1)) % p for n in range(N + 1)]

    monos = [m for d in range(DEG + 1) for m in itertools.combinations_with_replacement(range(9), d)]
    ser = {(): [1] + [0] * N}
    for m in sorted(monos, key=len):
        if m:
            ser[m] = hmul(ser[m[:-1]], xs[m[-1]])
    rows = [ser[m] for m in monos]
    print('%d monomials of degree <= %d' % (len(monos), DEG), flush=True)

    def kernel(cols):
        Mt = nmod_mat([[r[j] for j in cols] for r in rows], p)      # monomials x orders
        # left kernel: vectors v with v^T Mt = 0  <=>  Mt^T v = 0
        K, nullity = Mt.transpose().nullspace()
        vecs = [[int(K[i, j]) for i in range(len(monos))] for j in range(nullity)]
        return vecs

    def show(vecs, title):
        print('%s: dimension %d' % (title, len(vecs)))
        # reduced echelon form for readability
        if not vecs:
            return
        Mv = nmod_mat(vecs, p).rref()[0]
        for i in range(len(vecs)):
            terms = []
            for j, m in enumerate(monos):
                a = int(Mv[i, j])
                if a:
                    a = a if a < p // 2 else a - p
                    terms.append('%s*%s' % (a, '*'.join(NAMES[t] for t in m) or '1'))
            if terms:
                print('   ', ' + '.join(terms))

    show(kernel(range(1, N + 1)), 'polynomials constant along the orbit (incl. the constant 1)')
    show(kernel(range(0, N + 1)), 'polynomials vanishing on the orbit')
