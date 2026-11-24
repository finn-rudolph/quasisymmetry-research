# Last updated 2026-11-23 19:40 by M83 (Claude Fable 5.2)
"""M83: the K top w-pieces of the chart-N stage-10 rows on a line as polynomials over Q, t symbolic, by Chinese
remaindering and rational reconstruction from the line systems written by chart72.py at several 31-bit primes, and
validated at other primes (the generator normalises every row to be monic in degrevlex, so the rows modulo the
primes are reductions of one polynomial over Q unless a prime divides a leading coefficient or a denominator).
NOT exact data in the sense of rules/COMMON.md: the rows over Q are reconstructed, validated modulo the hold-out
primes; an exact run of the generator over Q would replace this.
usage: recon_rows.py SCRATCH OUT.json K w_a2v,..,w_nr3 crtprimes(,) valprimes(,)"""
import sys, json, os
from math import isqrt
scr, out, K = sys.argv[1], sys.argv[2], int(sys.argv[3])
w = [int(x) for x in sys.argv[4].split(',')]
crt = [int(x) for x in sys.argv[5].split(',')]; val = [int(x) for x in sys.argv[6].split(',')]
def load(q):
    S = json.load(open(os.path.join(scr, 'g6_N10_%d.json' % q)))
    rows = []
    for p_ in S['polys']:
        if p_['label'] == 'inv': continue
        d = {}
        for k, e, c in p_['terms']:
            key = (int(k),) + tuple(e[:5]); d[key] = (d.get(key, 0) + int(c)) % q
        d = {kk: v for kk, v in d.items() if v}
        D = max(sum(a * b for a, b in zip(w, kk[1:])) for kk in d)
        rows.append((p_['label'], D, {kk: v for kk, v in d.items() if D - sum(a * b for a, b in zip(w, kk[1:])) < K}))
    return rows
data = {q: load(q) for q in crt + val}
n = len(data[crt[0]])
assert all(len(data[q]) == n and [r[0] for r in data[q]] == [r[0] for r in data[crt[0]]] and [r[1] for r in data[q]] == [r[1] for r in data[crt[0]]] for q in crt + val), 'labels or degrees differ'
M = 1
for q in crt: M *= q
B = isqrt(M // 2)
def ratrec(a):
    r0, r1, s0, s1 = M, a % M, 0, 1
    while r1 > B:
        qq = r0 // r1; r0, r1, s0, s1 = r1, r0 - qq * r1, s1, s0 - qq * s1
    if s1 == 0 or abs(s1) > B: return None
    if s1 < 0: r1, s1 = -r1, -s1
    return r1, s1
res, bad, maxbits = [], 0, 0
for j in range(n):
    supp = set()
    for q in crt: supp |= set(data[q][j][2])
    terms = []
    for kk in sorted(supp):
        a, m = 0, 1
        for q in crt:
            c = data[q][j][2].get(kk, 0)
            # CRT step
            tt = (c - a) * pow(m, -1, q) % q
            a, m = a + m * tt, m * q
        rr = ratrec(a)
        if rr is None: bad += 1; continue
        num, den = rr
        maxbits = max(maxbits, num.bit_length(), den.bit_length())
        for q in val:
            if den % q == 0 or (num * pow(den, -1, q) - data[q][j][2].get(kk, 0)) % q:
                bad += 1; break
        terms.append([kk[0], list(kk[1:]), '%d/%d' % (num, den)])
    # the validation primes may have terms outside the support
    for q in val:
        extra = set(data[q][j][2]) - supp
        if extra: bad += len(extra)
    res.append({'label': data[crt[0]][j][0], 'D': data[crt[0]][j][1], 'terms': terms})
print('rows %d, K = %d top pieces, weights %s; CRT modulus %d bits; terms %d; largest numerator/denominator %d bits; failures %d (must be 0)' %
      (n, K, w, M.bit_length(), sum(len(r['terms']) for r in res), maxbits, bad))
dens = set()
for r in res:
    for k, e, c in r['terms']: dens.add(int(c.split('/')[1]))
from math import lcm
L = 1
for d_ in dens: L = lcm(L, d_)
def fac(nn):
    f, i = {}, 2
    while i * i <= nn and i < 10**6:
        while nn % i == 0: f[i] = f.get(i, 0) + 1; nn //= i
        i += 1
    if nn > 1: f[nn] = 1
    return f
print('lcm of the denominators:', fac(L))
json.dump({'w': w, 'K': K, 'crt': crt, 'val': val, 'rows': res}, open(out, 'w'))
