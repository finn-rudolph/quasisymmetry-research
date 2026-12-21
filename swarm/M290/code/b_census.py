"""M290 (B): census of Beltrami mode pairs (lam = 1) for further exceptions, including the gamma = 0 families.

Modes: CK(m, k) with m in -3..8 and random rational k (|k| <= 3, |k| != 1, denominator <= 6; seeded), N_j and M_n
(j, n = 0..5; code/b_null.py, code/b_bz.py).  For each non-parallel pair: both edges (B0-independent, Prop. B3),
number of certified coefficients among n = 1..8.  A pair with no certified coefficient on either edge is FLAGGED and
then evaluated at finite amplitude: T(B0 + Re[b1] + Re[(0.7+0.4i) b2]) at two points for B0 = 0 and B0 = Lundquist.
Expected: only the structural cases ((N_0, X) type and the gamma = 0 pairs of out/b_bz.txt) are flagged, and only
the exceptions E1 = (N_0, N_1), E2 = (M_0, N_0) with B0 = 0 give T ~ 0.
"""
import sys
import random
import itertools
from fractions import Fraction
sys.path.insert(0, 'swarm/M290/code')
from b_modes import *

I = acb(0, 1)


def count_nonzero(e):
    return sum(1 for n in range(1, 9) if certified_nonzero(e[n]))


def null_mode(P, j, lam, conj=False):
    n = P.order + 1
    R = radial(power_taylor(j, P.r0, n), n)
    m, k = j + 1, arb(lam)
    E = angular(-m if conj else m, -k if conj else k, P.th0, P.z0, n)
    Br = R * E
    Bt = Br * acb(0, -1 if conj else 1)
    return [Br, Bt, Jet.const(0, n)]


def bz_mode(P, n, lam, conj=False):
    N_ = P.order + 1
    lam = arb(lam)
    S = angular(n if conj else -n, -lam if conj else lam, P.th0, P.z0, N_)
    cj = (lambda a: a.conjugate()) if conj else (lambda a: a)
    rn = radial(power_taylor(n, P.r0, N_), N_)
    rp = radial(power_taylor(n + 1, P.r0, N_), N_)
    if n >= 1:
        rm = radial(power_taylor(n - 1, P.r0, N_), N_)
        am = -I * n / lam
    else:
        rm = Jet.const(0, N_)
        am = acb(0)
    ap = -I * lam / (n + 1)
    Br = (rm * cj(am / 2) + rp * cj(ap / 2)) * S
    Bt = (rm * cj(am / (2 * I)) - rp * cj(ap / (2 * I))) * S
    Bz = rn * S
    return [Br, Bt, Bz]


def real_of(fp, fm, c=1):
    c = acb(c)
    return [(a * c + b * c.conjugate()) * acb(0.5) for a, b in zip(fp, fm)]


lam = arb(1)


def mode(P, spec, conj=False):
    kind = spec[0]
    if kind == 'CK':
        _, m, k = spec
        return ck_mode(P, m, arb(k.numerator) / k.denominator, lam, conj=conj)
    if kind == 'N':
        return null_mode(P, spec[1], lam, conj)
    return bz_mode(P, spec[1], lam, conj)


def mk(spec):
    """(m, k) of the mode as Fractions."""
    if spec[0] == 'CK':
        return Fraction(spec[1]), spec[2]
    if spec[0] == 'N':
        return Fraction(spec[1] + 1), Fraction(1)
    return Fraction(-spec[1]), Fraction(1)


def name(spec):
    return 'CK(%d,%s)' % (spec[1], spec[2]) if spec[0] == 'CK' else '%s_%d' % spec


random.seed(290)
ks = sorted({Fraction(p, q) for q in range(1, 7) for p in range(-18, 19)
             if abs(Fraction(p, q)) <= 3 and abs(Fraction(p, q)) != 1})
ck_modes = []
while len(ck_modes) < 40:
    m, k = random.randint(-3, 8), random.choice(ks)
    if (m, k) != (0, 0) and ('CK', m, k) not in ck_modes:
        ck_modes.append(('CK', m, k))
g0 = [('N', j) for j in range(6)] + [('M', n) for n in range(6)]
pairs = list(itertools.combinations(g0, 2))
pairs += [(a, b) for a in g0 for b in random.sample(ck_modes, 8)]
pairs += random.sample(list(itertools.combinations(ck_modes, 2)), 200)

pts = [(arb('0.8'), arb('0.9'), arb('0.35')), (arb('0.55'), arb('2.1'), arb('-0.7'))]
P = Point(*pts[0])
cache = {}


def get(spec, conj):
    key = (spec, conj)
    if key not in cache:
        cache[key] = mode(P, spec, conj)
    return cache[key]


print('CK modes (random, seed 290):', ', '.join(name(s) for s in ck_modes))
print('pair | #certified edge+ | edge- (of 8) at pt0')
n_tested, flagged = 0, []
for a, b in pairs:
    (m1, k1), (m2, k2) = mk(a), mk(b)
    if m1 * k2 - m2 * k1 == 0:
        continue
    ep = edge(P, get(a, False), get(b, False))
    em = edge(P, get(a, False), get(b, True))
    x, y = count_nonzero(ep), count_nonzero(em)
    n_tested += 1
    print('  %s + %s | %d | %d' % (name(a), name(b), x, y), flush=True)
    if x + y == 0:
        flagged.append((a, b))
print('tested pairs: %d; flagged (no certified edge coefficient): %d' % (n_tested, len(flagged)))

print('== flagged pairs at finite amplitude: T(B0 + Re b1 + Re[(0.7+0.4i) b2]) at 2 points')
c2 = acb('0.7', '0.4')
for a, b in flagged:
    out = []
    for pt in pts:
        Q = Point(*pt)
        B1 = real_of(mode(Q, a), mode(Q, a, True))
        B2 = real_of(mode(Q, b), mode(Q, b, True), c2)
        for tag, B0 in (('B0=0', None), ('B0=L', lundquist(Q, lam))):
            B = add(B1, B2) if B0 is None else add(B0, B1, B2)
            T = T_of(B, Q)[0]
            out.append('%s r=%.2f %s' % (tag, float(pt[0].mid()), 'NZ' if certified_nonzero(T) else '0? (|T|<=%.0e)' % float(abs(T).upper())))
    print('  %s + %s | %s' % (name(a), name(b), ' ; '.join(out)), flush=True)
