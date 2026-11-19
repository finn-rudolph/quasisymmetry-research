# Last updated 2026-11-19 15:00 by M57
"""verify_flint.py: exact check of a bivariate chart-B certificate (recon_biv.py format) with python-flint.

Checks the polynomial identity in Z[h0, g0, a6v, s1v, s2v, s5v, nr3, tt]:
        D(h0, g0) = sum_(i, m) N_(i,m)(h0, g0) x^m F_i(h0, g0, x),
F_1..F_21 the integer rows of swarm/M53/runs/planeB_Q.json (sha256 checked), F_22 = G tt - 1 with G the file's guard
(h0 g0 (16 h0 + g0) s1v).  Organisation: both sides are collected by x-monomial (x = a6v, s1v, s2v, s5v, nr3, tt); for
every x-monomial mu the coefficient sum_(i, m, e: m + e = mu) N_(i,m) f_(i,e) in Z[h0, g0] (fmpz_mpoly) must equal D
for mu = 0 and 0 otherwise.  Every x-monomial that occurs is checked.  Also asserts D != 0.
--fault KIND:k   inject a fault (must FAIL): N (+1 on the k-th numerator coefficient), D (+1 on the k-th coefficient
                 of D), DROP (delete the k-th numerator term).
usage: verify_flint.py CERT.json [--fault N:12345]"""
import sys, os, json, time, hashlib
from flint import fmpz_mpoly_ctx, fmpz, Ordering

sys.set_int_max_str_digits(0)
T0 = time.time()
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLANE = os.path.join(ROOT, 'swarm', 'M53', 'runs', 'planeB_Q.json')
PLANE_SHA = '9630d264bbd6e767430628ea29f43776ce6458a14bdd72a2670939ff04ce8e59'


def log(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


def main():
    certf = sys.argv[1]
    fault = None
    if '--fault' in sys.argv:
        k, v = sys.argv[sys.argv.index('--fault') + 1].split(':')
        fault = (k, int(v))
    raw = open(PLANE, 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == PLANE_SHA, 'plane file changed'
    plane = json.loads(raw)
    assert plane['vars'] == ['h0', 'g0', 'a6v', 's1v', 's2v', 's5v', 'nr3']
    ctx = fmpz_mpoly_ctx.get(('h0', 'g0'), Ordering.lex)
    # rows: x-exponent (6-tuple, last = tt) -> fmpz_mpoly in (h0, g0)
    rows = []
    for r in plane['rows']:
        d = {}
        for es, c in r['terms'].items():
            e = [int(x) for x in es.split(',')]
            assert len(e) == 7
            d.setdefault(tuple(e[2:]) + (0,), {})[(e[0], e[1])] = int(c)
        rows.append({x: ctx.from_dict(v) for x, v in d.items()})
    d = {}
    for es, c in plane['guard'].items():
        e = [int(x) for x in es.split(',')]
        d.setdefault(tuple(e[2:]) + (1,), {})[(e[0], e[1])] = int(c)
    d.setdefault((0,) * 6, {})[(0, 0)] = -1
    rows.append({x: ctx.from_dict(v) for x, v in d.items()})
    assert len(rows) == 22
    cert = json.load(open(certf))
    assert cert['plane_sha256'] == PLANE_SHA
    D = {(int(a), int(b)): int(c) for a, b, c in cert['D']}
    Ns = []
    nco = 0
    for i, m, terms in cert['N']:
        Ns.append((int(i), tuple(int(x) for x in m), {(int(a), int(b)): int(c) for a, b, c in terms}))
        nco += len(terms)
    if fault:
        kind, k = fault
        if kind == 'D':
            key = sorted(D)[k % len(D)]
            D[key] += 1
        else:
            cnt = 0
            for _, _, t in Ns:
                if cnt + len(t) > k:
                    key = sorted(t)[k - cnt]
                    if kind == 'N':
                        t[key] += 1
                    else:
                        del t[key]
                    break
                cnt += len(t)
        log('FAULT injected: %s at %d' % fault)
    Dp = ctx.from_dict(D)
    assert not Dp.is_zero(), 'D = 0'
    log('certificate %s: D %d terms (total degree %d), %d numerators with %d terms; content sha256 %s' % (
        os.path.basename(certf), len(D), Dp.total_degree(), len(Ns), nco, cert.get('content_sha256')))
    acc = {}
    nprod = 0
    for i, m, t in Ns:
        Np = ctx.from_dict(t)
        for e, f in rows[i].items():
            mu = tuple(a + b for a, b in zip(m, e))
            pr = Np * f
            acc[mu] = acc[mu] + pr if mu in acc else pr
            nprod += 1
    zero = (0,) * 6
    nbad = 0
    for mu, v in acc.items():
        target = Dp if mu == zero else None
        ok = (v == target) if target is not None else v.is_zero()
        if not ok:
            nbad += 1
    if zero not in acc:
        nbad += 1
    log('x-monomials checked %d (products %d); failing %d' % (len(acc), nprod, nbad))
    ok = nbad == 0
    print('RESULT (flint): %s' % ('IDENTITY VERIFIED' if ok else 'FAILED'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
