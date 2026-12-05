"""M141 referee: helical-axis germs WITHOUT stellarator-symmetric constants (b11, c21 free; c03 = 0 by the angle gauge).
Do the level-<=4 equations (EngineHel, x-coefficients) force b11 = c21 = 0?  Then the lane's helical result covers
every helical-axis germ with k0 nu != 0 and C != 0 (P is automatically odd about a zero of x = P).  Exact over Q."""
import sys
from pathlib import Path
import sympy as sp
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'lane'))
from engine_hel import EngineHel  # noqa: E402
E = EngineHel(zero=('c03', 'e31', 'e13'))
E.setB(); E.first_order()
c2, Q2 = E.level(2)
c3, Q3 = E.level(3)
k0, nu, T0, x = sp.symbols('k0 nu T0 x')
cs = {n: sp.Symbol(n) for n in E.cnames}
sub = {'L': 1 / k0, 'nui': 1 / nu, 'k0': k0, 'nu': nu, 'T0': T0, 'x': x}
def tosym(p):
    out = 0
    for m, c in p.to_dict().items():
        t = sp.Rational(int(c.p), int(c.q))
        for i, e in enumerate(m):
            if e:
                nm = E.names[i]
                t *= (sub[nm] if nm in sub else cs[nm]) ** e
        out += t
    return sp.expand(out)
for nm, p in (('Q2', Q2), ('C3', c3[2]), ('Q3', Q3)):
    P = sp.Poly(tosym(p), x)
    for (e,), co in P.terms():
        if e % 2 == (1 if nm != 'C3' else 0) or True:
            f = sp.factor(co)
            syms = sorted(str(s) for s in f.free_symbols if s.name in ('b11', 'c21'))
            print('%s x^%d: odd-constant symbols %s; %s' % (nm, e, syms, str(f)[:160]))
print('--- with b11 = 0 (forced: Q2 x^1 and C3 x^3 give b11 (2 T0 k0^2 + k0^4 nu - 2 nu) = b11 (2 T0 k0^2 + k0^4 nu - 20 nu) = 0)')
for nm, p in (('C3', c3[2]), ('Q3', Q3)):
    P = sp.Poly(tosym(p).subs(cs['b11'], 0), x)
    for (e,), co in P.terms():
        f = sp.factor(co)
        if f.has(cs['c21']):
            print('%s x^%d: %s' % (nm, e, f))
