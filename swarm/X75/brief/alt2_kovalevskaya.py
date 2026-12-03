"""X75 brief writer, first test (part 1): the alternative-2 pole of X73's table as a Painleve balance of M126's
level-<=4 flow X (X64's export swarm/X64/lane/r4_exact.json), in the Bishop gauge.

Alternative 2 (swarm/X73/curvature_ends.md): k = K Kb -> infinity with (Dk)^2/k^3 -> -1, x = (g/K + gb/Kb)/2 and torsion
bounded.  In complex arclength sigma = s - s0 this is k ~ -4/sigma^2.  In the Bishop gauge every one of K, Kb, g, gb,
Q, Qb has a simple pole, Q1, Qb1 a double pole and J a pole of order 4 (weights p = 1,1,1,1,1,1,2,2,4).  All profile
constants drop out of the dominant (weight-homogeneous) part, so the leading balance and its Kovalevskaya exponents
are the same at every choice of constants.

Computed here (exact, sympy over Q(i)):
  * the leading coefficients (gauge c, free x0), J's leading coefficient from DQ1 = Q2, and the check of the other
    three dominant equations (DQb1 = Qb2, DJ, and the K, g block);
  * the Kovalevskaya matrix A + diag(p) and its characteristic polynomial (the resonances).
Usage: swarm/sw run X75 swarm/X75/brief/alt2_kovalevskaya.py
"""
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
DATA = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())

STATE = ['K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J']
P = dict(K0=1, Kb0=1, g0=1, gb0=1, Q0=1, Qb0=1, Q1=2, Qb1=2, J=4)
INV = dict(u0='K0', ub0='Kb0', q0='Q0', qb0='Qb0')
CONSTS = ['hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
Y = {v: sp.Symbol(v) for v in STATE}


def weight(mono):
    w = 0
    for v, e in mono:
        if v in P:
            w += P[v] * e
        elif v in INV:
            w -= P[INV[v]] * e
    return w


def to_expr(terms, keep_weight=None):
    out = 0
    for n, d, mono in terms:
        if keep_weight is not None and weight(mono) != keep_weight:
            continue
        t = sp.Rational(n, d)
        for v, e in mono:
            if v == 'I':
                t *= sp.I ** e
            elif v in INV:
                t *= Y[INV[v]] ** (-e)
            elif v in Y:
                t *= Y[v] ** e
            else:
                t *= sp.Symbol(v) ** e
        out += t
    return out


def main():
    for k in ('Q2', 'Qb2', 'ImQQ3'):
        ws = sorted({weight(m) for _, _, m in DATA[k]})
        print(k, 'weights present', ws)
    Q2d = to_expr(DATA['Q2'], 3)
    Qb2d = to_expr(DATA['Qb2'], 3)
    Im3d = to_expr(DATA['ImQQ3'], 5)
    for name, e in (('Q2', Q2d), ('Qb2', Qb2d), ('ImQQ3', Im3d)):
        print('constants in the dominant part of', name, sorted(map(str, e.free_symbols & {sp.Symbol(c) for c in CONSTS})))
    K, Kb, g, gb, Q, Qb, Q1, Qb1, J = (Y[v] for v in STATE)
    half_i = 1 / (2 * sp.I)
    rhs = {
        'K0': -2 * Kb * Q, 'Kb0': -2 * K * Qb, 'g0': -2 * gb * Q, 'gb0': -2 * g * Qb,
        'Q0': Q1, 'Qb0': Qb1, 'Q1': Q2d, 'Qb1': Qb2d,
        'J': (Q2d * Qb1 - Qb2d * Q1) * half_i + Im3d,
    }
    c, x0, J0 = sp.symbols('c x0 J0')
    lead = {'K0': c, 'Kb0': -4 / c, 'g0': c * x0, 'gb0': -4 * x0 / c, 'Q0': -c**2 / 8, 'Qb0': -2 / c**2,
            'Q1': c**2 / 8, 'Qb1': 2 / c**2, 'J': J0}
    sub = {Y[v]: lead[v] for v in STATE}
    # leading-order equations: -p_i a_i = f_i(a)
    eqs = {v: sp.simplify(-P[v] * lead[v] - rhs[v].subs(sub)) for v in STATE}
    sol = sp.solve(eqs['Q1'], J0)
    print('J0 from DQ1 = Q2:', sol)
    assert len(sol) == 1
    J0v = sol[0]
    for v in STATE:
        print('leading residual', v, sp.simplify(eqs[v].subs(J0, J0v)))
    lead['J'] = J0v
    sub = {Y[v]: lead[v] for v in STATE}
    A = sp.Matrix([[sp.diff(rhs[vi], Y[vj]).subs(sub) for vj in STATE] for vi in STATE])
    Kmat = A + sp.diag(*[P[v] for v in STATE])
    Kmat = sp.simplify(Kmat)
    r = sp.Symbol('r')
    cp = sp.factor(sp.simplify((Kmat - r * sp.eye(9)).det()))
    print('characteristic polynomial of the Kovalevskaya matrix:', cp)
    print('resonances:', sp.roots(sp.Poly(sp.numer(sp.together(cp)), r)))
    out = {'J0': str(J0v), 'charpoly': str(cp)}
    (Path(__file__).parent / 'alt2_kovalevskaya.json').write_text(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
