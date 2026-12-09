"""M176: second engine for Lemma A (chart Kovalevskaya matrix at the type-(ii) balance), plain Python + Fraction.

Independent of chart_kovalevskaya.py (no sympy, no substitution): reads the field with laurent.py's parser, keeps in
each component D(y_i) the monomials of chart weight exactly m_i + 1 ((R2) weights t:-2, c,d,a,u,v:1, eta:2; constants
are coefficients), which is f_i(0, U) - m_i U_i, differentiates them exactly at the balance
U0 = (-1/4, 1/2, 1/2, 0, -1, -1, 0), with the fourteen constants set to random rationals (three draws), and computes
the characteristic polynomial by Faddeev-LeVerrier over Q.  Also checks f(0, U0) = 0 and that no monomial of chart
weight > m_i + 1 occurs.
Run: swarm/sw run M176 swarm/M176/scripts/kovalevskaya_fraction.py
"""
import random
import sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm" / "M146" / "attach" / "rows"))
import laurent  # noqa: E402

field = laurent._read(ROOT / "swarm" / "M146" / "attach" / "rows" / "field.txt", laurent.ALL)
CH = list(laurent.CHART)                      # t c d a u v e
W = {"t": -2, "c": 1, "d": 1, "a": 1, "u": 1, "v": 1, "e": 2}
U0 = {"t": Fr(-1, 4), "c": Fr(1, 2), "d": Fr(1, 2), "a": Fr(0), "u": Fr(-1), "v": Fr(-1), "e": Fr(0)}
nch = len(CH)


def chart_weight(ex):
    return sum(W[n] * e for n, e in zip(CH, ex[:nch]))


def top_part(poly, target):
    top = {}
    for ex, co in poly.items():
        w = chart_weight(ex)
        assert w <= target, ("weight above top", w, target)
        if w == target:
            top[ex] = co
    return top


def ev(poly, pt, consts):
    tot = Fr(0)
    for ex, co in poly.items():
        term = Fr(co)
        for n, e in zip(CH, ex[:nch]):
            if e:
                term *= pt[n] ** e
        for n, e in zip(laurent.CONST, ex[nch:]):
            if e:
                term *= consts[n] ** e
        tot += term
    return tot


def dpoly(poly, var):
    i = CH.index(var)
    out = {}
    for ex, co in poly.items():
        e = ex[i]
        if e:
            ex2 = list(ex)
            ex2[i] -= 1
            out[tuple(ex2)] = out.get(tuple(ex2), 0) + co * e
    return out


# the seven field components as dicts; D_u etc. are given in the file
comp = {n: field["D_" + n] for n in CH}
tops = {n: top_part(comp[n], W[n] + 1) for n in CH}
print("no monomial above the top weight in any component: OK")


def charpoly(M):
    n = len(M)
    I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    Mk = [row[:] for row in I]
    coeffs = [Fr(1)]
    AM = None
    c = Fr(1)
    Mprev = [[Fr(0)] * n for _ in range(n)]
    for k in range(1, n + 1):
        # M_k = A M_{k-1} + c_{n-k+1} I ; c_{n-k} = -tr(A M_k)/k
        if k == 1:
            Mk = I
        else:
            Mk = [[sum(M[i][l] * Mprev[l][j] for l in range(n)) + coeffs[-1] * I[i][j] for j in range(n)]
                  for i in range(n)]
        AMk = [[sum(M[i][l] * Mk[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
        ck = -sum(AMk[i][i] for i in range(n)) / k
        coeffs.append(ck)
        Mprev = Mk
    return coeffs  # lambda^n + c1 lambda^{n-1} + ... + cn


def polymul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


expect = [Fr(1)]
for r in (-1, 1, 1, 1, 2, 3, 4):
    expect = polymul(expect, [Fr(1), Fr(-r)])
random.seed(176)
for draw in range(3):
    consts = {n: Fr(random.randint(-9, 9), random.randint(1, 7)) for n in laurent.CONST}
    if consts["dl"] == 0:
        consts["dl"] = Fr(1)
    f0 = {n: W[n] * U0[n] + ev(tops[n], U0, consts) for n in CH}
    assert all(v == 0 for v in f0.values()), f0
    J = [[(W[i] if i == j else 0) + ev(dpoly(tops[i], j), U0, consts) for j in CH] for i in CH]
    cp = charpoly(J)
    print(f"draw {draw}: f(0,U0) = 0; Kovalevskaya matrix rows:")
    for i, row in zip(CH, J):
        print("   ", i, [str(x) for x in row])
    print("    char poly coefficients:", [str(c) for c in cp])
    assert cp == expect, (cp, expect)
print("characteristic polynomial = (l+1)(l-1)^3(l-2)(l-3)(l-4) at all three draws: OK")
