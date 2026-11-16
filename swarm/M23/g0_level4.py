"""Fourth order on the class G = 0 with pressure/current (exact).

1. Re-derive the third-order constants from the class engine (levels 2, 3) and check they solve all coefficient
   equations.  2. Level 4: coefficient equations of c2, c3, Q4 (Laurent in kappa, linear in kappa'); solve for the new
   constants (e40, e31, e22, e13, e04, pp2); report what remains for (nu, A, I2).
"""
import sympy as sp, time, pickle
from engine_g0 import EngineG0
t0 = time.time()
E = EngineG0()
E.setB(); E.first_order()
c2, Q2 = E.level(2)
c3, Q3 = E.level(3)
c4, Q4 = E.level(4)
syms = {n: sp.Symbol(n) for n in E.names}
def tosym(p):
    tot = 0
    for m, c in p.to_dict().items():
        term = sp.Rational(int(c.p), int(c.q))
        for i, e in enumerate(m):
            if e:
                term *= syms[E.names[i]] ** int(e)
        tot += term
    return tot.subs(syms['nui'], 1 / syms['nu'])
def eqs_of(p):
    return {k: sp.expand(tosym(v)) for k, v in E.collect(p).items()}
nu, A, I2, pp = syms['nu'], syms['A'], syms['I2'], syms['pp']
b20, b11, b02, c30, c21, c12, c03, j2, I4 = [syms[n] for n in ('b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'j2', 'I4')]
e3 = {}
for nm, p in (('Q2', Q2), ('C3', c3[2]), ('Q3', Q3)):
    for k, v in eqs_of(p).items():
        e3[(nm,) + k] = v
sol = {b11: sp.Integer(0), c21: c03}
sol[b20] = b02 + sp.Rational(1, 2)
sol[b02] = sp.solve(sp.expand(e3[('Q2', 0, 0)].subs(sol)), b02)[0]
sol[b20] = sol[b20].subs(b02, sol[b02])
sol[pp] = sp.solve(sp.expand(e3[('Q3', -2, 0)].subs(sol).subs(sol)), pp)[0]
def S(expr):
    expr = sp.sympify(expr)
    for _ in range(3):
        expr = expr.subs(sol)
    return sp.together(sp.expand(expr))
lin = [S(e3[k]) for k in (('C3', 2, 0), ('C3', 0, 0), ('Q3', 0, 0), ('Q3', 2, 0))]
s4 = sp.solve(lin, [c30, c12, j2, I4], dict=True)[0]
for k, v in s4.items():
    sol[k] = sp.factor(v)
bad = [k for k in e3 if sp.simplify(S(e3[k])) != 0]
print('third order: all coefficient equations vanish:', not bad, bad, ' t=%.0fs' % (time.time() - t0))
print('pp =', sp.factor(sol[pp]), '; j2 =', sol[j2])
# ---------------- level 4
e4 = {}
for nm, p in (('c2', c4[2]), ('c3', c4[3]), ('Q4', Q4)):
    for k, v in eqs_of(p).items():
        e4[(nm,) + k] = sp.numer(S(v))
        e4[(nm,) + k] = sp.expand(e4[(nm,) + k])
new = [syms[n] for n in ('e40', 'e31', 'e22', 'e13', 'e04', 'pp2')]
nz = {k: v for k, v in e4.items() if v != 0}
print('level 4: %d coefficient equations, %d not identically zero after third-order constants; t=%.0fs' % (len(e4), len(nz), time.time() - t0))
for k in sorted(nz):
    v = nz[k]
    deg = {str(x): sp.degree(v, x) for x in new + [c03] if v.has(x)}
    print('  ', k, 'terms', len(sp.Add.make_args(v)), 'degrees in new constants:', deg)
pickle.dump({str(k): str(v) for k, v in nz.items()}, open('swarm/M23/runs/g0_level4_eqs.pkl', 'wb'))
pickle.dump({str(k): str(v) for k, v in sol.items()}, open('swarm/M23/runs/g0_level3_sol.pkl', 'wb'))
