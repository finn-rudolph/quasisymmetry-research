"""Reproduce the 33272082 failure and test the corrected signed C42 face.

Run from repository root with swarm/sw run X219 swarm/X219/diagnose.py.
Use the terminal construction indexed as in 7013569 and the shared input
from X257. This is diagnostic integer arithmetic only. The kernel checks
the corrected face in PlaceZeroSignedQuarticCheck.
"""
import sys

sys.path.insert(0, "lean-pressure/gen")
import pressure_input_tables as m
import pressure_quartic_tables as q
from pressure_input_tables import (
    B, Ins, addO, coeffO, const, cstO, digit, divO, hcO, intVO, mulO, mulR,
    padd, parse_terms, pmul, pscale, red_code, redO, shapeO, shiftUO, shiftVO,
    subO, var, variables,
)


def terminal(unrestricted=False):
    """Mirror beforeE and termAtO, returning the denominator and integer column."""
    Q = q.quarticQ()
    P = Q.P
    pilot = P.b

    def strength(i, j):
        if (i, j) == (0, 3):
            return var(31)
        if i + j == 4:
            return var(44 + j)
        return pilot(i, j)

    P.b = strength
    P.j2, P.j4, P.jn = var(32), var(33), var(34)
    # Old qE.c4 = -pp2 assumes I2 = 0. X257 keeps the term 2*j2*I2.
    if unrestricted:
        Q.c4 = padd(Q.c4, pscale(pmul(P.j2, P.I2), 2))
    I = q.Ins4(4, Q, q.RS4)
    I.cs = q.CS4 + list(range(44, 49))
    m.ALLOWED.update([31, 32, 33, 34])
    X = shapeO(3, Ins(3, P), 3)
    w = q.WO(4, I, X)
    pu = q.PuOf(4, I, w, X, mulR)
    pv = q.PvOf(4, I, w, X, mulR)
    t = mulO(B, cstO(4, const(1)), hcO(4, addO(shiftUO(pu), shiftVO(pv))))
    Y = X[0], X[1], subO(X[2], t)
    a = mulR(B, I.k2i, hcO(4, q.longO(4, I, Y, mulR)))
    Z = addO(Y[0], a), Y[1], Y[2]
    b = mulR(B, I.k, intVO(24, hcO(3, q.jacO(4, I, Z, mulR))))
    F = Z[0], subO(Z[1], b), Z[2]
    w = q.WO(4, I, F)
    pu = q.PuOf(4, I, w, F, mulO)
    pv = q.PvOf(4, I, w, F, mulO)
    d, p = divO(redO(coeffO(1, 3, pu)))
    e, h = divO(redO(coeffO(2, 2, pv)))
    return 5 * d * e, padd(pscale(h[0, 0], 2*d), pscale(p[0, 0], -3*e))


def reindex(code):
    """Old b40,...,b04 occupy 44..48. New b40 is 39 and b31,...,b04 are 44..47."""
    return code + sum((256**dst - 256**src) * digit(code, src)
                      for src, dst in zip(range(44, 49), [39, 44, 45, 46, 47]))


def pretty(p):
    def mono(k):
        return '*'.join(f'{i}^{digit(k, i)}' for i in sorted(variables({k: 1})))
    return [(v, mono(k)) for k, v in sorted(p.items())[:10]]


def substitute(p, tab):
    """Expand, then reduce k*ki = n*ni = 1 and J^2 = -1 as in Face.reduce."""
    out = {}
    for code, coeff in p.items():
        term = const(coeff)
        while code:
            i = ((code & -code).bit_length() - 1) // 8
            f = tab.get(i, var(i))
            assert q.noCarry(q.orAll(term), q.orAll(f))
            term = pmul(term, f)
            code -= 256**i
        for k, b in term.items():
            r = min(digit(k, 19) // 2, 8)
            j = red_code(k) - r * 2 * 256**19
            out[j] = out.get(j, 0) + b * (-1)**r
    return {i: c for i, c in out.items() if c}


def run(N, p, corrected):
    print('corrected substitution' if corrected else 'original substitution')
    print("row", N, len(p), "support", sorted(variables(p)))
    assert len(p) == 7811 and max(p) < 256**(48 if N == 120 else 49)
    print("valid range", True, "old noSeven", not (variables(p) & {42, 43}))
    seventh = {k: v for k, v in p.items() if digit(k, 42) or digit(k, 43)}
    assert seventh == {4 + 3*256**3 + 256**4 + 256**i + 256**j: -8*(N//120)
                       for i, j in [(5, 42), (12, 43)]}
    print("seventh", pretty(seventh))

    J = var(19)
    jn = pmul(J, var(2))
    changes = {k: {} for k in [19, 20, 21, 22, 23, 24, 26, 35, 40, 41]}
    changes[37] = padd(pscale(var(27), 2), var(25), -4)
    changes[4] = padd(var(4), pmul(jn, {2*256: 1}), -1)
    for i in range(5, 12):
        changes[i] = padd(var(i), var(i+7))
        changes[i+7] = pmul(J, padd(var(i+7), var(i), -1))
    if corrected:
        # Slots 20 and 21 now hold k^15 D^7 R and k^10 D^7 q.
        changes[42] = {256**20 + 15*256: 1, 256**21 + 10*256: 1}
        changes[43] = pmul(J, {256**20 + 15*256: -1, 256**21 + 10*256: 1})
    moved = substitute(p, changes)
    weights = [-1, 1, 0, 0, 1] + [1+2*i for i in range(7)] + [-4+2*i for i in range(7)]

    def weight(k):
        return sum(digit(k, i) * w for i, w in enumerate(weights))

    top = {k: v for k, v in moved.items() if weight(k) == 9}
    degree = max(map(weight, moved))
    print('moved', len(moved), 'max weight', degree)
    print('top', len(top), 'support', sorted(variables(top)))
    assert degree == 9 and max(top) < 256**39
    assert len(top) == (43 if corrected else 41)

    # Evaluate the two jet recurrences at leading coefficients A and Z.
    model = {0: const(1), 1: const(1), 4: pscale(var(4), 4)}
    T, U = var(4), var(12)
    for i in range(7):
        model[i+5], model[i+12] = T, U
        T = pscale(pmul(T, jn), -1-2*i)
        U = pscale(pmul(U, jn), 4-2*i)
    if corrected:
        model[20], model[21] = T, U
    value = substitute(pscale(top, 5), model)
    bracket = padd(pscale(pmul(var(12), var(2)), 12984), J, 43)
    answer = pscale(pmul({256**4 + 4*256**2: 1}, bracket), -21*N)
    delta = padd(value, answer, -1)
    print('value', len(value), pretty(value), 'diff', len(delta), pretty(delta))
    if corrected:
        assert not delta
    else:
        assert delta == {5*256**2 + 256**4 + 256**12: 10810800*(N//120)}


if __name__ == "__main__":
    N, p = terminal()
    assert N == 17280
    run(N, p, False)
    run(N, p, True)
    with open('lean-pressure/QS/Data/ClockDiskInputRow42.lean') as f:
        shared = parse_terms(f.read())
    diff = padd({reindex(k): c for k, c in p.items()}, pscale(shared, N//120), -1)
    print("differences before imposing I2 = 0", len(diff), pretty(diff))
    assert len(diff) == 3 and all(digit(k, 35) == digit(k, 32) == 1 for k in diff)
    print("All coefficients agree under the original I2 = 0 hypothesis.")
    scale, full = terminal(unrestricted=True)
    assert {reindex(k): 120*c for k, c in full.items()} == pscale(shared, scale)
    print("With 2*j2*I2 restored, all unrestricted coefficients agree.")
    run(120, shared, False)
    run(120, shared, True)
    print('All diagnostics passed.')
