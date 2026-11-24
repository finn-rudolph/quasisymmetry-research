# Last updated 2026-11-24 12:55 by M85 (Claude Fable 5.2)
"""M85: height profile of a full Groebner basis known at several primes (pickles of ffam.py / tfam.py): for a
random sample of terms, how many are reconstructed (and confirmed at the hold-out primes) with the first n CRT
primes; per degree class of the leading monomial. Tells size (steady growth) from form (flat).
usage: hprofile.py PKLDIR NAME k crtprimes(,) valprimes(,) prefix [sample]"""
import sys, os, pickle, random, collections
from math import isqrt
from qslib import msolve
scr, name, k = sys.argv[1], sys.argv[2], int(sys.argv[3])
crt = [int(x) for x in sys.argv[4].split(',')]; val = [int(x) for x in sys.argv[5].split(',')]
prefix = sys.argv[6]; ns_ = int(sys.argv[7]) if len(sys.argv) > 7 else 4000
B = {}; sample = None; nel = nterms = 0
for q in crt + val:
    pk = os.path.join(scr, '%s_g6_%d_%s_k%d.pkl' % (prefix, q, name, k))
    if not os.path.exists(pk): continue
    d = pickle.load(open(pk, 'rb')); order = d['order']; nv = len(order); mo = d.get('mo', 'block')
    if mo == 'block':
        def key(e): return (sum(e[:nv - 1]), tuple(-x for x in reversed(e[:nv - 1])), e[nv - 1])
    else:
        def key(e): return (sum(e), tuple(-x for x in reversed(e)))
    els = {}
    for g in d['basis']:
        p_ = {e: int(c) % q for e, c in msolve.parse_polynomial(g, order).items()}
        els[max(p_, key=key)] = p_
    if sample is None:          # the sample is drawn at the first prime; only its terms are kept (memory)
        lms = sorted(els); nel = len(lms); terms = [(lm, e) for lm in lms for e in els[lm]]; nterms = len(terms)
        random.seed(1); sample = random.sample(terms, min(ns_, len(terms)))
    assert sorted(els) == lms, 'leading monomials differ at %d' % q
    B[q] = {(lm, e): els[lm].get(e, 0) for lm, e in sample}
    del els, d
crt = [q for q in crt if q in B]; val = [q for q in val if q in B]
ns = sorted(set([n for n in (2, 4, 8, 12, 16, 20, 24, 28, 40, 56, 72, 100, 150, 200, 300, 400) if n < len(crt)] + [len(crt)]))
def recon(n, vals):
    M = 1; a = 0
    for q, c in zip(crt[:n], vals):
        tt = (c - a) * pow(M, -1, q) % q; a, M = a + M * tt, M * q
    Bd = isqrt(M // 2); r0, r1, s0, s1 = M, a % M, 0, 1
    while r1 > Bd:
        qq = r0 // r1; r0, r1, s0, s1 = r1, r0 - qq * r1, s1, s0 - qq * s1
    if s1 == 0 or abs(s1) > Bd: return None
    return (r1, s1)
ok = collections.Counter(); bydeg = collections.defaultdict(collections.Counter); cnt = collections.Counter()
for lm, e in sample:
    dg = sum(lm); cnt[dg] += 1
    for n in ns:
        r = recon(n, [B[q][(lm, e)] for q in crt[:n]])
        if r is not None and all(r[1] % q and (r[0] * pow(r[1], -1, q) - B[q][(lm, e)]) % q == 0 for q in val):
            ok[n] += 1; bydeg[dg][n] += 1
print('unit %s k=%d, %s, variables %s: %d elements, %d terms; sample %d; reconstructed and confirmed with the first n primes (n: count):' % (name, k, mo, ','.join(order), nel, nterms, len(sample)))
print('   all: %s' % ' '.join('%d:%d' % (n, ok[n]) for n in ns))
for dg in sorted(cnt):
    print('   elements with leading monomial of degree %2d (%d sampled terms): %s' % (dg, cnt[dg], ' '.join('%d:%d' % (n, bydeg[dg][n]) for n in ns)))
