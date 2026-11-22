"""M71 prior: SYMBOLIC independent check of M25 Prop. 4 (a) as stored for Lemma F (R1 of stage6_real.pkl).

All jets of stage <= 7 at the base point symbolic: c_1 = 1 + (k0 + i h0) x + sum_{i=2..6} (p_i + i q_i) x^i,
c_3 = (r30 + i J) + sum_{i=1..4} (r3i + i s3i) x^i with J := (2 g0 - 6 k0 h0 + h1)/24, h1 = 2 q2 - 2 k0 h0 (an affine
change of coordinates Im c_3(0) <-> g0, so that W(0) is the monomial 2 k0 g0; checked below), c_5 = sum_{i=0..2},
c_7 = const.  1/k0 and 1/g0 are the extra variables ik, ig (monomials reduced with k0 ik = g0 ig = 1).
Cartesian T, D (total degree <= 3) and the line functions k, h, a, g from their geometric definitions (as in
cart_L13.py), then, as identities in Q[jets, 1/k0, 1/g0]:
   W(0) = 2 k0 g0;   Re E1 = 0;   Im E1 + g0 * R1_stored(jets) = 0,    E1 := D_{1,0} + 2 k0 i T_{1,0}.
Shares no code with M25; reads swarm/M25/runs/stage6_real.pkl (hash printed)."""
import sys, time, pickle, hashlib
from fractions import Fraction as Fr
from math import factorial, comb
from flint import fmpq_mpoly_ctx, Ordering, fmpq

t0 = time.time()
names = ['x', 'y', 'z', 'k0', 'h0', 'g0', 'r30', 'ik', 'ig']
c1i = list(range(2, 7))
for i in c1i:
    names += ['p%d' % i, 'q%d' % i]
for i in range(1, 5):
    names += ['r3%d' % i, 's3%d' % i]
for i in range(0, 3):
    names += ['r5%d' % i, 's5%d' % i]
names += ['r70', 's70']
CTX = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
V = dict(zip(names, CTX.gens()))
X, Y, Z = V['x'], V['y'], V['z']
ZERO = CTX.from_dict({})
ONE = CTX.from_dict({tuple([0] * len(names)): 1})
IK, IG, K0, G0 = (names.index(n) for n in ('ik', 'ig', 'k0', 'g0'))


def fq(v):
    v = Fr(v)
    return fmpq(v.numerator, v.denominator)


def reduce_(f):
    """monomials: cancel k0 against ik and g0 against ig"""
    d = {}
    for m, c in f.to_dict().items():
        m = list(m)
        e = min(m[K0], m[IK]); m[K0] -= e; m[IK] -= e
        e = min(m[G0], m[IG]); m[G0] -= e; m[IG] -= e
        m = tuple(m)
        d[m] = d.get(m, 0) + c
    return CTX.from_dict({m: c for m, c in d.items() if c != 0})


def trunc(f, d):
    return CTX.from_dict({m: c for m, c in f.to_dict().items() if m[0] + m[1] + m[2] <= d})


def mul(f, g, d):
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


h1 = 2 * V['q2'] - 2 * V['k0'] * V['h0']
J = (2 * V['g0'] - 6 * V['k0'] * V['h0'] + h1) * fq(Fr(1, 24))
cs = {1: {0: (ONE, ZERO), 1: (V['k0'], V['h0'])},
      3: {0: (V['r30'], J)},
      5: {}, 7: {0: (V['r70'], V['s70'])}}
for i in c1i:
    cs[1][i] = (V['p%d' % i], V['q%d' % i])
for i in range(1, 5):
    cs[3][i] = (V['r3%d' % i], V['s3%d' % i])
for i in range(0, 3):
    cs[5][i] = (V['r5%d' % i], V['s5%d' % i])

chi = ZERO
rho2 = Y ** 2 + Z ** 2
for m, coeffs in cs.items():
    deg = max(coeffs)
    wr, wi = re_im_wpow(m)
    for j in range(0, deg // 2 + 1):
        dr, di = ZERO, ZERO
        for i, (cr, ci) in coeffs.items():
            if i >= 2 * j:
                f = factorial(i) // factorial(i - 2 * j)
                dr += f * cr * X ** (i - 2 * j)
                di += f * ci * X ** (i - 2 * j)
        a = Fr((-1) ** j * factorial(m), 4 ** j * factorial(j) * factorial(j + m))
        chi += fq(a) * rho2 ** j * (dr * wr - di * wi)
lapchi = chi.derivative(0).derivative(0) + chi.derivative(1).derivative(1) + chi.derivative(2).derivative(2)
assert lapchi.is_zero()
B = grad(chi)
F = dot(B, B, 6); gF = grad(F)
G = dot(B, gF, 5); gG = grad(G)
H = dot(B, gG, 4); gH = grad(H)
N = cross(gF, gG, 4)
W = dot(N, B, 4); gW = grad(W)
T = dot(N, gH, 3)
D = dot(N, gW, 3)
print('Cartesian T, D done', round(time.time() - t0, 1), 's', flush=True)


def at(f, e):
    """coefficient of x^e0 y^e1 z^e2 (a polynomial in the jets)"""
    return CTX.from_dict({(0, 0, 0) + m[3:]: c for m, c in f.to_dict().items() if m[:3] == e})


NS = 5


def line(f):
    return [at(f, (i, 0, 0)) for i in range(NS)]


def smul(a, b):
    return [reduce_(sum((a[i] * b[n - i] for i in range(n + 1)), ZERO)) for n in range(NS)]


def sinv(a, inv0):
    r = [ZERO] * NS
    r[0] = inv0
    for n in range(1, NS):
        r[n] = reduce_(-inv0 * sum((a[i] * r[n - i] for i in range(1, n + 1)), ZERO))
    return r


def sder(a):
    return [a[i + 1] * (i + 1) for i in range(NS - 1)] + [ZERO]


By, Bz = line(B[1]), line(B[2])
assert all(v.is_zero() for v in line(B[0]))
b2 = [p + q for p, q in zip(smul(By, By), smul(Bz, Bz))]
assert b2[0] == ONE
ib2 = sinv(b2, ONE)
k = smul([p + q for p, q in zip(smul(By, sder(By)), smul(Bz, sder(Bz)))], ib2)
h = smul([p - q for p, q in zip(smul(Bz, sder(By)), smul(By, sder(Bz)))], ib2)
Wl = line(W)
chkW = reduce_(Wl[0] - 2 * V['k0'] * V['g0'])
print('W(0) = 2 k0 g0:', chkW.is_zero(), flush=True)
iW = sinv(Wl, V['ik'] * V['ig'] * fq(Fr(1, 2)))
uy, uz = smul(line(N[1]), iW), smul(line(N[2]), iW)
a = [p - q for p, q in zip(smul(Bz, uy), smul(By, uz))]
assert reduce_(k[0] - V['k0']).is_zero() and reduce_(h[0] - V['h0']).is_zero()
b6 = smul(b2, smul(b2, b2))
kb6 = smul(k, b6)
g = smul(Wl, sinv(kb6, V['ik']))
g = [reduce_(v * fq(Fr(1, 2))) for v in g]
assert reduce_(g[0] - V['g0']).is_zero()
print('line jets done', round(time.time() - t0, 1), 's', flush=True)
jets = {}
for nm, s in (('k', k), ('h', h), ('a', a), ('g', g)):
    for j in range(NS):
        jets['%s%d' % (nm, j)] = reduce_(s[j] * factorial(j))

raw = open('swarm/M25/runs/stage6_real.pkl', 'rb').read()
print('stage6_real.pkl sha256', hashlib.sha256(raw).hexdigest())
st = pickle.loads(raw)
RCTX = fmpq_mpoly_ctx.get(st['names'], Ordering.degrevlex)
R1 = RCTX.from_dict(st['polys']['R1_im'])
used = [n for n, d in zip(st['names'], R1.degrees()) if d > 0]
print('R1 uses', used)
imgs = [jets[n] if n in jets else ZERO for n in st['names']]
R1c = reduce_(R1.compose(*imgs, ctx=CTX))
print('R1 composed: terms', len(R1c), round(time.time() - t0, 1), 's', flush=True)

T10 = (at(T, (0, 1, 0)) * fq(Fr(1, 2)), -at(T, (0, 0, 1)) * fq(Fr(1, 2)))     # (Re, Im)
D10 = (at(D, (0, 1, 0)) * fq(Fr(1, 2)), -at(D, (0, 0, 1)) * fq(Fr(1, 2)))
ReE1 = D10[0] - 2 * V['k0'] * T10[1]
ImE1 = D10[1] + 2 * V['k0'] * T10[0]
ok1 = reduce_(ReE1).is_zero()
ok2 = reduce_(ImE1 + V['g0'] * R1c).is_zero()
free5 = all(ImE1.degrees()[names.index(n)] == 0 for n in ('r50', 's50', 'r51', 's51', 'r52', 's52', 'r70', 's70'))
print('Re E1 = 0 identically:', ok1)
print('Im E1 + g0 R1_stored(jets) = 0 identically:', ok2, '(Im E1 terms %d)' % len(ImE1))
print('E1 free of c_5, c_7 (gamma_5 eliminated, no stage-7 jets):', free5)
# negative control
R1bad = RCTX.from_dict({m: (c + 1 if i == 0 else c) for i, (m, c) in enumerate(st['polys']['R1_im'].items())})
bad = reduce_(ImE1 + V['g0'] * reduce_(R1bad.compose(*imgs, ctx=CTX))).is_zero()
print('negative control (one R1 coefficient + 1) detected:', not bad)
print('ALL OK' if (ok1 and ok2 and free5 and chkW.is_zero() and not bad) else 'FAILED', round(time.time() - t0, 1), 's')
