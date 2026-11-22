"""M71 prior: feasibility probe for a SYMBOLIC version of cart_L13.py (all jets of stage <= 6 symbolic).

chi = Re sum a_{m,j} |w|^(2j) c_m^(2j)(x) w^m with c_1 = 1 + sum_{i=1..5} (p_i + i q_i) x^i, c_3 = sum_{i=0..3}, c_5 =
sum_{i=0..1} (symbolic coefficients; 22 real unknowns), i.e. exactly the jets of stage <= 6 at the base point.
Computes T, D to total degree 3 in (x, y, z) over Q[unknowns] (python-flint) and reports sizes and times.
Only a probe: it tells whether the symbolic identity check is within a lane's reach on 3 GB."""
import sys, time
from fractions import Fraction as Fr
from math import factorial, comb
from flint import fmpq_mpoly_ctx, Ordering, fmpq

t0 = time.time()
spec = {1: range(1, 6), 3: range(0, 4), 5: range(0, 2)}
names = ['x', 'y', 'z']
for m, rg in spec.items():
    for i in rg:
        names += ['c%d_%d_r' % (m, i), 'c%d_%d_i' % (m, i)]
CTX = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
G = dict(zip(names, CTX.gens()))
X, Y, Z = G['x'], G['y'], G['z']
ZERO = CTX.from_dict({})
ONE = CTX.from_dict({tuple([0] * len(names)): 1})


def trunc(f, d):
    return CTX.from_dict({m: c for m, c in f.to_dict().items() if m[0] + m[1] + m[2] <= d})


def mul(f, g, d):
    # truncate factors first (cheap), then the product
    return trunc(trunc(f, d) * trunc(g, d), d)


def grad(f):
    return [f.derivative(i) for i in range(3)]


def dot(u, v, d):
    out = ZERO
    for a, b in zip(u, v):
        out += mul(a, b, d)
    return out


def cross(u, v, d):
    return [mul(u[1], v[2], d) - mul(u[2], v[1], d), mul(u[2], v[0], d) - mul(u[0], v[2], d),
            mul(u[0], v[1], d) - mul(u[1], v[0], d)]


def re_im_wpow(m):
    re, im = ZERO, ZERO
    for r in range(m + 1):
        term = comb(m, r) * Y ** (m - r) * Z ** r
        k = r % 4
        if k == 0:
            re += term
        elif k == 1:
            im += term
        elif k == 2:
            re -= term
        else:
            im -= term
    return re, im


def a_coef(m, j):
    return Fr((-1) ** j * factorial(m), 4 ** j * factorial(j) * factorial(j + m))


chi = ZERO
rho2 = Y ** 2 + Z ** 2
for m in (1, 3, 5):
    coeffs = {}
    if m == 1:
        coeffs[0] = (ONE, ZERO)
    for i in spec[m]:
        coeffs[i] = (G['c%d_%d_r' % (m, i)], G['c%d_%d_i' % (m, i)])
    deg = max(coeffs)
    wr, wi = re_im_wpow(m)
    for j in range(0, deg // 2 + 1):
        dr, di = ZERO, ZERO
        for i, (cr, ci) in coeffs.items():
            if i >= 2 * j:
                f = factorial(i) // factorial(i - 2 * j)
                dr += f * cr * X ** (i - 2 * j)
                di += f * ci * X ** (i - 2 * j)
        a = a_coef(m, j)
        chi += fmpq(a.numerator, a.denominator) * rho2 ** j * (dr * wr - di * wi)
lapchi = chi.derivative(0).derivative(0) + chi.derivative(1).derivative(1) + chi.derivative(2).derivative(2)
print('chi terms', len(chi), 'harmonic', lapchi.is_zero(), flush=True)
B = grad(chi)
F = dot(B, B, 6); print('F', len(F), round(time.time() - t0, 1), flush=True)
gF = grad(F)
Gs = dot(B, gF, 5); print('G', len(Gs), round(time.time() - t0, 1), flush=True)
gG = grad(Gs)
H = dot(B, gG, 4); print('H', len(H), round(time.time() - t0, 1), flush=True)
gH = grad(H)
N = cross(gF, gG, 4); print('N', [len(v) for v in N], round(time.time() - t0, 1), flush=True)
W = dot(N, B, 4); print('W', len(W), round(time.time() - t0, 1), flush=True)
gW = grad(W)
T = dot(N, gH, 3); print('T', len(T), round(time.time() - t0, 1), flush=True)
D = dot(N, gW, 3); print('D', len(D), round(time.time() - t0, 1), flush=True)
print('probe done', round(time.time() - t0, 1), 's')
