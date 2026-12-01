"""Cross-check of the curve machinery against symbolically prolonged polynomials (D applied with sympy) at a random
non-Killing jet: values D^j phi(p) and directional derivatives d/dt D^j phi(p + t v)."""
import sys
import random
import time
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M126/review/A2_ranks')
from jetlib import *
import sympy as sp

T0 = time.time()
S = System()
random.seed(7)
m = 8
rq = lambda: gq(random.randint(-9, 9), random.randint(1, 7), random.randint(-9, 9), random.randint(1, 7))
p = {c: rq() for c in coords(m) if c not in CONSTS and not c.endswith('b') and 'b' not in c}
p['Kb'] = gconj(p['K'])
p['gb'] = gconj(p['g'])
for j in range(m + 1):
    p[f'Qb{j}'] = gconj(p[f'Q{j}'])
for c in CONSTS:
    p[c] = gq(random.randint(-9, 9), random.randint(1, 7))
v = {c: rq() for c in coords(m)}       # a complex direction (complexified: all coordinates independent)

syms = {}
names = ['K0', 'Kb0', 'g0', 'gb0', 'u0', 'ub0'] + [f'Q{j}' for j in range(m + 1)] + [f'Qb{j}' for j in range(m + 1)] + CONSTS
for n in names:
    syms[n] = sp.Symbol(n)
X = syms
Drule = {X['K0']: X['g0'] - 2 * X['Kb0'] * X['Q0'], X['Kb0']: X['gb0'] - 2 * X['K0'] * X['Qb0'],
         X['g0']: X['hF'] * X['K0'] - 2 * X['gb0'] * X['Q0'], X['gb0']: X['hF'] * X['Kb0'] - 2 * X['g0'] * X['Qb0']}
Drule[X['u0']] = -X['u0'] ** 2 * Drule[X['K0']]
Drule[X['ub0']] = -X['ub0'] ** 2 * Drule[X['Kb0']]
for j in range(m):
    Drule[X[f'Q{j}']] = X[f'Q{j + 1}']
    Drule[X[f'Qb{j}']] = X[f'Qb{j + 1}']


def Dop(e):
    return sp.expand(sum(sp.diff(e, x) * dx for x, dx in Drule.items() if e.has(x)))


def tosym(terms):
    return sp.Add(*[(sp.Rational(int(c[0].p), int(c[0].q)) + sp.I * sp.Rational(int(c[1].p), int(c[1].q)))
                    * sp.Mul(*[X[vn] ** e for vn, e in mon]) for c, mon in terms])


def gsym(a):
    return sp.Rational(int(a[0].p), int(a[0].q)) + sp.I * sp.Rational(int(a[1].p), int(a[1].q))


t_ = sp.Symbol('t_')
subs_line = {X['K0']: gsym(p['K']) + t_ * gsym(v['K']), X['Kb0']: gsym(p['Kb']) + t_ * gsym(v['Kb']),
             X['g0']: gsym(p['g']) + t_ * gsym(v['g']), X['gb0']: gsym(p['gb']) + t_ * gsym(v['gb'])}
subs_line[X['u0']] = 1 / subs_line[X['K0']]
subs_line[X['ub0']] = 1 / subs_line[X['Kb0']]
for j in range(m + 1):
    subs_line[X[f'Q{j}']] = gsym(p[f'Q{j}']) + t_ * gsym(v[f'Q{j}'])
    subs_line[X[f'Qb{j}']] = gsym(p[f'Qb{j}']) + t_ * gsym(v[f'Qb{j}'])
for c in CONSTS:
    subs_line[X[c]] = gsym(p[c]) + t_ * gsym(v[c])

R, res = S.evaluate(p, v, m, 1)
allok = True
for name, jmax in (('C3', 3), ('w11', 2), ('e03', 1), ('e12c', 1)):
    e = tosym(S.polys[name])
    for j in range(jmax + 1):
        f = e.subs(subs_line)
        val = sp.nsimplify(sp.expand(f.subs(t_, 0)))
        der = sp.nsimplify(sp.expand(sp.diff(f, t_).subs(t_, 0)))
        c0 = R.coef(res[name], j, 0)
        c1 = R.coef(res[name], j, 1)
        fj = fmpq(int(sp.factorial(j)))
        ok0 = sp.simplify(val - gsym((c0[0] * fj, c0[1] * fj))) == 0
        ok1 = sp.simplify(der - gsym((c1[0] * fj, c1[1] * fj))) == 0
        allok &= ok0 and ok1
        print(f'{name} j={j}: value matches {ok0}, directional derivative matches {ok1}')
        if j < jmax:
            e = Dop(e)
print('all match:', allok, f'({time.time() - T0:.1f} s)')
