# Last updated 2026-11-24 13:51 by M85 (Claude Fable 5.2)
"""M85: the FULL block-order family bases of J_k (pickles of swarm/M83/work/tfam.py: key 'basis') as Groebner bases
with t a ring VARIABLE: leading-monomial structure per prime, and a first reconstruction over Q (rational numbers,
not Q(t)) by CRT + rational reconstruction with hold-out validation. No verification here (see frecon.py).
usage: fstruct.py SCRATCH NAME k crtprimes(,) valprimes(,)"""
import sys, os, pickle, hashlib, collections
from math import isqrt
from qslib import msolve
scr, name, k = sys.argv[1], sys.argv[2], int(sys.argv[3])
crt = [int(x) for x in sys.argv[4].split(',')]; val = [int(x) for x in sys.argv[5].split(',')]
B = {}
for q in crt + val:
    pk = os.path.join(scr, 'tfam_g6_%d_%s_k%d.pkl' % (q, name, k))
    if not os.path.exists(pk):
        print('prime %d: no pickle' % q); continue
    d = pickle.load(open(pk, 'rb')); order = d['order']; nv = len(order)
    def key(e): return (sum(e[:nv - 1]), tuple(-x for x in reversed(e[:nv - 1])), e[nv - 1])   # block order (dp(nv-1), dp(1))
    els = {}
    for g in d['basis']:
        p_ = {e: int(c) % q for e, c in msolve.parse_polynomial(g, order).items()}
        lm = max(p_, key=key); assert p_[lm] == 1, 'not monic'
        els[lm] = p_
    B[q] = els
crt = [q for q in crt if q in B]; val = [q for q in val if q in B]
def struct(q): return tuple(sorted(B[q]))
cnt = collections.Counter(struct(q) for q in crt + val); common = cnt.most_common(1)[0][0]
dev = [q for q in crt + val if struct(q) != common]
print('unit %s, k = %d, order %s (block: all but t, then t): %d primes, full basis %d elements (leading monomials sha256 %s); primes with another set of leading monomials: %s' %
      (name, k, ','.join(order), len(B), len(common), hashlib.sha256(repr(common).encode()).hexdigest()[:16], dev))
for q in val:
    print('   validation prime %d: %s' % (q, 'same leading monomials' if q not in dev else 'DIFFERENT leading monomials (%d elements)' % len(B[q])))
crt = [q for q in crt if q not in dev]; val = [q for q in val if q not in dev]
M = 1
for q in crt: M *= q
Bd = isqrt(M // 2)
def ratrec(a):
    r0, r1, s0, s1 = M, a % M, 0, 1
    while r1 > Bd:
        qq = r0 // r1; r0, r1, s0, s1 = r1, r0 - qq * r1, s1, s0 - qq * s1
    if s1 == 0 or abs(s1) > Bd: return None
    return (r1, s1) if s1 > 0 else (-r1, -s1)
bad = 0; maxbits = 0; nterms = 0; badel = 0
for lm in common:
    supp = set()
    for q in crt: supp |= set(B[q][lm])
    b0 = bad
    for e in supp:
        a, mm = 0, 1
        for q in crt:
            cc = B[q][lm].get(e, 0); tt = (cc - a) * pow(mm, -1, q) % q; a, mm = a + mm * tt, mm * q
        rr = ratrec(a); nterms += 1
        if rr is None: bad += 1; continue
        num, den = rr; maxbits = max(maxbits, num.bit_length(), den.bit_length())
        for q in val:
            if den % q == 0 or (num * pow(den, -1, q) - B[q][lm].get(e, 0)) % q: bad += 1; break
    for q in val: bad += len(set(B[q][lm]) - supp)
    badel += bad > b0
print('   reconstruction over Q from %d primes (%d bits, bound %d): %d terms, largest numerator/denominator %d bits, failures %d in %d of %d elements; validated at %s' %
      (len(crt), M.bit_length(), Bd.bit_length(), nterms, maxbits, bad, badel, len(common), val))
