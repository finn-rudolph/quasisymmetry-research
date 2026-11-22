# Last updated 2026-11-21 20:58 by the referee of X40 (Claude Opus 5.5)
"""Referee cross-check (X40 REVIEW): read msolve's -P 1 output for a zero-dimensional ideal mod p and test whether its
eliminating polynomial is squarefree of degree equal to the ideal degree (then the ideal is radical: reduced).
Usage: msolve_squarefree.py <msolve -P 1 output file>"""
import sys, ast, re, hashlib
from flint import nmod_poly
path = sys.argv[1]
txt = open(path).read().strip().rstrip(':')
data = ast.literal_eval(txt)
dim, rest = data[0], data[1]
p, nv, deg, names, lin = rest[0], rest[1], rest[2], rest[3], rest[4]
param = rest[5][1]
elim = param[0][1]
P = nmod_poly(elim, p)
dP = P.derivative()
g = P.gcd(dP)
print('FILE', path, 'SHA256', hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16])
print('DIM', dim, 'PRIME', p, 'IDEAL_DEGREE', deg, 'VARS', names, 'LINEAR_FORM', lin)
print('ELIM_DEGREE', P.degree(), 'GCD(P,P\') DEGREE', g.degree())
fac = P.factor()
print('FACTOR_DEGREES', sorted(f.degree() for f, e in fac[1]), 'MULTIPLICITIES', sorted(set(e for f, e in fac[1])))
print('REDUCED' if (dim == 0 and P.degree() == deg and g.degree() == 0) else 'NOT CERTIFIED')
