"""X73 referee: independent check of zero_quadrupole.md (Q = Qbar = 0 identically).

Rows: X64's C3 and the export (both confirmed by indep_engine.py).  Section K = 1, Kbar = k; Q_j = Qbar_j = 0.
Usage: swarm/sw run X73 swarm/X73/review/zq_indep.py
"""
import json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
rows = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())
C3src = (ROOT / 'swarm/X64/lane/polys/C3.txt').read_text().replace('^', '**')
k, r, E, h, dl = sp.symbols('k r E h delta')
cn = {n: sp.Symbol(n) for n in 'hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG'.split()}


def ev(terms, env):
    tot = 0
    for n, d, mono in terms:
        t = sp.Rational(n, d)
        for v, e in mono:
            t *= (sp.I if v == 'I' else env[v]) ** e
        tot += t
    return sp.expand(tot)


def env_of(g0, gb0, hval):
    env = dict(cn)
    env['hF'] = hval
    env.update(K0=1, Kb0=k, g0=g0, gb0=gb0, u0=1, ub0=1 / k)
    for j in range(8):
        env[f'Q{j}'] = 0
        env[f'Qb{j}'] = 0
    return env


# irreducible conic r^2 = h k^2 + E k + delta^2/4;  g/K = (r - delta/2)/k, gb/Kb = (r + delta/2)/k
env = env_of((r - dl / 2) / k, r + dl / 2, h)
conic = r ** 2 - (h * k ** 2 + E * k + dl ** 2 / 4)
C3e = sp.sympify(C3src, locals={'I': sp.I}).subs({sp.Symbol(n): v for n, v in env.items() if isinstance(n, str)})


def red(expr):
    num, den = sp.fraction(sp.together(expr))
    num = sp.expand(num)
    rem = sp.rem(sp.Poly(num, r), sp.Poly(conic, r))
    return sp.factor(den), sp.collect(sp.expand(rem.as_expr()), [r, k])


C3e = sp.expand(sp.sympify(C3src, locals={'I': sp.I}).subs({sp.Symbol(nm): env[nm] for nm in env}))
print('C3: den, rem =', red(C3e / k))
for name in ('L4_W11', 'L4_H03'):
    print(name, red(ev(rows[name], env)))
# reducible: g/K = a constant, h = a^2, Dk = 2ak + delta: gb = delta + k a
a = sp.Symbol('a')
env2 = env_of(a, dl + k * a, a ** 2)
C3r = sp.expand(sp.sympify(C3src, locals={'I': sp.I}).subs({sp.Symbol(nm): env2[nm] for nm in env2}))
print('reducible C3:', sp.factor(sp.collect(sp.expand(C3r * k), k)))
print('reducible 24 k^2 H03:', sp.collect(sp.expand(24 * k ** 2 * ev(rows['L4_H03'], env2)), k))
sol = {a: 0, cn['omF']: sp.Rational(17, 4)}
for name in ('L4_W11', 'L4_H03', 'L4_H12', 'L4_H21', 'L4_H30'):
    print('reducible, a=0, omF=17/4:', name, sp.factor(ev(rows[name], env2).subs(sol)))
sol2 = dict(sol)
sol2.update({cn['hFF']: 0, cn['hFFF']: 0, cn['lFF']: sp.Rational(-73, 16), cn['lFG']: -sp.Rational(11, 4) * cn['omG']})
for name in ('C3',):
    print('reducible control C3:', sp.simplify(C3r.subs(sol2)))
for name in ('L4_W11', 'L4_H03', 'L4_H12', 'L4_H21', 'L4_H30', 'L5_H04', 'L5_W12', 'L5_W21', 'L5_H22'):
    print('reducible control', name, sp.factor(ev(rows[name], env2).subs(sol2)))
