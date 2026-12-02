"""Loader for the level-3 and level-4 polynomials in this directory (see README.md), for checking only.

    from ring import load, d, cj, V
    P = load()            # dict: name -> sympy expression
    d(expr)               # derivative along the axis, using (L2) and Q_j' = Q_{j+1}
    cj(expr)              # formal complex conjugate (K <-> Kb, g <-> gb, Q_j <-> Qb_j, u <-> ub, i -> -i)

Run as a script for a self-check (a few seconds):  python ring.py
"""
import os
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = ['K0', 'Kb0', 'g0', 'gb0', 'u0', 'ub0', 'hF', 'hFF', 'hFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
NAMES += [f'Q{j}' for j in range(8)] + [f'Qb{j}' for j in range(8)]
V = {n: sp.Symbol(n) for n in NAMES}
K, Kb, g, gb, u, ub, hF = (V[n] for n in ('K0', 'Kb0', 'g0', 'gb0', 'u0', 'ub0', 'hF'))
Q, Qb = V['Q0'], V['Qb0']

RULE = {K: g - 2 * Kb * Q, Kb: gb - 2 * K * Qb, g: hF * K - 2 * gb * Q, gb: hF * Kb - 2 * g * Qb}
RULE[u] = -u ** 2 * RULE[K]
RULE[ub] = -ub ** 2 * RULE[Kb]
for j in range(7):
    RULE[V[f'Q{j}']] = V[f'Q{j + 1}']
    RULE[V[f'Qb{j}']] = V[f'Qb{j + 1}']

SWAP = {K: Kb, Kb: K, g: gb, gb: g, u: ub, ub: u}
for j in range(8):
    SWAP[V[f'Q{j}']] = V[f'Qb{j}']
    SWAP[V[f'Qb{j}']] = V[f'Q{j}']


def d(e):
    return sp.expand(sum(sp.diff(e, v) * r for v, r in RULE.items()))


def cj(e):
    e = sp.expand(e).subs(sp.I, -sp.I)
    return e.xreplace(SWAP)


def load():
    loc = dict(V)
    loc['I'] = sp.I
    out = {}
    for nm in ('w0', 'c', 'C3', 'O', 'w11', 'e03', 'e12'):
        with open(os.path.join(HERE, nm + '.txt')) as f:
            out[nm] = sp.expand(sp.sympify(f.read().strip(), locals=loc))
    return out


if __name__ == '__main__':
    P = load()
    assert sp.expand(d(P['w0'])) == 0, 'W on the axis is not constant'
    assert sp.expand(P['C3'] - cj(P['C3'])) == 0, 'C3 is not real'
    print({k: len(sp.Add.make_args(v)) for k, v in P.items()})
    print('self-check OK: w0 constant along the axis, C3 real')
