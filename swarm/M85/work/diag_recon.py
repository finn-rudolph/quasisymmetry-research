# Last updated 2026-11-24 12:33 by M85 (Claude Fable 5.2)
"""M85: why does a Lemma G' reconstruction (swarm/M83/work/trecon.py) fail? Diagnosis on the family pickles
(block order, t last; pickles of tfam.py or of ffam.py block, key 'basis').
 1. Are the bases at the primes reductions of ONE object? Full sets of leading monomials (in all variables, t
    included) per prime, and the minimal elements trecon.py selects (leading x-monomial, t-degree dl of its leading
    coefficient).
 2. Per minimal element: dl, t-degree, number of terms, how many terms are reconstructed with n primes for several n,
    the largest height among the reconstructed ones, and the heights needed (first n at which a coefficient is stable).
 3. The leading coefficient c(t) (monic, degree dl) of the worst element: factor degrees modulo each prime and the
    multiplicities of fixed rational roots at every prime (the same Q-polynomial has the same rational roots).
 4. One failing coefficient: residues at three primes; a split-half test (two disjoint halves of the primes).
usage: diag_recon.py PKLDIR NAME k crtprimes(,) valprimes(,) [prefix]"""
import sys, os, pickle, hashlib, collections
from math import isqrt
from fractions import Fraction
from flint import nmod_poly
from qslib import msolve
scr, name, k = sys.argv[1], sys.argv[2], int(sys.argv[3])
crt = [int(x) for x in sys.argv[4].split(',')]; val = [int(x) for x in sys.argv[5].split(',')]
prefix = sys.argv[6] if len(sys.argv) > 6 else 'tfam'
B, MIN = {}, {}
for q in crt + val:
    pk = os.path.join(scr, '%s_g6_%d_%s_k%d.pkl' % (prefix, q, name, k))
    if not os.path.exists(pk): continue
    d = pickle.load(open(pk, 'rb')); order = d['order']; nv = len(order); izg = order.index('zg')
    def dpkey(ee): return (sum(ee), tuple(-x for x in reversed(ee)))
    els, best = {}, {}
    for g in d['basis']:
        p_ = {e: int(c) % q for e, c in msolve.parse_polynomial(g, order).items()}
        top = max(set(e[:nv - 1] for e in p_), key=dpkey)
        dl = max(e[nv - 1] for e in p_ if e[:nv - 1] == top)
        assert p_[top + (dl,)] == 1
        els[top + (dl,)] = p_
        if sum(top) and (top not in best or dl < best[top][0]): best[top] = (dl, p_)
    mins = [m for m in best if not any(m2 != m and all(x <= y for x, y in zip(m2, m)) for m2 in best)]
    B[q] = els; MIN[q] = {m: best[m] for m in mins if m[izg] == 0}
crt = [q for q in crt if q in B]; val = [q for q in val if q in B]
allq = crt + val
full = collections.Counter(tuple(sorted(B[q])) for q in allq); cf = full.most_common(1)[0][0]
st = collections.Counter(tuple(sorted((m, v[0]) for m, v in MIN[q].items())) for q in allq); cs = st.most_common(1)[0][0]
print('unit %s, k = %d, variables %s (block order, t last), %d primes' % (name, k, ','.join(order), len(allq)))
print('1. full bases: %d elements; primes whose FULL set of leading monomials (with the t-exponents) differs from the common one: %s' % (len(cf), [q for q in allq if tuple(sorted(B[q])) != cf]))
print('   minimal elements without zg (trecon.py): %d; primes with another structure (leading x-monomial, dl): %s' % (len(cs), [q for q in allq if tuple(sorted((m, v[0]) for m, v in MIN[q].items())) != cs]))
sup = collections.Counter()
for m, dl in cs:
    s0 = set(MIN[allq[0]][m][1])
    sup[sum(set(MIN[q][m][1]) != s0 for q in allq)] += 1
print('   supports of the minimal elements: number of primes whose support differs from the first prime, per element: %s (0 everywhere = the same terms at all primes)' % dict(sup))
def recon(qs, vals):
    M = 1; a = 0
    for q, c in zip(qs, vals):
        tt = (c - a) * pow(M, -1, q) % q; a, M = a + M * tt, M * q
    Bd = isqrt(M // 2); r0, r1, s0, s1 = M, a % M, 0, 1
    while r1 > Bd:
        qq = r0 // r1; r0, r1, s0, s1 = r1, r0 - qq * r1, s1, s0 - qq * s1
    if s1 == 0 or abs(s1) > Bd: return None
    return Fraction(r1, s1)
ns = sorted(set([n for n in (4, 8, 12, 16, 20, 24, 28, 40, 56, 72, 100, 150, 200, 300, 400) if n < len(crt)] + [len(crt)]))
print('2. per minimal element (sorted by dl): terms reconstructed AND confirmed at the hold-out primes %s, with the first n CRT primes, n = %s (31 bits each; the height bound is 15.5 n bits)' % (val, ns))
tot = collections.Counter(); worst = None
for m, dl in sorted(cs, key=lambda x: x[1]):
    supp = set()
    for q in crt: supp |= set(MIN[q][m][1])
    ok = collections.Counter(); hb = 0; fail_e = None
    for e in sorted(supp):
        first = None
        for n in ns:
            r = recon(crt[:n], [MIN[q][m][1].get(e, 0) for q in crt[:n]])
            good = r is not None and all(r.denominator % q and (r.numerator * pow(r.denominator, -1, q) - MIN[q][m][1].get(e, 0)) % q == 0 for q in val)
            if good:
                ok[n] += 1
                if n == ns[-1]: hb = max(hb, r.numerator.bit_length(), r.denominator.bit_length())
            elif n == ns[-1] and fail_e is None: fail_e = e
    tdeg = max(e[nv - 1] for e in supp)
    mono = '*'.join('%s^%d' % (v, a) if a > 1 else v for v, a in zip(order, m) if a)
    print('   %-22s dl %3d, t-degree %3d, %5d terms; reconstructed: %s; largest height among them %d bits' % (mono, dl, tdeg, len(supp), ' '.join('%d' % ok[n] for n in ns), hb))
    for n in ns: tot[n] += len(supp) - ok[n]
    if fail_e is not None and (worst is None or dl > worst[1]): worst = (m, dl, fail_e)
print('   failures in all, per n: %s' % ' '.join('%d:%d' % (n, tot[n]) for n in ns))
if worst is None:
    print('nothing fails at %d primes' % len(crt)); sys.exit(0)
m, dl, e = worst
print('3. leading coefficient c(t) (monic, degree %d) of the element with the largest dl among those with failures:' % dl)
cands = ['3', '6', '27/5', '-98/129', '1', '9/4', '2/3', '3/4', '15/4', '21/8', '27/4']
pat = collections.Counter(); rootm = {c: collections.Counter() for c in cands}
for q in allq:
    co = [MIN[q][m][1].get(m + (i,), 0) for i in range(dl + 1)]
    f = nmod_poly(co, q); degs = tuple(sorted((g.degree(), mlt) for g, mlt in f.factor()[1]))
    pat[tuple(sorted(d_ for d_, mlt in degs for _ in range(mlt)))] += 1
    for c in cands:
        num, _, den = c.partition('/'); r = int(num) * pow(int(den) if den else 1, -1, q) % q
        mlt = 0; g = f
        while g.degree() > 0 and int(g(r)) == 0:
            g = g // nmod_poly([(-r) % q, 1], q); mlt += 1
        rootm[c][mlt] += 1
print('   multiplicity of fixed rational numbers as roots of c(t) mod q, over the %d primes (multiplicity: number of primes): %s' % (len(allq), {c: dict(v) for c, v in rootm.items() if set(v) != {0}}))
print('   degree patterns of the factorisation of c(t) mod q (pattern: number of primes), the 4 most frequent: %s' % [(list(p_), n_) for p_, n_ in pat.most_common(4)])
print('4. one failing coefficient, of the monomial %s in that element: residues at the first three primes %s: %s' % ('*'.join('%s^%d' % (v, a) for v, a in zip(order, e) if a), crt[:3], [MIN[q][m][1].get(e, 0) for q in crt[:3]]))
h = len(crt) // 2
ra = recon(crt[:h], [MIN[q][m][1].get(e, 0) for q in crt[:h]]); rb = recon(crt[h:], [MIN[q][m][1].get(e, 0) for q in crt[h:]])
print('   split halves (%d and %d primes): %s' % (h, len(crt) - h, 'no rational below the bound in either half' if ra is None and rb is None else 'half 1: %s, half 2: %s, equal: %s' % (ra is not None, rb is not None, ra == rb)))
