"""X85 referee: an independent exporter of the pressure level-<=5 rows on a constant-curvature arc.

Written from the five Boozer equations only (no import of EngineP, EngineHel, CCJets or boozer_direct):

  x = x0(s) + sum_n V_n,  V_n = (X_n, Y_n, Z_n) in the Frenet frame (n, b, t), homogeneous of degree n in
  (u, v) = r (cos th, sin th), q = u^2 + v^2 = 2 psi,
  E1 = Dx.(r x_r) - q beta S,  E2 = Dx.x_th - I S,  E3 = Dx.x_s - G S,  E4 = det(x_u, x_v, x_s) - S,
  E5 = (d_s + iota d_th) beta - G_psi - iota I_psi - p_psi S,
  D = d_s + iota d_th,  S = (G + iota I)/B^2,  B = 1 + u + B2 + B3 + B4 (constant coefficients),
  G = 1 + G2 q + G4 q^2, I = I2 q + I4 q^2, iota = nu + j2 q + j4 q^2, p_psi = pp + pp2 q.

The jet variables here are sigma and the torsion jets tau^(j) (not P, T): kappa = k constant,
sigma' is left free at first order, and the Riccati equation is DERIVED from [E2]_2 below, then imposed.
G2 and G4 are derived from the theta-means of E5 (degrees 0 and 2); beta is s-independent with zero theta-mean
(X28's particular branch).  At each degree n = 2, 3, 4: Z_n from E1_n, X_n from E3_n, Y_n from E4_(n-1) up to
f_n u^n, then f_n from the u^(n-2) v coefficient of ([E2]_(n+1) - d_th [E1]_(n+1)/(n+1))/q, with f_n and f_n'
kept as free symbols until solved.  Rows: c_k (k >= 2) and (n-1) nu c_0 after f_n.

Output: the six rows, rewritten in (x, T_j) with x = P = -nu sigma, T = tau - I2 + nu/k^2, T_j = tau^(j) (j >= 1),
pickled as {name: {exponent tuple: (num, den)}} with the variable list, for comparison and the face checks.
"""
import pickle
import sys
import time
from fractions import Fraction
from pathlib import Path

from flint import Ordering, fmpq, fmpq_mpoly_ctx

M = 12
CONST = 'b20 b11 b02 c30 c21 c12 c03 e40 e31 e22 e13 e04 j2 j4 I2 pp I4 pp2'.split()
NAMES = ['sg', 'sg1', 'F', 'F1'] + [f't{j}' for j in range(M + 1)] + ['k', 'ki', 'n', 'ni', 'u', 'v'] + CONST
ctx = fmpq_mpoly_ctx.get(NAMES, Ordering.lex)
g = dict(zip(NAMES, ctx.gens()))
idx = {nm: i for i, nm in enumerate(NAMES)}
one, zero = ctx.constant(1), ctx.constant(0)
k, ki, n, ni, u, v = (g[s] for s in ('k', 'ki', 'n', 'ni', 'u', 'v'))
q = u * u + v * v
iu, iv = idx['u'], idx['v']
RELS = [k * ki - 1, n * ni - 1]


def red(p):
    for r in RELS:
        p = divmod(p, r)[1]
    return p


# derivation d/ds; sg' is the free symbol sg1 until the Riccati equation is imposed
DT = {f't{j}': g[f't{j+1}'] for j in range(M)}
DT['sg'] = g['sg1']
DT['F'] = g['F1']


def Ds(p):
    dg = p.degrees()
    if dg[idx[f't{M}']] > 0 or dg[idx['sg1']] > 0 or dg[idx['F1']] > 0:
        raise RuntimeError('jet order exhausted')
    out = zero
    for nm, d in DT.items():
        if dg[idx[nm]] > 0:
            out += p.derivative(idx[nm]) * d
    return red(out)


def dth(p):            # d/dtheta, u = r cos th, v = r sin th
    return u * p.derivative(iv) - v * p.derivative(iu)


def coeff(p, i, j):    # coefficient of u^i v^j
    out = {}
    for m, c in p.to_dict().items():
        if m[iu] == i and m[iv] == j:
            mm = list(m)
            mm[iu] = mm[iv] = 0
            out[tuple(mm)] = c
    return ctx.from_dict(out) if out else zero


def homdeg(p):
    ds = {m[iu] + m[iv] for m in p.to_dict()}
    assert len(ds) <= 1, ds
    return ds.pop() if ds else None


def mean_q(p):         # p homogeneous of degree 2: theta-mean = c * q; return c
    return (coeff(p, 2, 0) + coeff(p, 0, 2)) / 2


def inv_dth(p, d):
    """Solve d_th f = p for f homogeneous of degree d (zero theta-mean at even d), exact over Q."""
    import sympy as sp
    A = sp.zeros(d + 1, d + 1)    # column j: d_th(u^(d-j) v^j) in the basis u^(d-i) v^i
    for j in range(d + 1):
        if j > 0:
            A[j - 1, j] += j          # u * d/dv: j u^(d-j+1) v^(j-1)
        if j < d:
            A[j + 1, j] -= d - j      # -v d/du: -(d-j) u^(d-j-1) v^(j+1)
    rhs = [coeff(p, d - i, i) for i in range(d + 1)]
    if d % 2 == 0:
        # replace one (dependent) row by the zero-mean condition: sum over the mean of u^(d-j) v^j
        # mean of u^a v^b over theta (a+b=d even): (a-1)!!(b-1)!!/d!! for a, b even, else 0
        def dfact(m):
            r = 1
            while m > 1:
                r *= m
                m -= 2
            return r
        row = [sp.Rational(dfact(d - j - 1) * dfact(j - 1), dfact(d)) if (j % 2 == 0) else 0 for j in range(d + 1)]
        # check the solvability: the mean of p vanishes
        mp = sum((fmpq(int(sp.Rational(r).p), int(sp.Rational(r).q)) * c for r, c in zip(row, rhs)), zero)
        assert red(mp).is_zero(), 'mean of the E5 right side is not zero'
        A[d, :] = sp.Matrix([row])
        rhs[d] = zero
    Ai = A.inv()
    f = zero
    for j in range(d + 1):
        cj = sum((fmpq(int(Ai[j, i].p), int(Ai[j, i].q)) * rhs[i] for i in range(d + 1)), zero)
        f += cj * u ** (d - j) * v ** j
    f = red(f)
    assert red(dth(f) - p).is_zero()
    return f


def mul_series(a, b, deg):
    return red(sum((a[i] * b[deg - i] for i in a if deg - i in b), zero))


# ---------------------------------------------------------------- profiles, S, beta (E5)
c = {s: g[s] for s in CONST}
Bf = {0: one, 1: u,
      2: c['b20'] * u**2 + c['b11'] * u * v + c['b02'] * v**2,
      3: c['c30'] * u**3 + c['c21'] * u**2 * v + c['c12'] * u * v**2 + c['c03'] * v**3,
      4: c['e40'] * u**4 + c['e31'] * u**3 * v + c['e22'] * u**2 * v**2 + c['e13'] * u * v**3 + c['e04'] * v**4}
NS = 6
B2 = {d: mul_series(Bf, Bf, d) for d in range(NS)}
invB2 = {0: one}
for d in range(1, NS):
    invB2[d] = red(-sum((B2[i] * invB2[d - i] for i in range(1, d + 1) if i in B2), zero))
io = {0: n, 2: c['j2'] * q, 4: c['j4'] * q**2}
I = {2: c['I2'] * q, 4: c['I4'] * q**2}
Ipsi = {0: 2 * c['I2'] * one, 2: 4 * c['I4'] * q}
ppsi = {0: c['pp'] * one, 2: c['pp2'] * q}


def build_S(G2, G4):
    Gs = {0: one, 2: G2 * q, 4: G4 * q**2}
    num = {d: red(Gs.get(d, zero) + mul_series(io, I, d)) for d in range(NS)}
    return Gs, {d: mul_series(num, invB2, d) for d in range(NS)}


# degree 0 mean of E5: G_psi0 + nu I_psi0 + pp S0 = 0, with G_psi = 2 G2 + 4 G4 q
# E5 degree 0: 2 G2 + 2 nu I2 + pp = 0
G2 = red(-(2 * n * c['I2'] + c['pp']) / 2)
_, S0tmp = build_S(G2, zero)
rhs2_noG4 = red(mul_series(io, Ipsi, 2) + mul_series(ppsi, S0tmp, 2))   # S_2 does not involve G4
G4 = red(-mean_q(rhs2_noG4) / 4)                                         # 4 G4 q + mean(rest) = 0
Gs, S = build_S(G2, G4)
GS = {d: mul_series(Gs, S, d) for d in range(NS)}
IS = {d: mul_series(I, S, d) for d in range(NS)}
Gpsi = {0: 2 * G2, 2: 4 * G4 * q}
beta = {0: zero}
for a in range(1, 4):
    rhs = red(Gpsi.get(a, zero) + mul_series(io, Ipsi, a) + mul_series(ppsi, S, a))
    if a - 2 in beta:
        rhs = red(rhs - c['j2'] * q * dth(beta[a - 2]))
    beta[a] = inv_dth(red(rhs * ni), a)
    # verify E5 at degree a with the full iota: sum_i iota_i d_th beta_(a-i) = G_psi + iota I_psi + p_psi S
    full = red(Gpsi.get(a, zero) + mul_series(io, Ipsi, a) + mul_series(ppsi, S, a))
    chk = red(sum((io[i] * dth(beta[a - i]) for i in io if a - i in beta), zero) - full)
    assert chk.is_zero()
# E5 mean at degree 2 holds by construction of G4; check it again
assert red(mean_q(red(Gpsi[2] + mul_series(io, Ipsi, 2) + mul_series(ppsi, S, 2)))).is_zero()
betaS = {d: mul_series(beta, S, d) for d in range(4)}

# ---------------------------------------------------------------- geometry
tau = g['t0']
V = {}
VEC0 = (zero, zero, zero)


def frenet(Vm):        # d/ds of X n + Y b + Z t
    X, Y, Z = Vm
    return (red(Ds(X) - tau * Y + k * Z), red(Ds(Y) + tau * X), red(Ds(Z) - k * X))


def xs(m):
    if m == 0:
        return (zero, zero, one)
    return frenet(V.get(m, VEC0))


def xth(m):
    return tuple(dth(c_) for c_ in V.get(m, VEC0))


def rxr(m):
    return tuple(m * c_ for c_ in V.get(m, VEC0))


def Dx(m):
    out = list(xs(m))
    for i, ci in io.items():
        if m - i >= 1:
            for l, c_ in enumerate(xth(m - i)):
                out[l] += ci * c_
    return tuple(red(c_) for c_ in out)


def dot(a, b):
    return red(sum((x * y for x, y in zip(a, b)), zero))


def E1(m):
    return red(sum((dot(Dx(j), rxr(m - j)) for j in range(m + 1)), zero) - q * betaS.get(m - 2, zero))


def E2(m):
    return red(sum((dot(Dx(j), xth(m - j)) for j in range(m + 1)), zero) - IS.get(m, zero))


def E3(m):
    return red(sum((dot(Dx(j), xs(m - j)) for j in range(m + 1)), zero) - GS.get(m, zero))


def xu(m):
    return tuple(c_.derivative(iu) for c_ in V.get(m + 1, VEC0))


def xv(m):
    return tuple(c_.derivative(iv) for c_ in V.get(m + 1, VEC0))


def det3(a, b, c_):
    return (a[0] * (b[1] * c_[2] - b[2] * c_[1]) - a[1] * (b[0] * c_[2] - b[2] * c_[0])
            + a[2] * (b[0] * c_[1] - b[1] * c_[0]))


def E4(m):
    tot = zero
    for i in range(m + 1):
        for j in range(m + 1 - i):
            l = m - i - j
            tot += det3(xu(i), xv(j), xs(l))
    return red(tot - S.get(m, zero))


def projected(m):      # ([E2]_m - d_th [E1]_m / m) / q, with V_m absent
    p = red(E2(m) - dth(E1(m)) / m)
    quo, rem = divmod(p, q)
    assert rem.is_zero(), f'projected E2_{m} not divisible by q'
    return quo


t0 = time.time()
# first order: V1 = (u/k, k sg u + k v, 0)
V[1] = (ki * u, red(k * g['sg'] * u + k * v), zero)
assert E1(1).is_zero() and E3(1).is_zero() and E4(0).is_zero() and E3(0).is_zero() and E2(1).is_zero()
P2 = projected(2)
ric = red(g['sg1'] + n * (1 + g['sg']**2 + ki**4) + 2 * (tau - c['I2']) * ki**2)
quo, rem = divmod(P2, ric)
rem = red(P2 - quo * ric)
print('P2 =', P2)
print('first order: [E2]_2 projected / q =', quo, '* (Riccati);  remainder zero:', rem.is_zero(), flush=True)
assert rem.is_zero() and homdeg(quo) in (0, None) and quo.degrees()[idx['sg1']] == 0
DT['sg'] = red(-n * (1 + g['sg']**2 + ki**4) - 2 * (tau - c['I2']) * ki**2)
assert projected(2).is_zero()

rows = {}
for m in (2, 3, 4):
    V[m] = (zero, zero, zero)
    Z = red(-E1(m) / m)
    V[m] = (zero, zero, Z)
    X = red(E3(m) * ki / 2)          # E3_m = -2 k X_m + (rest)
    V[m] = (X, zero, Z)
    assert E3(m).is_zero()
    e4 = E4(m - 1)                   # = k ... + (1/k) d_v Y_m + ... ; Y_m enters as (1/k) Y_m,v
    Y = red(-k * e4.integral(iv))
    V[m] = (X, red(Y + g['F'] * u**m), Z)
    assert E1(m).is_zero() and E3(m).is_zero() and E4(m - 1).is_zero()
    R = projected(m + 1)
    c1 = coeff(R, m - 2, 1)
    assert c1.degrees()[idx['F1']] == 0, 'c1 depends on f_n prime'
    lin = c1.derivative(idx['F'])
    assert lin.degrees()[idx['F']] == 0
    expect = red(-n * k * fmpq(m * (m - 1), m + 1))
    print(f'n={m}: response of c1 to f_n:', lin, ' (X28: -nu d n(n-1)/(n+1) =', expect, ')', flush=True)
    c10 = red(c1 - lin * g['F'])
    f = red(c10 * ni * ki * fmpq(m + 1, m * (m - 1)))     # f = -c10/lin
    assert red(lin - expect).is_zero()
    # substitute F = f, F1 = Ds(f)
    fp = Ds(f)
    sub = [g[nm] for nm in NAMES]
    sub[idx['F']] = f
    sub[idx['F1']] = fp
    V[m] = tuple(red(c_.compose(*sub)) for c_ in V[m])
    R = projected(m + 1)
    assert coeff(R, m - 2, 1).is_zero()
    for j in range(2, m):
        rows[f'C{m}' if m == 3 else f'C{m}{j}'] = coeff(R, m - 1 - j, j)
    rows[f'Q{m}'] = red((m - 1) * n * coeff(R, m - 1, 0))
    print(f'level {m+1} rows built ({time.time()-t0:.1f}s):',
          {nm: len(p) for nm, p in rows.items()}, flush=True)

# max tau-jet order used
for nm, p in rows.items():
    used = [j for j in range(M + 1) if p.degrees()[idx[f't{j}']] > 0]
    print(nm, 'tau jets used up to', max(used) if used else None)

# ---------------------------------------------------------------- rewrite in (x, T_j)
OUT = ['L', 'nui', 'k0', 'nu', 'x'] + [f'h{j}' for j in range(M + 1)] + ['u', 'v'] + CONST
octx = fmpq_mpoly_ctx.get(OUT, Ordering.lex)
og = dict(zip(OUT, octx.gens()))
sub = []
for nm in NAMES:
    if nm == 'sg':
        sub.append(-og['x'] * og['nui'])
    elif nm == 't0':
        sub.append(og['h0'] + og['I2'] - og['nu'] * og['L']**2)
    elif nm.startswith('t'):
        sub.append(og['h' + nm[1:]])
    elif nm == 'k':
        sub.append(og['k0'])
    elif nm == 'ki':
        sub.append(og['L'])
    elif nm == 'n':
        sub.append(og['nu'])
    elif nm == 'ni':
        sub.append(og['nui'])
    elif nm in ('sg1', 'F', 'F1'):
        sub.append(octx.constant(0))
    else:
        sub.append(og[nm])
ORELS = [og['L'] * og['k0'] - 1, og['nui'] * og['nu'] - 1]


def ored(p):
    for r in ORELS:
        p = divmod(p, r)[1]
    return p


out = {}
for nm, p in rows.items():
    assert all(p.degrees()[idx[s]] == 0 for s in ('sg1', 'F', 'F1'))
    pp_ = ored(p.compose(*sub, ctx=octx))
    out[nm] = {tuple(int(e) for e in m): (int(cf.p), int(cf.q)) for m, cf in pp_.to_dict().items()}
dest = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('indep_rows.pkl')
with open(dest, 'wb') as fh:
    pickle.dump({'vars': OUT, 'rows': out}, fh)
print('rows written to', dest.name, {nm: len(r) for nm, r in out.items()}, f'({time.time()-t0:.1f}s)')
