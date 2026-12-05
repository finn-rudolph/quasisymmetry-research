"""REVIEW_3 (referee): own construction of X84's Euler combination (fast.md) on the referee rows (review/eng.py, its
own derivation eng.D), its support in the unforced supercritical and critical regimes, and its two leading forms.

euler = 4 t Pi_C3(C3) + 12 Pi_H30(H30) + 4 Pi_W31(W31'), Pi(f): for k, rho: f <- D f + (2i + j + k - rho) x f,
(i, j) = (1, 2), (2, 4), (2, 5), roots (5,4,3,2,13/2), (5,13/2,1/2), (3,1/2) (fast.md). W31' = W31_eng / t, the
lane's normalization (review/compare_lane_rows.txt: t-shift 1); also tried with W31_eng itself as a control.
Weight of t^i x^a (jet order j): i - a m - j p.
"""
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path
from flint import fmpq
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import eng  # noqa: E402

t0 = time.time()
G, D, x, t = eng.G, eng.D, eng.x, eng.t
rows = eng.rows()
C3, H30, W31 = rows['C3'][0], rows['H30'][0], rows['W31'][0]
q, rem = divmod(W31, t)
assert rem == 0, "W31_eng not divisible by t"


def Pi(f, i, j, roots):
    for k, rho in enumerate(roots):
        f = D(f) + (2 * i + j + k - rho) * x * f
    return f


h = fmpq(1, 2)
variant = sys.argv[1] if len(sys.argv) > 1 else 'lane'
W = q if variant == 'lane' else W31
euler = (4 * t * Pi(C3, 1, 2, [5, 4, 3, 2, fmpq(13, 2)]) + 12 * Pi(H30, 2, 4, [5, fmpq(13, 2), h])
         + 4 * Pi(W, 2, 5, [3, h]))
print('variant', variant, 'terms', len(euler), 'time', round(time.time() - t0, 1), flush=True)
IX = eng.IX
jet = [(v, int(v[1:])) for v in eng.NAMES if v[0] in 'cd' and v[1:].isdigit()]
parts = {}
for e, cf in euler.terms():
    i, a = int(e[IX['t']]), int(e[IX['x']])
    j = int(sum(k * int(e[IX[v]]) for v, k in jet))
    parts.setdefault((i, a, j), []).append((e, cf))
print('support (i, a, j):', sorted(parts), flush=True)


def weight(k, p, m):
    i, a, j = k
    return Fr(i) - a * Fr(m) - j * Fr(p)


# unforced supercritical: p >= 1, delta = p - m >= delta0 (1/2 for omega_F != 4, 0 for omega_F = 4)
# w1 = 1 - m - 5p (the (1,1,5) weight), w2 = 2 - 6p (the (2,0,6) weight); w1 - w2 = delta - 1.
special = {(1, 1, 5), (2, 0, 6)}


def check_region(delta0):
    bad = []
    for k in parts:
        if k in special:
            continue
        # region A: delta in [delta0, 1], need w >= w1 ; region B: delta >= 1, need w >= w2 ; strict in the interior
        def fA(p, d):
            return weight(k, p, p - d) - weight((1, 1, 5), p, p - d)

        def fB(p, d):
            return weight(k, p, p - d) - weight((2, 0, 6), p, p - d)
        okA = fA(1, delta0) >= 0 and fA(1, 1) >= 0 and fA(2, delta0) - fA(1, delta0) >= 0
        nzA = any(v != 0 for v in (fA(1, delta0), fA(1, 1), fA(2, delta0) - fA(1, delta0)))
        okB = fB(1, 1) >= 0 and fB(2, 1) - fB(1, 1) >= 0 and fB(1, 2) - fB(1, 1) >= 0
        nzB = any(v != 0 for v in (fB(1, 1), fB(2, 1) - fB(1, 1), fB(1, 2) - fB(1, 1)))
        # m may be negative (bounded or vanishing centre): covered, delta unbounded in region B
        # strict on the line delta = 1, p > 1 (both special monomials tie there)
        okL = fA(1, 1) >= 0 and fA(2, 1) - fA(1, 1) >= 0 and (fA(1, 1) > 0 or fA(2, 1) - fA(1, 1) > 0)
        if not (okA and nzA and okB and nzB and okL):
            bad.append(k)
    return bad


for d0, name in ((Fr(1, 2), 'omega_F != 4 (delta >= 1/2)'), (Fr(0), 'omega_F = 4 (delta > 0)')):
    print('supercritical', name, ': monomials violating strict domination:', check_region(d0), flush=True)
# critical p = 1, 0 < m < 1: (1,1,5) must be the unique minimum
badc = [k for k in parts if k != (1, 1, 5) and not (weight(k, 1, 0) >= weight((1, 1, 5), 1, 0)
        and weight(k, 1, 1) >= weight((1, 1, 5), 1, 1)
        and (weight(k, 1, 0) > weight((1, 1, 5), 1, 0) or weight(k, 1, 1) > weight((1, 1, 5), 1, 1)))]
print('critical p = 1, 0 < m < 1: monomials violating strict domination:', badc, flush=True)


def poly_of(k):
    return eng.R.from_dict({e: cf for e, cf in parts.get(k, [])})


f115, f206 = poly_of((1, 1, 5)), poly_of((2, 0, 6))
print('(1,1,5) part:', f115, flush=True)
print('(2,0,6) part terms:', len(f206), flush=True)
# exponential crossing: c_k = u^k c, d_k = (-u)^k d; x -> X, t -> 1
import sympy as sp  # noqa: E402
u, c, d, X = sp.symbols('u c d X')
sub = {}
for v, k in jet:
    sub[v] = (u**k * c) if v[0] == 'c' else ((-u)**k * d)


def ev(f):
    s = 0
    for e, cf in f.terms():
        term = sp.Rational(int(cf.p), int(cf.q))
        for n, ex in zip(eng.NAMES, e):
            if ex == 0:
                continue
            if n == 't':
                continue
            if n == 'x':
                term *= X**ex
            elif n in sub:
                term *= sub[n]**ex
            else:
                term *= sp.Symbol(n)**ex
        s += term
    return sp.factor(sp.expand(s))


print('(1,1,5) on the crossing:', ev(f115), flush=True)
print('(2,0,6) on the crossing:', ev(f206), flush=True)
print('time', round(time.time() - t0, 1), 's; complete', flush=True)
