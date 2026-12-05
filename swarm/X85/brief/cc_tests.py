"""X85 brief, first test, step 2, on the constant-curvature system of cc_system.py (same session):
 (a) control: the helical family of M141 (T1 = 0, T0 constant; points mod q from M141's lane/helical_points.py)
     must satisfy T2cc = R1 = R2 = 0 identically in P0; perturbing I4 or c12 must break it;
 (b) structure: R1, R2 as polynomials in (P0, T0, T1) after clearing 1/T0: the coefficients of the top powers of T1,
     and the top forms under weights w(P0) = 1, w(T0) = a, w(T1) = a + 1 (a pole of P with T ~ (s-s1)^(-a));
 (c) algebraicity: Res_T1(R1, R2) at random rational constants: nonzero?  (T then algebraic over C(P) on a
     non-helical orbit, as in X73's constant-curvature proof.)
Exact over Q (flint); (a) exact mod q.
"""
import json
import random
import subprocess
import sys
import time
from fractions import Fraction

src = open('swarm/X85/brief/cc_system.py').read()
exec(src.split("with open('swarm/X85/brief/runs/cc_system.txt'")[0])
t1 = time.time()

# ---- (a) helical control -------------------------------------------------------------------------------------
q = 10007
pts_file = 'swarm/X85/brief/runs/hel_pts_%d.json' % q
subprocess.run([sys.executable, 'swarm/M141/lane/helical_points.py', str(q), '3', pts_file], check=True)
pts = json.load(open(pts_file))['survivors']


def const_sub(vals):
    """substitute numbers (dict name -> int/Fraction) for generators; L, nui, Ti from k0, nu, T0."""
    s = {}
    for n, v in vals.items():
        s[n] = one * fmpq(v.numerator, v.denominator) if isinstance(v, Fraction) else one * v
    if 'k0' in vals:
        kv = Fraction(vals['k0'])
        s['L'] = one * fmpq((1 / kv).numerator, (1 / kv).denominator)
    if 'nu' in vals:
        nv = Fraction(vals['nu'])
        s['nui'] = one * fmpq((1 / nv).numerator, (1 / nv).denominator)
    if 'T0' in vals:
        tv = Fraction(vals['T0'])
        s['Ti'] = one * fmpq((1 / tv).numerator, (1 / tv).denominator)
    return s


def modq_zero(p, qq):
    for c in p.coeffs():
        nmr, dnm = int(c.p), int(c.q)
        assert dnm % qq, 'denominator divisible by q'
        if nmr % qq:
            return False
    return True


def modq_vals(pt, qq):
    vals = {k: v for k, v in pt.items() if k != 'P1'}
    vals.update({'b11': 0, 'c21': 0, 'c03': 0, 'T1': 0})
    # inverses mod q as integers: L = k0^-1 etc. are set via Fractions -> use modular inverses instead
    s = {n: one * int(v) for n, v in vals.items()}
    s['L'] = one * pow(vals['k0'], -1, qq)
    s['nui'] = one * pow(vals['nu'], -1, qq)
    s['Ti'] = one * pow(vals['T0'], -1, qq)
    return s


for pt in pts:
    s = modq_vals(pt, q)
    res = [modq_zero(compose(p, s), q) for p in (T2cc, R1, R2)]
    s2 = dict(s)
    s2['I4'] = s['I4'] + 1
    neg1 = [modq_zero(compose(p, s2), q) for p in (R1, R2)]
    s3 = dict(s)
    s3['c12'] = s['c12'] + 1
    neg2 = [modq_zero(compose(p, s3), q) for p in (R1, R2)]
    print('(a) helical point mod %d %s: T2cc, R1, R2 identically 0 in P0: %s; I4+1: %s; c12+1: %s'
          % (q, {k: pt[k] for k in ('k0', 'nu', 'T0')}, res, neg1, neg2), flush=True)

# ---- (b) structure -------------------------------------------------------------------------------------------
iT1, iP0, iT0, iTi = idx['T1'], idx['P0'], idx['T0'], idx['Ti']


def clear_Ti(p):
    """multiply by T0^m to remove Ti (using Ti*T0 = 1)."""
    m = p.degrees()[iTi]
    return red(p * T0 ** m)


R1p, R2p, T2p = clear_Ti(R1), clear_Ti(R2), clear_Ti(T2cc)
for nm, p in (('T0*T2cc', T2p), ('R1', R1p), ('R2', R2p)):
    dg = p.degrees()
    print('(b) %s * T0^m: deg P0 %d, T0 %d, T1 %d' % (nm, dg[iP0], dg[iT0], dg[iT1]), flush=True)


def coeff_in(p, i, e):
    out = {}
    for m, c in p.to_dict().items():
        if m[i] == e:
            mm = list(m)
            mm[i] = 0
            out[tuple(mm)] = c
    return ctx.from_dict(out) if out else zero


for nm, p in (('R1', R1p), ('R2', R2p)):
    dT = p.degrees()[iT1]
    for e in range(dT, max(dT - 2, -1), -1):
        ce = coeff_in(p, iT1, e)
        print('(b) %s, coefficient of T1^%d: %d terms: %s' % (nm, e, len(ce), ce if len(ce) < 30 else '...'),
              flush=True)


def wtop(p, a):
    """top form under w(P0) = 1, w(T0) = a, w(T1) = a + 1 (constants, k0, L, nu, nui weight 0)."""
    best, out = None, {}
    for m, c in p.to_dict().items():
        w = int(m[iP0]) + a * int(m[iT0]) + (a + 1) * int(m[iT1])
        if best is None or w > best:
            best, out = w, {m: c}
        elif w == best:
            out[m] = c
    return best, ctx.from_dict(out)


for a in (Fraction(-1), Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(3)):
    for nm, p in (('T0*T2cc', T2p), ('R1', R1p), ('R2', R2p)):
        w, tf = wtop(p, a)
        cons = [c for c in CON if tf.degrees()[idx[c]] > 0]
        print('(b) a = %s: top form of %s, weight %s, %d terms, constants %s%s'
              % (a, nm, w, len(tf), cons, (': ' + str(tf)) if len(tf) <= 6 else ''), flush=True)

# ---- (c) algebraicity at random rational constants ---------------------------------------------------------------
rng = random.Random(85)
for trial in range(3):
    vals = {c: Fraction(rng.randint(-9, 9), rng.randint(1, 5)) for c in CON}
    vals['k0'] = Fraction(rng.randint(1, 7), rng.randint(1, 3))
    vals['nu'] = Fraction(rng.choice([-1, 1]) * rng.randint(1, 7), rng.randint(1, 3))
    s = const_sub(vals)
    A, B = compose(R1p, s), compose(R2p, s)
    t2 = time.time()
    res = A.resultant(B, 'T1')
    gcd = A.gcd(B)
    dg = res.degrees()
    print('(c) trial %d: Res_T1(R1, R2) nonzero: %s, %d terms, deg P0 %d, T0 %d; gcd(R1, R2) degrees %s; %.1fs'
          % (trial, not res.is_zero(), len(res), dg[iP0], dg[iT0], gcd.degrees() if not gcd.is_constant() else 1,
             time.time() - t2), flush=True)
    # the T2cc-relation must also be compatible: X(R1), X(R2) on the curve -> count points (generic: finite)
print('done %.1fs' % (time.time() - t_start), flush=True)
