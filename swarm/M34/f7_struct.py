"""Structure of the five polynomials: coefficients of the top a-jets; reduction of T11, D11 modulo R1, R1'."""
import pickle, sys
import sympy as sp
from flint import fmpq_mpoly_ctx, Ordering
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
G = dict(zip(names, ctx.gens()))
EQ = {nm: ctx.from_dict(d['polys'][nm]) for nm in ('R1_im', 'T11_re', 'T11_im', 'D11_re', 'D11_im')}
def show(c, cut=400):
    if c.is_zero():
        return '0'
    cc, fs = c.factor()
    s = str(cc) + '*' + '*'.join(('(%s)' % q if e == 1 else '(%s)^%d' % (q, e)) for q, e in fs) if fs else str(cc)
    return s if len(s) < cut else '[%d terms, %d factors]' % (len(c), len(fs))
def coeff(f, v, e):
    """coefficient of v^e in f (as polynomial in the other variables)"""
    i = names.index(v)
    out = {}
    for mon, co in f.to_dict().items():
        if mon[i] == e:
            m2 = list(mon); m2[i] = 0
            out[tuple(m2)] = co
    return ctx.from_dict(out)
R1 = EQ['R1_im']
print('R1: coeff of a2:', show(coeff(R1, 'a2', 1)))
for nm in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = EQ[nm]
    print(nm, ': coeff of a3:', show(coeff(f, 'a3', 1)))
    c22 = coeff(f, 'a2', 2)
    print('    coeff of a2^2:', show(c22))
    for v in ('g3', 'k4', 'h3', 'k3'):
        if v in names:
            c = coeff(f, v, 1)
            print('    coeff of %s: %s' % (v, show(c)))
