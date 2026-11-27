"""X45 prior-art check, test A: is rank A_0 = 13 forced by h s kappa_6 != 0, over Z_(p)?

A(y_lo; h, g, s) is the 28 x 14 matrix of the coefficients of the 14 non-free coordinates y_hi (levels 6-8) in M40's
28 even invariant stage-9 conditions (M56's Q-model, swarm/M56/runs/qmodel.pkl; 68342c39, Fact 1 of M94), the five
free coordinates e7_4, e8_0, e8_2, e8_5, e8_6 at 0.  A_0 = A at g = 0, with y_lo (14 coordinates of levels 3-5) and
(h, s) symbolic, over Q.

Fraction-free elimination with UNIT pivots only: a pivot must be a nonzero rational constant times a monomial in
(h, s) whose constant is prime to P (default 65521), i.e. a unit of Z_(P)[y_lo, h, s, 1/(h s)].  After each step the
unit factors of every row are stripped.  What remains (the Schur complement S) has rank A_0 - (number of pivots); its
entries are printed, factored.  If 12 unit pivots exist and S is a single non-zero column equal to (unit) * kappa_6 *
(vector with a unit entry), then over the residue field of any place above P:  rank A_0(ybar) = 13 iff kappa_6(ybar) !=
0, on h s != 0 (the e7_1 direction k0 always in the kernel).  Also prints: the denominator primes of the Q-model, and
whether every pivot constant is prime to P.

usage: swarm/sw run X45 swarm/X45/prior/rank_a0.py [P]
Last updated 2026-11-26 22:21 by the prior-art checker of X45 (Claude Opus 5.5)
"""
import os, sys, pickle, time
from fractions import Fraction
from flint import fmpq_mpoly_ctx, fmpz_mpoly_ctx, fmpq, Ordering
import sympy

P = int(sys.argv[1]) if len(sys.argv) > 1 else 65521
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
Q = pickle.load(open(os.path.join(ROOT, 'swarm/M56/runs/qmodel.pkl'), 'rb'))
names = Q['names']
labels = Q['inv_labels']
FREE = ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6')
LO = [n for n in names[:33] if int(n[1]) <= 5]
HI = [n for n in names[:33] if int(n[1]) >= 6 and n not in FREE]
assert len(LO) == 14 and len(HI) == 14, (len(LO), len(HI))
t0 = time.time()

dens = set()
for lab in labels:
    for m, c in Q['inv'][lab].items():
        dens.add(Fraction(c).denominator)
dprimes = sorted(set().union(*[set(sympy.factorint(x)) for x in dens]))
print('Q-model even rows: denominator primes', dprimes, '; P =', P, 'divides none' if P not in dprimes else 'DIVIDES ONE')

vnames = LO + ['h', 's']
ctx = fmpq_mpoly_ctx.get(tuple(vnames), Ordering.degrevlex)
gens = dict(zip(vnames, ctx.gens()))
ih = {n: i for i, n in enumerate(names)}
lo_pos = [ih[n] for n in LO]
hi_pos = {ih[n]: j for j, n in enumerate(HI)}
free_pos = {ih[n] for n in FREE}
ph, pg, ps = ih['ph'], ih['pg'], ih['ps']


def build(gval=0):
    A = [[ctx.from_dict({}) for _ in HI] for _ in labels]
    for r, lab in enumerate(labels):
        for m, c in Q['inv'][lab].items():
            if m[pg] and gval == 0:
                continue
            if any(m[i] for i in free_pos):
                continue
            his = [i for i, e in enumerate(m) if e and i in hi_pos]
            if not his:
                continue
            assert len(his) == 1 and m[his[0]] == 1
            e = [0] * len(vnames)
            for k, i in enumerate(lo_pos):
                e[k] = m[i]
            e[-2], e[-1] = m[ph], m[ps]
            c = Fraction(c) * (Fraction(gval) ** m[pg] if m[pg] else 1)
            A[r][hi_pos[his[0]]] += ctx.from_dict({tuple(e): fmpq(c.numerator, c.denominator)})
    return A


def unit_part(f):
    """f = c h^a s^b with c a P-unit?  returns True/False"""
    if f.is_zero() or len(f) != 1:
        return False
    (mon, c), = f.to_dict().items()
    if any(mon[:-2]):
        return False
    c = Fraction(int(c.p), int(c.q))
    return c.numerator % P != 0 and c.denominator % P != 0


def strip(row):
    """divide a row by the gcd monomial in (h, s) of its entries (a unit)"""
    nz = [f for f in row if not f.is_zero()]
    if not nz:
        return row
    mh = min(min(m[-2] for m in f.monoms()) for f in nz)
    ms = min(min(m[-1] for m in f.monoms()) for f in nz)
    if mh == 0 and ms == 0:
        return row
    STRIPPED.append((mh, ms))
    e = [0] * len(vnames); e[-2], e[-1] = mh, ms
    mono = ctx.from_dict({tuple(e): 1})
    return [f / mono if not f.is_zero() else f for f in row]   # exact division by a monomial


STRIPPED = []


def eliminate(A):
    A = [list(r) for r in A]
    rows = list(range(len(A))); cols = list(range(len(HI)))
    piv = []
    while True:
        best = None
        for r in rows:
            for c in cols:
                f = A[r][c]
                if unit_part(f):
                    (mon, cf), = f.to_dict().items()
                    key = (mon[-2] + mon[-1], sum(len(A[r][cc]) for cc in cols))
                    if best is None or key < best[0]:
                        best = (key, r, c)
        if best is None:
            break
        _, r0, c0 = best
        pv = A[r0][c0]
        piv.append((labels[r0], HI[c0], str(pv)))
        for r in rows:
            if r == r0 or A[r][c0].is_zero():
                continue
            a = A[r][c0]
            A[r] = strip([pv * A[r][c] - a * A[r0][c] for c in range(len(HI))])
        rows.remove(r0); cols.remove(c0)
    return A, rows, cols, piv


A0 = build(0)
if os.environ.get('X45_H0'):          # the same with h = 0 substituted first (is the rank statement valid at h = 0?)
    hz = {'h': ctx.from_dict({})}
    A0 = [[f.compose(*[gens[n] if n != 'h' else ctx.from_dict({}) for n in vnames]) for f in r] for r in A0]
    print('h = 0 substituted')
nz = sum(1 for r in A0 for f in r if not f.is_zero())
print('A_0 built: 28 x 14, %d non-zero entries (%.1fs)' % (nz, time.time() - t0))
A, rows, cols, piv = eliminate(A0)
print('unit pivots: %d; row strips by (h, s) monomials (exponents): %s' % (len(piv), sorted(set(STRIPPED))))
for lab, var, pv in piv:
    print('   %-16s %-5s %s' % (lab, var, pv))
print('remaining columns:', [HI[c] for c in cols], '; remaining rows: %d (%.1fs)' % (len(rows), time.time() - t0))
kap = -120 * (3 * gens['e3_0'] - gens['e3_2'] + 2 * (gens['h'] - gens['s']) * gens['e3_3']
              + gens['h'] ** 2 * (gens['h'] - gens['s']))
for c in cols:
    ent = [(labels[r], A[r][c]) for r in rows if not A[r][c].is_zero()]
    print('column %s: %d non-zero entries in S' % (HI[c], len(ent)))
    for lab, f in ent:
        q, rem = divmod(f, kap)
        fs = sympy.factor(sympy.sympify(str(f).replace('^', '**')))
        print('   %-16s terms %4d  kappa_6 | entry: %s ; entry = %s' % (lab, len(f), rem.is_zero(),
              fs if len(f) < 40 else '(%d terms)' % len(f)))
        if rem.is_zero():
            print('      entry / kappa_6 =', sympy.factor(sympy.sympify(str(q).replace('^', '**'))))
# control: the same at g = 7/3 (rank 14 expected, so 14 pivots or a non-zero 2-column complement)
A7, rows7, cols7, piv7 = eliminate(build(Fraction(7, 3)))
print('control g = 7/3: unit pivots %d, remaining columns %s' % (len(piv7), [HI[c] for c in cols7]))
for c in cols7:
    ent = [(labels[r], A7[r][c]) for r in rows7 if not A7[r][c].is_zero()]
    print('   column %s: %d non-zero entries' % (HI[c], len(ent)))
print('done (%.1fs)' % (time.time() - t0))


def primes_of(x):
    x = abs(int(x)); out = set()
    for q in range(2, 200):
        while x % q == 0:
            out.add(q); x //= q
    return out, x            # x == 1 iff all prime factors < 200


allp = set()
for lab, var, pv in piv:
    c = Fraction(pv.split('*')[0]) if '*' in pv else Fraction(pv)
    ps_, rest = primes_of(c.numerator)
    assert rest == 1, ('pivot constant with a large prime factor', pv)
    allp |= ps_
for r in rows:
    f = A[r][cols[0]]
    if not f.is_zero():
        q, rem = divmod(f, kap)
        cs = {Fraction(int(c.p), int(c.q)) for c in q.coeffs()}
        for c in cs:
            ps_, rest = primes_of(c.numerator)
            ps2, rest2 = primes_of(c.denominator)
            assert rest == 1 and rest2 == 1, 'final constant with a large prime factor'
            allp |= ps_ | ps2
        print('S entry / kappa_6 is a constant: %s' % (len(q) == 1 and not any(any(m) for m in q.monoms())))
print('prime factors of all pivot constants and of the S entry / kappa_6:', sorted(allp),
      '-> all units at P' if P not in allp else '-> P DIVIDES ONE')
