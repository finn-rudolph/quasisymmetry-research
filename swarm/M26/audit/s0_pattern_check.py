"""M26: machine check of the exceptional-parameter pattern of (S0) at stage 9 with (h, r = omega) free and a fixed.

Reads the outputs of s0_analyse.py (elimination polynomial in omega of each non-unit Rabinowitsch system, factored
modulo p) and compares, modulo p, with
    alpha_y test:  omega^2 + 1/4
    alpha_z test:  (omega^2 + 1/4) * (omega^2 - a omega + (a^2 + 1)/4)^2 .
Both have no real root for real a (discriminants -1 and -1).
Usage: python3 swarm/M26/audit/s0_pattern_check.py <analysis file> [...]
"""
import re, sys
from fractions import Fraction


def modp(fr, p):
    fr = Fraction(fr)
    return fr.numerator * pow(fr.denominator, -1, p) % p


def pmul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return out


def parse_factor(txt, p):
    """one factor '(...)^m [...]' -> (coefficient list low..high mod p, multiplicity)"""
    m = re.match(r'\(degree \d+ factor, coefficients mod p \[([0-9, ]+)\], not recognised\)\^(\d+)', txt)
    if m:
        return [int(c) % p for c in m.group(1).split(',')], int(m.group(2))
    m = re.match(r'\((.*)\)\^(\d+) \[real roots: \d+\]', txt)
    expr, mult = m.group(1), int(m.group(2))
    co = {}
    for term in expr.replace(' - ', ' + -').split(' + '):
        term = term.strip()
        mm = re.fullmatch(r'(-?[0-9/]*)\*?omega\*\*(\d+)(/\d+)?', term)
        if mm:
            c = mm.group(1); c = '1' if c == '' else ('-1' if c == '-' else c)
            co[int(mm.group(2))] = Fraction(c) / (Fraction(mm.group(3)[1:]) if mm.group(3) else 1)
            continue
        mm = re.fullmatch(r'(-?[0-9/]*)\*?omega(/\d+)?', term)
        if mm:
            c = mm.group(1); c = '1' if c == '' else ('-1' if c == '-' else c)
            co[1] = Fraction(c) / (Fraction(mm.group(2)[1:]) if mm.group(2) else 1)
            continue
        co[0] = Fraction(term)
    deg = max(co)
    return [modp(co.get(i, 0), p) for i in range(deg + 1)], mult


ok = bad = 0
for path in sys.argv[1:]:
    for line in open(path):
        m = re.match(r's0par_(\S+?)_1_1_1_m1_homega_ux_(110|101)_p(\d+)\.ms -> p=\d+: elimination polynomial in omega of degree (\d+) = (.*)', line.strip())
        if not m:
            continue
        a = Fraction(m.group(1).replace('o', '/').replace('m', '-'))
        test, p = m.group(2), int(m.group(3))
        prod = [1]
        for ftxt in m.group(5).split(' * '):
            co, mult = parse_factor(ftxt, p)
            for _ in range(mult):
                prod = pmul(prod, co, p)
        q1 = [modp(Fraction(1, 4), p), 0, 1]
        q2 = [modp((a * a + 1) / 4, p), modp(-a, p), 1]
        expect = q1 if test == '110' else pmul(q1, pmul(q2, q2, p), p)
        good = (prod == expect)
        ok += good; bad += (not good)
        print('a = %-5s p = %d %s: degree %s, %s' % (a, p, 'alpha_y' if test == '110' else 'alpha_z', m.group(4),
                                                    'matches the pattern' if good else 'DOES NOT MATCH'))
print('%d systems match the pattern, %d do not' % (ok, bad))
sys.exit(1 if bad or not ok else 0)
