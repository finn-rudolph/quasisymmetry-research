# Last updated 2026-11-19 17:20 by M59
"""verify59_flint.py: exact check of a bivariate certificate of (AX0_2)(i) (recon59.py text format) with python-flint,
one x-monomial at a time.

Identity checked in Z[h, s, k3v1, k3v3, k4v2, k4v4, k5v1, k6v2, T2]:
        Lam * D(h, s) = sum_U N_U(h, s) x^(m_U) F'_(i_U)(h, s, x),
F'_i = Lam * F_i, F_0..F_44 the 45 equations of the exact export (sha256 checked), F_45 = T2 gM - 1, Lam = lcm of all
coefficient denominators of F_0..F_45 (so every F'_i has integer coefficients).  For every x-monomial mu that occurs on
the right, the coefficient sum_(U, e: m_U + e = mu) N_U f'_(i_U, e) in Z[h, s] (fmpz_mpoly) must equal Lam * D for
mu = 0 and 0 otherwise; also mu = 0 must occur and D != 0.  Memory: the N_U, the rows, one accumulator at a time.
--fault KIND:k   inject a fault (must FAIL): N (+1 on the k-th numerator coefficient in file order), D (+1 on the
                 k-th coefficient of D), DROP (delete the k-th numerator term), EXP (h-exponent +1 of the k-th numerator
                 term), ROW (row index of the unknown containing the k-th numerator term + 1).
usage: verify59_flint.py CERT.txt [--fault N:12345] [--export work/m2iq_L10.json]"""
import sys, os, json, time, hashlib
from fractions import Fraction
from math import lcm
from flint import fmpz_mpoly_ctx, Ordering

sys.set_int_max_str_digits(0)
T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
EXPORT_SHA = '63f35dc7202ed0df13837d4fdf48a924d07c3d35d2a8330355c2e0b01194387d'
UNK = ['k3v1', 'k3v3', 'k4v2', 'k4v4', 'k5v1', 'k6v2']


def log(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


def main():
    argv = sys.argv[1:]
    certf = argv[0]
    fault = None
    if '--fault' in argv:
        k, v = argv[argv.index('--fault') + 1].split(':')
        fault = (k, int(v))
    expf = argv[argv.index('--export') + 1] if '--export' in argv else os.path.join(HERE, 'work', 'm2iq_L10.json')
    raw = open(expf, 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == EXPORT_SHA, 'export file changed'
    E = json.loads(raw)
    names = E['names']
    ih, is_ = names.index('h'), names.index('s')
    ju = [names.index(x) for x in UNK]
    assert sorted(names.index(x) for x in E['active']) == sorted([ih, is_] + ju)
    rows_q = []
    for eq in E['equations']:
        rows_q.append([([int(x) for x in es.split(',')], Fraction(c), 0) for es, c in eq.items()])
    g = [([int(x) for x in es.split(',')], Fraction(c), 1) for es, c in E['gM'].items()]
    g.append(([0] * len(names), Fraction(-1), 0))
    rows_q.append(g)
    Lam = 1
    for r in rows_q:
        for _, c, _ in r:
            Lam = lcm(Lam, c.denominator)
    ctx = fmpz_mpoly_ctx.get(('h', 's'), Ordering.lex)
    rows = []
    for r in rows_q:
        d = {}
        for e, c, t2 in r:
            x = tuple(e[j] for j in ju) + (t2,)
            v = c * Lam
            assert v.denominator == 1
            dd = d.setdefault(x, {})
            dd[(e[ih], e[is_])] = dd.get((e[ih], e[is_]), 0) + int(v)
        rows.append({x: ctx.from_dict({k: v for k, v in dd.items() if v}) for x, dd in d.items()})
    log('export: %d rows (45 equations + guard row), Lam = %d, x-monomials per row <= %d' % (
        len(rows), Lam, max(len(r) for r in rows)))
    # certificate
    f = open(certf)
    hdr = f.readline()
    assert hdr.startswith('#M59CERT ')
    H = json.loads(hdr[9:])
    hsh = hashlib.sha256()

    def rl():
        s = f.readline()
        hsh.update(s.encode())
        return s
    t = rl().split()
    assert t[0] == 'D'
    D = {}
    for _ in range(int(t[1])):
        a, b, c = rl().split()
        D[(int(a), int(b))] = int(c)
    Ns = []
    while True:
        t = rl().split()
        if t[0] == 'END':
            break
        assert t[0] == 'U' and len(t) == 10
        i, m, nt = int(t[1]), tuple(int(x) for x in t[2:9]), int(t[9])
        d = {}
        for _ in range(nt):
            a, b, c = rl().split()
            d[(int(a), int(b))] = int(c)
        Ns.append([i, m, d])
    assert f.read() == ''
    nco = sum(len(d) for _, _, d in Ns)
    log('certificate %s: order %s, D %d terms, %d unknowns, %d numerator terms; content sha256 %s' % (
        os.path.basename(certf), H.get('order'), len(D), len(Ns), nco, hsh.hexdigest()))
    if fault:
        kind, k = fault
        if kind == 'D':
            key = sorted(D)[k % len(D)]
            D[key] += 1
        else:
            cnt = 0
            for U in Ns:
                tt = U[2]
                if cnt + len(tt) > k:
                    key = sorted(tt)[k - cnt]
                    if kind == 'N':
                        tt[key] += 1
                    elif kind == 'DROP':
                        del tt[key]
                    elif kind == 'EXP':
                        v = tt.pop(key)
                        k2 = (key[0] + 1, key[1])
                        tt[k2] = tt.get(k2, 0) + v
                    elif kind == 'ROW':
                        U[0] = (U[0] + 1) % len(rows)
                    break
                cnt += len(tt)
        log('FAULT injected: %s at %d' % fault)
    Dp = ctx.from_dict(D)
    assert not Dp.is_zero(), 'D = 0'
    LD = Dp * Lam
    Np = [ctx.from_dict(d) for _, _, d in Ns]
    # index: mu -> list of (unknown index, row x-monomial e)
    idx = {}
    for u, (i, m, _) in enumerate(Ns):
        assert 0 <= i < len(rows)
        for e in rows[i]:
            mu = tuple(a + b for a, b in zip(m, e))
            idx.setdefault(mu, []).append((u, e))
    npairs = sum(len(v) for v in idx.values())
    log('x-monomials to check: %d; products: %d' % (len(idx), npairs))
    zero = (0,) * 7
    nbad = 0 if zero in idx else 1
    for c, mu in enumerate(sorted(idx)):
        acc = None
        for u, e in idx[mu]:
            pr = Np[u] * rows[Ns[u][0]][e]
            acc = pr if acc is None else acc + pr
        ok = (acc == LD) if mu == zero else acc.is_zero()
        if not ok:
            nbad += 1
        if c % 500 == 0:
            log('  %d / %d x-monomials, failing so far %d' % (c, len(idx), nbad))
    log('x-monomials checked %d (products %d); failing %d' % (len(idx), npairs, nbad))
    ok = nbad == 0
    print('RESULT (flint): %s' % ('IDENTITY VERIFIED' if ok else 'FAILED'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
