"""M26: analyse a NON-unit Rabinowitsch system of s0_param.py: eliminate everything except the LAST variable of the
msolve input (a parameter), factor the generator of the elimination ideal modulo p, and try to recognise each
irreducible factor as the reduction of a polynomial with small rational coefficients.

Usage: swarm/sw run M26 swarm/M26/audit/s0_analyse.py <file.ms> [<file2.ms> ...]
(calls msolve with taskset -c 0-3)
"""
import re, subprocess, sys, os
from fractions import Fraction
from flint import nmod_poly


def ratrec(v, p, bound=60):
    for q in range(1, bound):
        n = (v * q) % p
        if n > p // 2:
            n -= p
        if abs(n) < bound:
            return Fraction(n, q)
    return None


def analyse(path):
    lines = open(path).read().split('\n')
    vs = lines[0].split(','); p = int(lines[1])
    out = path + '.elimlast'
    if os.path.exists(out):
        os.remove(out)
    subprocess.run(['taskset', '-c', '0-3', 'timeout', '900', 'msolve', '-e', str(len(vs) - 1), '-g', '2', '-t', '4',
                    '-f', path, '-o', out], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    txt = open(out).read() if os.path.exists(out) else ''
    body = ''.join(l for l in txt.splitlines() if not l.startswith('#')).strip()
    if not body:
        return 'NO ANSWER'
    first = body.lstrip('[').split(',')[0].rstrip(']:')
    var = vs[-1]
    co = {}
    for term in first.replace('-', '+-').split('+'):
        term = term.strip()
        if not term:
            continue
        m = re.fullmatch(r'(-?\d+)\*%s\^(\d+)' % re.escape(var), term)
        if m:
            co[int(m.group(2))] = int(m.group(1))
        elif re.fullmatch(r'-?\d+', term):
            co[0] = int(term)
        else:
            return 'first basis element is not univariate in %s: %s' % (var, first[:200])
    deg = max(co)
    P = nmod_poly([co.get(i, 0) % p for i in range(deg + 1)], p)
    res = []
    for g, mult in P.factor()[1]:
        cs = [int(c) for c in g.coeffs()]
        rat = [ratrec(c, p) for c in cs]
        if all(r is not None for r in rat):
            # real roots of the rational polynomial?
            import sympy as sp
            xx = sp.Symbol('x')
            poly = sp.Poly(sum(sp.Rational(r.numerator, r.denominator) * xx**i for i, r in enumerate(rat)), xx)
            nreal = len(sp.real_roots(poly))
            res.append('(%s)^%d [real roots: %d]' % (str(poly.as_expr()).replace('x', var), mult, nreal))
        else:
            res.append('(degree %d factor, coefficients mod p %s, not recognised)^%d' % (g.degree(), cs, mult))
    return 'p=%d: elimination polynomial in %s of degree %d = %s' % (p, var, deg, ' * '.join(res))


for f in sys.argv[1:]:
    print(os.path.basename(f), '->', analyse(f), flush=True)
