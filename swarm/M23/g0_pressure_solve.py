"""Solve the constants making Q2 = C3 = Q3 = 0 identically on the class G = 0 with pressure/current
(tau = I2 - nu/kappa^2, kappa^2 = A + B cos(2 nu s), A^2 - B^2 = 1, B != 0).  Exact (sympy on the reduced coefficients)."""
import sympy as sp
from flint import fmpq
import g0_pressure as gp          # computes dQ2, dC3, dQ3 (coefficient dictionaries)

names = ['xi', 'x', 'w'] + gp.cn
syms = {n: sp.Symbol(n) for n in names}
def tosym(p):
    tot = 0
    for m, c in p.to_dict().items():
        term = sp.Rational(int(c.p), int(c.q))
        for i, e in enumerate(m):
            if e:
                term *= syms[names[i]] ** int(e)
        tot += term
    return tot.subs(syms['nui'], 1 / syms['nu'])
eqs = {}
for nm, d in (('Q2', gp.dQ2), ('C3', gp.dC3), ('Q3', gp.dQ3)):
    for key, dd in d.items():
        eqs[(nm,) + key] = sp.expand(tosym(gp.ctx.from_dict(dd)))
nu, A, I2, pp = syms['nu'], syms['A'], syms['I2'], syms['pp']
b20, b11, b02, c30, c21, c12, c03, j2, I4 = [syms[n] for n in ('b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'j2', 'I4')]
sol = {b11: sp.Integer(0)}
sol[b20] = b02 + sp.Rational(1, 2)
e = sp.expand(eqs[('Q2', 0, 0)].subs(sol))
sol[b02] = sp.solve(e, b02)[0]
sol[b20] = sol[b20].subs(b02, sol[b02])
sol[c21] = c03
# pp from the kappa^-2 coefficient of Q3
e = sp.factor(sp.expand(eqs[('Q3', -1, 0)].subs(sol).subs(sol)))
print('Q3 kappa^-2 coefficient:', e)
ppsol = sp.solve(e, pp)
print('pp solutions:', ppsol)
sol[pp] = ppsol[0]
def S(expr):
    expr = sp.sympify(expr)
    for _ in range(3):
        expr = expr.subs(sol)
    return sp.simplify(expr)
lin = [S(eqs[k]) for k in (('C3', 1, 0), ('C3', 0, 0), ('Q3', 0, 0), ('Q3', 1, 0))]
s4 = sp.solve(lin, [c30, c12, j2, I4], dict=True)
print('linear system for (c30, c12, j2, I4): solutions', len(s4))
for k, v in s4[0].items():
    sol[k] = sp.simplify(v)
print('--- constants:')
for k in (b20, b11, b02, pp, c30, c12, j2, I4):
    print('  ', k, '=', sp.factor(S(sol[k])))
print('--- all coefficient functions after substitution:')
ok = True
for key in sorted(eqs):
    val = S(eqs[key])
    if val != 0:
        ok = False
    print('  ', key, ':', val)
print('ALL ZERO:', ok)
