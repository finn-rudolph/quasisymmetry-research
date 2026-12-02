"""X73 referee: independent re-derivation of the constant-curvature theorem (constant_curvature.md).

Inputs: X64's C3 and the exported level-4/5 rows (both confirmed by indep_engine.py).  Own code: jets in the frame
section K = 1 with (a - b)/2 = 1, own leading-order bookkeeping with exponents affine in a parameter.

Usage: swarm/sw run X73 swarm/X73/review/cc_indep.py
"""
import json, sys
from fractions import Fraction as Fr
from pathlib import Path
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq

ROOT = Path(__file__).resolve().parents[3]
rows = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())
src = (ROOT / 'swarm/X64/lane/polys/C3.txt').read_text().replace('^', '**')
c3 = sp.Poly(sp.sympify(src))
rows['C3'] = [[int(c.p), int(c.q), [[str(g), int(e)] for g, e in zip(c3.gens, m) if e]] for m, c in c3.terms()]
CONSTS = ['hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG']


def evaluate(ctx, name, env, units, imag_sign):
    """value of a row; I -> imag_sign (a ring element squaring to -1 is not available, so W rows are divided by i):
    returns (row / i) for W rows, row for H/C rows."""
    total = ctx.constant(0)
    cache = {}
    for n, d, mono in rows[name]:
        t = ctx.constant(fmpq(n, d))
        ip = 0
        for v, e in mono:
            if v == 'I':
                ip = e
                continue
            if (v, e) not in cache:
                val = env[v] ** e
                for un in units:
                    val = val % un
                cache[(v, e)] = val
            t = t * cache[(v, e)]
            for un in units:
                t = t % un
        isW = name.startswith('L') and '_W' in name
        assert ip % 2 == (1 if isW else 0), (name, ip)
        # i^ip / i (W) or i^ip (H): ip even -> (-1)^(ip/2); ip odd -> i^(ip-1)
        sgn = (-1) ** ((ip - (1 if isW else 0)) // 2)
        total = total + (t if sgn > 0 else -t)
    for un in units:
        total = total % un
    return total


# ---------------------------------------------------------------- Part 1: algebraicity at level 4
names1 = ['x', 'u', 'ui', 'v', 'w0', 'w1', 'w2', 'w3', 'k', 'ki'] + CONSTS
R1 = fmpq_mpoly_ctx.get(names1)
G1 = dict(zip(names1, R1.gens()))
x, u, ui, v, k, ki = (G1[n] for n in ('x', 'u', 'ui', 'v', 'k', 'ki'))
W = [G1[f'w{j}'] for j in range(4)]
U1 = [u * ui - 1, k * ki - 1]
dx = G1['hF'] - 1 - x * x + 2 * u


def red1(f):
    for un in U1:
        f = f % un
    return f


def D1(f, acc=None):
    out = dx * f.derivative('x') + v * f.derivative('u') - ui * ui * v * f.derivative('ui') + W[0] * f.derivative('v')
    for j in range(3):
        out = out + W[j + 1] * f.derivative(f'w{j}')
    return red1(out)


env1 = {n: G1[n] for n in CONSTS}
env1.update(K0=R1.constant(1), Kb0=k, g0=x + 1, gb0=k * (x - 1), u0=R1.constant(1), ub0=ki,
            Q0=ki * (x + u) / 2, Qb0=k * (x - u) / 2)
tw = 2 * (1 - u)
for j in range(7):
    env1[f'Q{j + 1}'] = red1(D1(env1[f'Q{j}']) + tw * env1[f'Q{j}'])
    env1[f'Qb{j + 1}'] = red1(D1(env1[f'Qb{j}']) - tw * env1[f'Qb{j}'])
C3 = evaluate(R1, 'C3', env1, U1, None)
print('C3 degree in Dv:', C3.degrees()[names1.index('w0')], ' coefficient of Dv:', C3.derivative('w0'))
assert C3.derivative('w0') == -4 * k * u
P = red1((C3 + 4 * k * u * W[0]) * ki * ui / 4)       # Dv = P(x, u, v)
assert not P.degrees()[names1.index('w1')] and not P.degrees()[names1.index('w0')]
# substitute Dv = P and its derivatives: express rows in x, u, ui, v only
sub = [P]
for j in range(3):
    nxt = D1(sub[-1])
    # nxt involves w0 (via D of v); replace w0 -> P
    nxt = red1(nxt.compose(*[R1.gens()[i] if names1[i] != 'w0' else P for i in range(len(names1))]))
    sub.append(nxt)


def reduce_rows(f):
    for j in (3, 2, 1, 0):
        f = red1(f.compose(*[R1.gens()[i] if names1[i] != f'w{j}' else sub[j] for i in range(len(names1))]))
    return f


Fw = reduce_rows(evaluate(R1, 'L4_W11', env1, U1, None))
Gh = reduce_rows(evaluate(R1, 'L4_H03', env1, U1, None))
iv = names1.index('v')
print('degrees in v: W11/i', Fw.degrees()[iv], ' H03', Gh.degrees()[iv])


def top_at(f, vals, wts):
    deg = lambda e: sum(wts.get(n, 0) * e[i] for i, n in enumerate(names1))
    d = max(deg(e) for e, c in f.terms())
    tot = 0
    for e, c in f.terms():
        if deg(e) != d:
            continue
        t = sp.Rational(int(c.p), int(c.q))
        for i, n in enumerate(names1):
            if e[i]:
                t *= vals.get(n, sp.Symbol(n)) ** int(e[i])
        tot += t
    return d, sp.factor(tot)


Vs, ks = sp.symbols('V k')
wts = dict(x=1, u=1, ui=-1, v=2)
vals = dict(x=1, u=2, ui=sp.Rational(1, 2), v=Vs, k=ks, ki=1 / ks)
dF, tF = top_at(Fw, vals, wts)
dG, tG = top_at(Gh, vals, wts)
print('top W11/i: degree', dF, tF)
print('top H03:   degree', dG, tG)
res = sp.resultant(sp.expand(tF), sp.expand(tG * ks ** 2), Vs)
print('resultant of top parts (H03 times k^2):', sp.factor(res))
print('degrees of the top parts in V:', sp.degree(tF, Vs), sp.degree(tG, Vs))

# ---------------------------------------------------------------- Part 2: places over x = infinity
names2 = ['X', 'Xi', 'Y', 'U', 'V', 'e', 'k', 'ki'] + CONSTS
R2 = fmpq_mpoly_ctx.get(names2)
G2 = dict(zip(names2, R2.gens()))
X, Xi, Y, Uu, Vv, ee, k2, ki2 = (G2[n] for n in names2[:8])
U2 = [X * Xi - 1, k2 * ki2 - 1]


def red2(f):
    for un in U2:
        f = f % un
    return f


def rows_on_ansatz(uexpr, names):
    """u = uexpr(X, Y, U, V) with Y = x^e; returns {row: {(a, b): coefficient}} meaning sum coeff x^(a + b e)."""
    dx2 = G2['hF'] - 1 - X * X + 2 * uexpr

    def D(f):
        return red2(dx2 * (f.derivative('X') - Xi * Xi * f.derivative('Xi') + ee * Y * Xi * f.derivative('Y')))
    env = {n: G2[n] for n in CONSTS}
    env.update(K0=R2.constant(1), Kb0=k2, g0=X + 1, gb0=k2 * (X - 1), u0=R2.constant(1), ub0=ki2,
               Q0=red2(ki2 * (X + uexpr) / 2), Qb0=red2(k2 * (X - uexpr) / 2))
    twist = 2 * (1 - uexpr)
    for j in range(6):
        env[f'Q{j + 1}'] = red2(D(env[f'Q{j}']) + twist * env[f'Q{j}'])
        env[f'Qb{j + 1}'] = red2(D(env[f'Qb{j}']) - twist * env[f'Qb{j}'])
    out = {}
    iX, iXi, iY = 0, 1, 2
    for name in names:
        f = evaluate(R2, name, env, U2, None)
        groups = {}
        for e, c in f.terms():
            key = (int(e[iX]) - int(e[iXi]), int(e[iY]))
            mono = list(e)
            mono[iX] = mono[iXi] = mono[iY] = 0
            groups.setdefault(key, {})[tuple(mono)] = c
        out[name] = {kk: R2.from_dict(vv) for kk, vv in groups.items()}
    return out


INF = None


def leading(groups, lo, hi):
    """the group (a, b) whose exponent a + b e strictly dominates all others on the open interval (lo, hi)"""
    keys = [kk for kk, c in groups.items() if c != 0]

    def val(kk, e):
        return kk[0] + kk[1] * e

    def dominates(k1, k2_):     # k1 > k2 on the open interval
        if k1 == k2_:
            return True
        ok = True
        for end, inf_sign in ((lo, -1), (hi, 1)):
            if end is INF:
                ok &= (k1[1] - k2_[1]) * inf_sign >= 0 and not (k1[1] == k2_[1] and k1[0] < k2_[0])
                if k1[1] == k2_[1]:
                    ok &= k1[0] > k2_[0]
            else:
                ok &= val(k1, end) >= val(k2_, end)
        mid = (Fr(lo) + Fr(hi)) / 2 if lo is not INF and hi is not INF else (Fr(lo) + 1 if lo is not INF else
                                                                              (Fr(hi) - 1 if hi is not INF else 0))
        ok &= val(k1, mid) > val(k2_, mid)
        return ok
    winners = [k1 for k1 in keys if all(dominates(k1, k2_) for k2_ in keys)]
    assert len(winners) == 1, ('no single leading face', lo, hi, winners)
    return winners[0]


def to_sympy(f):
    tot = 0
    for e, c in f.terms():
        t = sp.Rational(int(c.p), int(c.q))
        for i, n in enumerate(names2):
            if e[i]:
                t *= sp.Symbol(n) ** int(e[i])
        tot += t
    return tot


ks, Us, Vsy, es = sp.Symbol('k'), sp.Symbol('U'), sp.Symbol('V'), sp.Symbol('e')
kis = sp.Symbol('ki')


def show(f):
    return sp.factor(sp.together(to_sympy(f).subs(kis, 1 / ks)))


# (a) u = U x^e, e > 1 (u dominates x)
A = rows_on_ansatz(Uu * Y, ['C3'])
for lo, hi in ((1, 2), (2, INF)):
    kk = leading(A['C3'], lo, hi)
    print(f'u = U x^e, e in ({lo},{hi}): C3 leading face x^({kk[0]} + {kk[1]} e), coefficient', show(A['C3'][kk]))
# e = 2 exactly: Dx = hF - 1 + (2U - 1) x^2; leading group with Y = x^2 merged
A2 = rows_on_ansatz(Uu * X * X, ['C3', 'L4_W11'])
for name in ('C3', 'L4_W11'):
    g = A2[name]
    top = max(kk[0] for kk, c in g.items() if c != 0)
    Cs = sp.Symbol('C')
    print(f'u = U x^2: {name} leading x^{top}, coefficient in C = 2U - 1:',
          sp.factor(show(g[(top, 0)]).subs(Us, (Cs + 1) / 2)))
# (b) u = U x^e, e < 1 (u = o(x)), and e = 1
B = rows_on_ansatz(Uu * Y, ['L4_W11', 'L5_W12'])
for name in ('L5_W12',):
    kk = leading(B[name], INF, 1)
    print(f'u = U x^e, e < 1: {name} leading face x^({kk[0]} + {kk[1]} e), coefficient', show(B[name][kk]))
B1 = rows_on_ansatz(Uu * X, ['L4_W11'])
g = B1['L4_W11']
top = max(kk[0] for kk, c in g.items() if c != 0)
z0 = sp.Symbol('z0')
print(f'u = U x (z0 = -U): W11/i leading x^{top}, coefficient', sp.factor(show(g[(top, 0)]).subs(Us, -z0)))
# (c) z0 = -1: u = x - 2 V x^t (d = (x-u)/2 = V x^t small);  z0 = +1: u = -x + 2 V x^t (c small)
for sign, label in ((1, 'z0=-1 (d small)'), (-1, 'z0=+1 (c small)')):
    Cc = rows_on_ansatz(sign * X - sign * 2 * Vv * Y, ['C3', 'L4_W11', 'L5_W12', 'L5_W21'])
    for lo, hi in ((-1, 1), (INF, -1)):
        for name in ('C3', 'L4_W11', 'L5_W12', 'L5_W21'):
            kk = leading(Cc[name], lo, hi)
            print(f'{label}, t in ({lo},{hi}): {name} face x^({kk[0]} + {kk[1]} t):', show(Cc[name][kk]))
    # t = -1 exactly: merge groups with exponent a - b
    for name in ('C3', 'L4_W11', 'L5_W12', 'L5_W21'):
        merged = {}
        for kk, c in Cc[name].items():
            merged[kk[0] - kk[1]] = merged.get(kk[0] - kk[1], 0) + to_sympy(c).subs(es, -1)
        top = max(a for a, c in merged.items() if sp.expand(c) != 0)
        print(f'{label}, t = -1: {name} leading x^{top}:', sp.factor(sp.together(merged[top].subs(kis, 1 / ks))))
