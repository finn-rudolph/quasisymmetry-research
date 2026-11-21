"""M62 prior-art check, test 4: compare a core written by swarm/M50/elim_line.py (Singular text, 'CORE <stage> <poly>'
lines) with CORE10 (cluster file, through M49's m46lib cache, sha256 printed) polynomial by polynomial:
proportional over Q(h0, g0, s0)?  Exact (python-flint): F_A * c_B(m0) - F_B * c_A(m0) == 0 for a monomial m0 in x.

usage: cmp_cores_prop.py <core file>
"""
import sys, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M49'))
from flint import fmpq_mpoly_ctx, Ordering    # noqa: E402
import m46lib                                  # noqa: E402  (M49's copy; reads the CORE10 cache)
from ocert_on_e50 import load_e50, sha         # noqa: E402

CTX = fmpq_mpoly_ctx.get(['h0', 'g0', 's0', 's1v', 's2v', 'nr2', 'nr3', 'ni2'], Ordering.degrevlex)


def to_poly(q):
    return CTX.from_dict({a + e: c for e, d in q.items() for a, c in d.items()})


def coeff_at(F, m0):
    return CTX.from_dict({tuple(m[:3]) + (0,) * 5: c for m, c in zip(F.monoms(), F.coeffs()) if tuple(m[3:]) == m0})


def prop(A, B):
    sa = set(tuple(m[3:]) for m in A.monoms()); sb = set(tuple(m[3:]) for m in B.monoms())
    if sa != sb:
        return None
    m0 = next(iter(sa))
    ca, cb = coeff_at(A, m0), coeff_at(B, m0)
    if not (A * cb - B * ca).is_zero():
        return None
    g = ca.gcd(cb)
    return '(%s)/(%s)' % (ca / g, cb / g)


def main():
    path = sys.argv[1]
    print('core %s sha256 %s' % (path, sha(path)))
    print('CORE10 cache %s sha256 %s (refereed: f1b3a245...)' % (m46lib.CACHE, sha(m46lib.CACHE)), flush=True)
    A, st = load_e50(path)
    A = [to_poly(q) for q in A]
    C = [to_poly(q) for q in m46lib.load_core('stage10')]
    print('this core: %d polynomials (stages %s); CORE10: %d' % (len(A), st, len(C)), flush=True)
    hitC = {}
    for i, a in enumerate(A):
        hits = []
        for j, c in enumerate(C):
            r = prop(a, c)
            if r is not None:
                hits.append((j, r))
        print('  poly %d (stage %d, %d terms): proportional to CORE10 %s' % (i, st[i], len(a), hits), flush=True)
        for j, r in hits:
            hitC.setdefault(j, []).append(i)
    missA = [i for i in range(len(A)) if not any(i in v for v in hitC.values())]
    missC = [j for j in range(len(C)) if j not in hitC]
    print('RESULT: %d of %d polynomials proportional to a CORE10 polynomial; CORE10 polynomials not hit: %s; '
          'polynomials of this core not hit: %s' % (len(A) - len(missA), len(A), missC, missA))


if __name__ == '__main__':
    main()
