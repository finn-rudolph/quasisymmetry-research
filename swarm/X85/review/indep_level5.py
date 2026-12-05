"""X85 referee: the response of the level-5 rows to the seven new constants, for VARIABLE curvature, derived
independently from E1-E5 (no lane code imported).

Ring: kappa-jets k0..k_M, 1/kappa (ki), sigma, tau-jets, nu, 1/nu, u, v, the lower constants and the new ones.
Derivation: kappa_j' = kappa_(j+1), ki' = -k1 ki^2, Riccati sigma' = -nu(1 + sigma^2 + ki^4) - 2 (tau - I2) ki^2.
All profile objects (1/B^2, S, G4, beta_3) are computed in full with the lower constants symbolic, and their part
linear in the new constants is taken.  V_4's variation solves the linearised E1_4, E3_4, E4_3 (with a free f u^4);
the variation of P_5 = ([E2]_5 - d_th [E1]_5 / 5)/q is the difference E(V_1 + dV_4; full sources) - E(V_1; sources
at zero new constants), which isolates the terms linear in the new constants (V_2, V_3 cannot pair with dV_4 below
degree 6, and the sources' new-constant parts are kept exactly).
Then compare with the lane's normalised rows M1, M2, M3 (level5_structure.md).
"""
import time

import sympy as sp
from flint import Ordering, fmpq, fmpq_mpoly_ctx

M = 6
LOW = 'b20 b11 b02 c30 c21 c12 c03 j2 I2 pp I4'.split()
NEW = 'e40 e31 e22 e13 e04 j4 pp2'.split()
NAMES = [f'k{j}' for j in range(M + 1)] + ['ki', 'sg'] + [f't{j}' for j in range(M + 1)] + \
    ['n', 'ni', 'F', 'F1', 'u', 'v'] + LOW + NEW
ctx = fmpq_mpoly_ctx.get(NAMES, Ordering.lex)
g = dict(zip(NAMES, ctx.gens()))
idx = {nm: i for i, nm in enumerate(NAMES)}
zero, one = ctx.constant(0), ctx.constant(1)
u, v, n, ni, ki, sg = (g[s] for s in ('u', 'v', 'n', 'ni', 'ki', 'sg'))
kap = g['k0']
tau = g['t0']
q = u * u + v * v
iu, iv = idx['u'], idx['v']
RELS = [kap * ki - 1, n * ni - 1]


def red(p):
    for r in RELS:
        p = divmod(p, r)[1]
    return p


DT = {f'k{j}': g[f'k{j+1}'] for j in range(M)}
DT.update({f't{j}': g[f't{j+1}'] for j in range(M)})
DT['ki'] = red(-g['k1'] * ki**2)
DT['sg'] = red(-n * (1 + sg**2 + ki**4) - 2 * (tau - g['I2']) * ki**2)
DT['F'] = g['F1']


def Ds(p):
    if p.is_zero():
        return zero
    dg = p.degrees()
    assert dg[idx[f'k{M}']] <= 0 and dg[idx[f't{M}']] <= 0 and dg[idx['F1']] <= 0
    return red(sum((p.derivative(idx[nm]) * d for nm, d in DT.items() if dg[idx[nm]] > 0), zero))


def dth(p):
    return u * p.derivative(iv) - v * p.derivative(iu)


def coeff(p, i, j):
    out = {}
    for m, c in p.to_dict().items():
        if m[iu] == i and m[iv] == j:
            mm = list(m)
            mm[iu] = mm[iv] = 0
            out[tuple(mm)] = c
    return ctx.from_dict(out) if out else zero


def newpart(p):
    """terms of degree exactly one in the new constants"""
    return ctx.from_dict({m: c for m, c in p.to_dict().items() if sum(m[idx[s]] for s in NEW) == 1}) \
        if not p.is_zero() else p


def lowpart(p):
    return ctx.from_dict({m: c for m, c in p.to_dict().items() if sum(m[idx[s]] for s in NEW) == 0}) \
        if not p.is_zero() else p


def ser(a, b, d):
    return red(sum((a[i] * b[d - i] for i in a if d - i in b), zero))


c = {s: g[s] for s in LOW + NEW}
Bf = {0: one, 1: u, 2: c['b20'] * u**2 + c['b11'] * u * v + c['b02'] * v**2,
      3: c['c30'] * u**3 + c['c21'] * u**2 * v + c['c12'] * u * v**2 + c['c03'] * v**3,
      4: c['e40'] * u**4 + c['e31'] * u**3 * v + c['e22'] * u**2 * v**2 + c['e13'] * u * v**3 + c['e04'] * v**4}
B2 = {d: ser(Bf, Bf, d) for d in range(6)}
iB2 = {0: one}
for d in range(1, 6):
    iB2[d] = red(-sum((B2[i] * iB2[d - i] for i in range(1, d + 1)), zero))
io = {0: n, 2: c['j2'] * q, 4: c['j4'] * q**2}
I = {2: c['I2'] * q, 4: c['I4'] * q**2}
Ipsi = {0: 2 * c['I2'] * one, 2: 4 * c['I4'] * q}
ppsi = {0: c['pp'] * one, 2: c['pp2'] * q}
G2 = red(-(2 * n * c['I2'] + c['pp']) / 2)


def mkS(G4):
    Gs = {0: one, 2: G2 * q, 4: G4 * q**2}
    num = {d: red(Gs.get(d, zero) + ser(io, I, d)) for d in range(6)}
    return Gs, {d: ser(num, iB2, d) for d in range(6)}


_, S0 = mkS(zero)
r2 = red(ser(io, Ipsi, 2) + ser(ppsi, S0, 2))
G4 = red(-(coeff(r2, 2, 0) + coeff(r2, 0, 2)) / 2 / 4)
Gs, S = mkS(G4)
GS = {d: ser(Gs, S, d) for d in range(6)}
IS = {d: ser(I, S, d) for d in range(6)}
print('dG4 =', newpart(G4), ';  dS_d for d<=3 zero:', all(newpart(S[d]).is_zero() for d in range(4)),
      '; dIS_5 zero:', newpart(IS[5]).is_zero())
# beta_1..3 in full (zero theta-mean), as in indep_rows.py, then the new-constant part of beta_3


def inv_dth(p, d):
    A = sp.zeros(d + 1, d + 1)
    for j in range(d + 1):
        if j > 0:
            A[j - 1, j] += j
        if j < d:
            A[j + 1, j] -= d - j
    rhs = [coeff(p, d - i, i) for i in range(d + 1)]
    if d == 2:
        assert red(rhs[0] + rhs[2]).is_zero()
        A[2, :] = sp.Matrix([[1, 0, 1]])
        rhs[2] = zero
    Ai = A.inv()
    f = zero
    for j in range(d + 1):
        f += sum((fmpq(int(Ai[j, i].p), int(Ai[j, i].q)) * rhs[i] for i in range(d + 1)), zero) * u**(d - j) * v**j
    f = red(f)
    assert red(dth(f) - p).is_zero()
    return f


Gpsi = {0: 2 * G2, 2: 4 * G4 * q}
beta = {0: zero}
for a in range(1, 4):
    rhs = red(Gpsi.get(a, zero) + ser(io, Ipsi, a) + ser(ppsi, S, a))
    rhs = red(rhs - c['j2'] * q * dth(beta[a - 2])) if a >= 2 else rhs
    beta[a] = inv_dth(red(rhs * ni), a)
betaS = {d: ser(beta, S, d) for d in range(4)}
print('d beta_3 =', newpart(beta[3]), '; d beta_1, d beta_2 zero:',
      newpart(beta[1]).is_zero() and newpart(beta[2]).is_zero())

V0 = (zero, zero, zero)


class Field:
    def __init__(self, V, full_sources):
        self.V = V
        self.full = full_sources

    def src(self, tab, d):
        p = tab.get(d, zero)
        return p if self.full else lowpart(p)

    def xs(self, m):
        if m == 0:
            return (zero, zero, one)
        X, Y, Z = self.V.get(m, V0)
        return (red(Ds(X) - tau * Y + kap * Z), red(Ds(Y) + tau * X), red(Ds(Z) - kap * X))

    def xth(self, m):
        return tuple(dth(z) for z in self.V.get(m, V0))

    def Dx(self, m):
        out = list(self.xs(m))
        for i, ci in io.items():
            if m - i >= 1:
                for l, z in enumerate(self.xth(m - i)):
                    out[l] += ci * z
        return tuple(red(z) for z in out)

    def E1(self, m):
        s = sum((sum((a * b for a, b in zip(self.Dx(j), tuple((m - j) * z for z in self.V.get(m - j, V0)))), zero)
                 for j in range(m + 1)), zero)
        return red(s - q * self.src(betaS, m - 2))

    def E2(self, m):
        s = sum((sum((a * b for a, b in zip(self.Dx(j), self.xth(m - j))), zero) for j in range(m + 1)), zero)
        return red(s - self.src(IS, m))

    def E3(self, m):
        s = sum((sum((a * b for a, b in zip(self.Dx(j), self.xs(m - j))), zero) for j in range(m + 1)), zero)
        return red(s - self.src(GS, m))

    def E4(self, m):
        def det3(a, b, cc):
            return (a[0] * (b[1] * cc[2] - b[2] * cc[1]) - a[1] * (b[0] * cc[2] - b[2] * cc[0])
                    + a[2] * (b[0] * cc[1] - b[1] * cc[0]))
        tot = zero
        for i in range(m + 1):
            for j in range(m + 1 - i):
                xu = tuple(z.derivative(iu) for z in self.V.get(i + 1, V0))
                xv = tuple(z.derivative(iv) for z in self.V.get(j + 1, V0))
                tot += det3(xu, xv, self.xs(m - i - j))
        return red(tot - self.src(S, m))


t0 = time.time()
V1 = (ki * u, red(kap * sg * u + kap * v), zero)
base = Field({1: V1}, False)
assert base.E1(1).is_zero() and base.E3(1).is_zero() and base.E4(0).is_zero()


def delta(F_, name, m):
    return red(getattr(F_, name)(m) - getattr(base, name)(m))


# linearised degree-4 solve: dZ4 from dE1_4, dX4 from dE3_4, dY4 from dE4_3
W = Field({1: V1, 4: V0}, True)
dZ = red(-delta(W, 'E1', 4) / 4)
W.V[4] = (zero, zero, dZ)
dX = red(delta(W, 'E3', 4) * ki / 2)
W.V[4] = (dX, zero, dZ)
assert delta(W, 'E3', 4).is_zero()
dY = red(-kap * delta(W, 'E4', 3).integral(iv))
W.V[4] = (dX, red(dY + g['F'] * u**4), dZ)
assert delta(W, 'E1', 4).is_zero() and delta(W, 'E3', 4).is_zero() and delta(W, 'E4', 3).is_zero()
print('dZ4 =', dZ, ';  dX4 =', dX)
P5 = red(delta(W, 'E2', 5) - dth(delta(W, 'E1', 5)) / 5)
R, rem = divmod(P5, q)
assert red(rem).is_zero()
cs = [coeff(R, 3 - j, j) for j in range(4)]
print('f, f\' appear in c0..c3:', [(not z.is_zero() and z.degrees()[idx['F']] > 0, not z.is_zero() and z.degrees()[idx['F1']] > 0) for z in cs])
assert cs[1].degrees()[idx['F1']] <= 0
lin = cs[1].derivative(idx['F'])
assert red(lin + n * kap * fmpq(12, 5)).is_zero()
f = red((cs[1] - lin * g['F']) * ni * ki * fmpq(5, 12))
sub = [g[nm] for nm in NAMES]
sub[idx['F']] = f
sub[idx['F1']] = Ds(f)
csf = [red(z.compose(*sub)) for z in cs]
assert csf[1].is_zero()
dC42, dC43, dQ4 = csf[2], csf[3], red(3 * n * csf[0])
for nm_, p in (('dC42', dC42), ('dC43', dC43), ('dQ4', dQ4)):
    assert newpart(p) == p and p.degrees()[idx['j4']] <= 0
    assert all(p.degrees()[idx[s]] <= 0 for s in LOW if s not in ('I2',)), nm_
print('the three variations are linear in the new constants, free of j4; built in %.1fs' % (time.time() - t0))
# X28's form of the ODE with f = 0: 3 nu c0 + c1' - 2 P c1, P = k'/k - nu sigma
P = red(g['k1'] * ki - n * sg)
x28 = red(3 * n * cs[0].compose(*[g[nm] if nm not in ('F', 'F1') else zero for nm in NAMES])
          + Ds(cs[1].compose(*[g[nm] if nm not in ('F', 'F1') else zero for nm in NAMES]))
          - 2 * P * cs[1].compose(*[g[nm] if nm not in ('F', 'F1') else zero for nm in NAMES]))
print('X28 ODE form (f=0) equals the after-f form 3 nu c0:', red(x28 - dQ4).is_zero())

# the lane's normalised rows
h = ki**2
U = red(-n * sg)                      # u = P - k'/k = -nu sigma
T = red(tau - g['I2'] + n * ki**2)
vv = red(U**2 + n**2 * h**2)
r_, e_, d_ = g['pp2'], g['e22'], g['e13']
a_ = g['e40'] - e_ / 4 + r_ / 8
b_ = g['e31'] - 2 * d_ / 3
c_ = 8 * e_ - 12 * g['e04'] + r_
M1 = red(24 * n**2 * a_ + 18 * n * U * b_ + vv * c_ - 2 * h * r_)
M2 = red(3 * n**2 * b_ + fmpq(2, 3) * n * U * c_ + 5 * vv * d_)
La = red(12 * (8 * n * h * T - n**2 - 2 * vv))
Lb = red(18 * ni * (Ds(vv) / 2 - U * vv))
M3 = red(La * a_ + Lb * b_ - 15 * n**2 * e_ - (fmpq(15, 2) * n**2 + 6 * h) * r_)
chk = [red(5 * n * kap**2 * 0 + 5 * n * h * dC42 - M1), red(5 * n * h * dC43 - M2), red(5 * h * dQ4 - M3)]
# (5 nu/k^2) dC42 = M1 etc.
print('M1 = (5 nu/k^2) dC42:', chk[0].is_zero())
print('M2 = (5 nu/k^2) dC43:', chk[1].is_zero())
print('M3 = (5/k^2) dQ4    :', chk[2].is_zero())
print('L_a = 12(4 Du - 8u^2 - 5nu^2 + 2v):', red(La - 12 * (4 * Ds(U) - 8 * U**2 - 5 * n**2 + 2 * vv)).is_zero())
assert all(z.is_zero() for z in chk)
print('ALL LEVEL-5 MATRIX CHECKS PASSED (%.1fs)' % (time.time() - t0))
