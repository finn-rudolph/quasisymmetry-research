# Last updated 2026-11-24 08:05 by M83 (Claude Fable 5.2)
"""M83 (H0) on the line g0 = 6, exactly: the rows of chart N written by the exact generator over Q
(work/chart72Q.py, JSON with rational coefficients) against
 (a) the rows written by the generator modulo p (swarm/M72/prior/chart72.py) at the given primes: every row, every
     term, reduced modulo p; also: no denominator of the exact rows is divisible by p;
 (b) the reconstructed top pieces (recon_rows.py files): exact equality of every coefficient, and completeness (the
     files contain exactly the terms of the exact rows in their K top pieces).
usage: h0_exact.py EXACT.json SCRATCH primes(,) ROWS_Q.json [ROWS_Q2.json ...]"""
import sys, json, os
from fractions import Fraction
E = json.load(open(sys.argv[1])); scr = sys.argv[2]; primes = [int(x) for x in sys.argv[3].split(',')]
ex = []
for p_ in E['polys']:
    d = {}
    for k, e, c in p_['terms']:
        key = (int(k), tuple(e)); d[key] = d.get(key, 0) + Fraction(c)
    ex.append((p_['label'], {a: v for a, v in d.items() if v}))
dens = set(v.denominator for _, d in ex for v in d.values())
from math import lcm
L = 1
for x in dens: L = lcm(L, x)
def fac(nn):
    f, i = [], 2
    while i * i <= nn and i < 10**6:
        if nn % i == 0:
            f.append(i)
            while nn % i == 0: nn //= i
        i += 1
    if nn > 1: f.append(nn)
    return f
print('exact rows: %d (with the inverse row), %d terms; prime factors of the denominators: %s' % (len(ex), sum(len(d) for _, d in ex), fac(L)))
for q in primes:
    S = json.load(open(os.path.join(scr, 'g6_N10_%d.json' % q)))
    bad = 0; nt = 0
    assert [p_['label'] for p_ in S['polys']] == [l for l, _ in ex]
    for p_, (lab, d) in zip(S['polys'], ex):
        m = {}
        for k, e, c in p_['terms']:
            key = (int(k), tuple(e)); m[key] = (m.get(key, 0) + int(c)) % q
        m = {a: v for a, v in m.items() if v}
        r = {a: v.numerator * pow(v.denominator, -1, q) % q for a, v in d.items()}
        r = {a: v for a, v in r.items() if v}
        nt += len(m); bad += len(set(m) ^ set(r)) + sum(1 for a in m if a in r and m[a] != r[a])
    print('  modulo %d: generator rows %d terms; differences from the exact rows reduced modulo p: %d; p divides a denominator: %s' % (q, nt, bad, L % q == 0))
for rf in sys.argv[4:]:
    R = json.load(open(rf)); w = R['w']; K = R['K']; bad = 0; nt = 0
    for r, (lab, d) in zip(R['rows'], ex[:-1]):
        assert r['label'] == lab
        D = max(sum(a * b for a, b in zip(w, key[1][:5])) for key in d)
        top = {(k, e[:5]): v for (k, e), v in d.items() if D - sum(a * b for a, b in zip(w, e[:5])) < K}
        rec = {(int(k), tuple(e)): Fraction(c) for k, e, c in r['terms']}
        nt += len(rec); bad += len(set(top) ^ set(rec)) + sum(1 for a in top if a in rec and top[a] != rec[a]) + (D != r['D'])
    print('  %s (weights %s, K = %d): %d terms; differences from the exact rows: %d' % (os.path.basename(rf), w, K, nt, bad))
