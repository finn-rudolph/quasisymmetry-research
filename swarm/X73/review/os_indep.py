"""X73 referee: independent check of one_slope.md (a stationary metric slope a = g/K forces Killing data).

Section K = 1, Kbar = k, g = a, gbar = a k + U (delta/U = 1), Q = 1/2, Qbar = (U + k(2a - k - l))/2, twist a - k.
Usage: swarm/sw run X73 swarm/X73/review/os_indep.py
"""
import json, sys
from pathlib import Path
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cc_indep import evaluate, CONSTS, rows   # noqa: E402  (rows: X64 C3 + export)

names = ['k', 'ki', 'l', 'n', 'w0', 'w1', 'w2', 'a', 'U'] + [c for c in CONSTS if c != 'hF']
R = fmpq_mpoly_ctx.get(names)
G = dict(zip(names, R.gens()))
k, ki, l, n, a, U = (G[x] for x in ('k', 'ki', 'l', 'n', 'a', 'U'))
W = [G['w0'], G['w1'], G['w2']]
units = [k * ki - 1]


def red(f):
    return f % units[0]


def D(f):
    out = k * l * f.derivative('k') - ki * l * f.derivative('ki') + n * f.derivative('l') + W[0] * f.derivative('n')
    out = out + W[1] * f.derivative('w0') + W[2] * f.derivative('w1')
    return red(out)


env = {c: G[c] for c in CONSTS if c != 'hF'}
env['hF'] = a * a + U
env.update(K0=R.constant(1), Kb0=k, g0=a, gb0=a * k + U, u0=R.constant(1), ub0=ki,
           Q0=R.constant(fmpq(1, 2)), Qb0=red((U + k * (2 * a - k - l)) / 2))
tw = 2 * (a - k)
for j in range(6):
    env[f'Q{j + 1}'] = red(D(env[f'Q{j}']) + tw * env[f'Q{j}'])
    env[f'Qb{j + 1}'] = red(D(env[f'Qb{j}']) - tw * env[f'Qb{j}'])
C3 = evaluate(R, 'C3', env, units, None)
print('coefficient of Dn in C3:', C3.derivative('w0'))
assert C3.derivative('w0') == -2 * k * k
P = red((C3 + 2 * k * k * W[0]) * ki * ki / 2)
sub = [P]
for j in range(2):
    nxt = D(sub[-1])
    nxt = red(nxt.compose(*[R.gens()[i] if names[i] != 'w0' else P for i in range(len(names))]))
    sub.append(nxt)


def reduce_rows(f):
    for j in (2, 1, 0):
        f = red(f.compose(*[R.gens()[i] if names[i] != f'w{j}' else sub[j] for i in range(len(names))]))
    return f


Fw = reduce_rows(evaluate(R, 'L4_W11', env, units, None))
Gh = reduce_rows(evaluate(R, 'L4_H03', env, units, None))
inn = names.index('n')
print('degree in n: W11/i', Fw.degrees()[inn], ' H03', Gh.degrees()[inn])


def top(f, vals, wts):
    deg = lambda e: sum(wts.get(x, 0) * int(e[i]) for i, x in enumerate(names))
    d = max(deg(e) for e, c in f.terms())
    tot = 0
    for e, c in f.terms():
        if deg(e) == d:
            t = sp.Rational(int(c.p), int(c.q))
            for i, x in enumerate(names):
                if e[i]:
                    t *= vals.get(x, sp.Symbol(x)) ** int(e[i])
            tot += t
    return d, sp.factor(tot)


Ns = sp.Symbol('N')
vals = dict(k=1, ki=1, l=3, n=Ns)
wts = dict(k=1, ki=-1, l=1, n=2)
dF, tF = top(Fw, vals, wts)
dG, tG = top(Gh, vals, wts)
print('top W11/i', dF, tF, '| top H03', dG, tG)
print('resultant', sp.resultant(sp.expand(tF), sp.expand(tG), Ns))
# bounded l -> L at k -> infinity: n, Dn -> 0; highest k powers of P (=Dn), F, G at l = L, n = 0
Ls = sp.Symbol('L')
for nm, f in (('Dn', P), ('W11/i', Fw), ('H03', Gh)):
    best = {}
    for e, c in f.terms():
        if e[inn]:
            continue
        dk = int(e[0]) - int(e[1])
        t = sp.Rational(int(c.p), int(c.q))
        for i, x in enumerate(names):
            if i in (0, 1) or not e[i]:
                continue
            t *= (Ls if x == 'l' else sp.Symbol(x)) ** int(e[i])
        best[dk] = best.get(dk, 0) + t
    top_k = max(dd for dd, c in best.items() if sp.expand(c) != 0)
    print(f'bounded l: {nm} highest k power {top_k}:', sp.factor(best[top_k]))
