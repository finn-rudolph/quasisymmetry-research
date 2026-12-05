"""M141 referee: the helical-axis conditions of levels <= 5 checked by direct substitution into the Boozer equations.

The lane's EngineHel (EngineP on kappa = k0, T = T0 constant, P = x, x' = x^2 + C) produces the coordinate map
x = V_1 + ... + V_5 (V_5 = V_5^*), beta_1..3 and the level conditions (c_k, ODE_n), n = 2, 3, 4 (levels 3, 4, 5).
This script uses only that OUTPUT and the derivation d/ds on the class, and assembles the five Boozer equations
itself (written from the definitions; same equations as M23's g0_direct.py, the check behind [e9ddaa30]):

  E1 = Dx.(r x_r) - q beta S,  E2 = Dx.x_theta - I S,  E3 = Dx.x_s - G S,  E4 = det(x_u, x_v, x_s) - S,
  E5 = D beta - G_psi - iota I_psi - p_psi S,   S = (G + iota I)/B^2,  D = d_s + iota d_theta,  q = 2 psi = u^2 + v^2,

x_s in the Frenet frame (n, b, t) of the helix: (X' - tau Y + kap Z, Y' + tau X, Z' - kap X + 1).
Checks (exact over Q, polynomial identities in x, u, v and the level-5 constants e40, e31, e22, e13, e04, j4, pp2,
all other constants random rationals, seed argv[1]):
  E1, E3 vanish through degree 5, E4 through 4, E5 through 3; [E2]_k = 0 for k <= 2;
  [E2]_(n+1) = q (ODE_n/((n-1) nu) u^(n-1) + sum_(k>=2) c_k u^(n-1-k) v^k) for n = 2, 3, 4.
Then, from the DIRECT residual [E2]_5 alone: ODE_4 = 3 nu [E2]_5/q |_(u^3); its x^6 coefficient must be free of the
level-5 constants and equal (10584 k0^2 T0 - 9828 k0^2 I2 - 6588 nu)/(5 nu^3) (the lane's identity, helical_level5.py).
"""
import random
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'lane'))
sys.path.insert(0, str(HERE.parents[1] / 'M23'))
from flint import fmpq_mpoly_ctx, Ordering, fmpq  # noqa: E402
from engine_p import EngineP  # noqa: E402
from engine_hel import EngineHel  # noqa: E402

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
random.seed(seed)
SYM = ['e40', 'e31', 'e22', 'e13', 'e04', 'j4', 'pp2']
SYMGEO = '--sym' in sys.argv           # keep k0, nu, T0, I2 symbolic too (with L = 1/k0, nui = 1/nu)
GEO = ['L', 'k0', 'nui', 'nu', 'T0', 'I2'] if SYMGEO else []


def rnd():
    return fmpq(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 7))


NUMV = {k: rnd() for k in ['k0', 'nu', 'T0', 'I2', 'pp', 'b20', 'b02', 'c30', 'c12', 'j2', 'I4',
                           'g50', 'g41', 'g32', 'g23', 'g14', 'g05']}
NUMV['L'] = 1 / NUMV['k0']
NUMV['nui'] = 1 / NUMV['nu']
for k in GEO:
    del NUMV[k]


class EngineHel5(EngineHel):
    """EngineHel with degree-5 B-forms, numeric constants except SYM."""

    def __init__(self):
        names = ['x', 'u', 'v'] + GEO + SYM
        self.cnames = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'e40', 'e31', 'e22', 'e13', 'e04', 'j2', 'j4',
                       'I2', 'pp', 'I4', 'pp2']
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        gens = dict(zip(names, self.ctx.gens()))
        self.one = self.ctx.from_dict({tuple([0] * len(names)): fmpq(1)})
        self.zero = self.one - self.one
        g = {}
        for k, v in NUMV.items():
            g[k] = self.one * v
        for z in ('b11', 'c21', 'c03'):
            g[z] = self.zero
        g.update(gens)
        self.g = g
        self.idx = {n: i for i, n in enumerate(names)}
        L, k0, nu, nui, x, T0 = g['L'], g['k0'], g['nu'], g['nui'], g['x'], g['T0']
        self.rels = [L * k0 - 1, nui * nu - 1] if SYMGEO else []
        self.eta = fmpq(1)
        self.u, self.v = g['u'], g['v']
        self.q = self.u * self.u + self.v * self.v
        self.C = nu * nu - nu * nu * L ** 4 + 2 * T0 * nu * L * L
        self.C = self.red(self.C)
        self.dtab = {'x': self.red(x * x + self.C)}
        self.a = L
        self.d = k0
        self.sig = -x * nui
        self.b = self.d * self.sig
        self.kap = k0
        self.tau = T0 + g['I2'] - nu * L * L
        self.nu, self.nui = nu, nui
        self.iota = {0: nu, 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}

    def red(self, p):
        for r in self.rels:
            p = divmod(p, r)[1]
        return p

    def Bforms(self):
        g, u, v = self.g, self.u, self.v
        return {1: u,
                2: g['b20'] * u * u + g['b02'] * v * v,
                3: g['c30'] * u ** 3 + g['c12'] * u * v * v,
                4: g['e40'] * u ** 4 + g['e31'] * u ** 3 * v + g['e22'] * u * u * v * v + g['e13'] * u * v ** 3
                + g['e04'] * v ** 4,
                5: g['g50'] * u ** 5 + g['g41'] * u ** 4 * v + g['g32'] * u ** 3 * v * v + g['g23'] * u * u * v ** 3
                + g['g14'] * u * v ** 4 + g['g05'] * v ** 5}


t0 = time.time()
E = EngineHel5()
E.setB(E.Bforms())
E.first_order()
assert E.terminal(2).is_zero()
conds = {n: E.level(n) for n in (2, 3, 4)}
V5 = E.reconstruct(5)
print('seed %d; engine output: %.1fs' % (seed, time.time() - t0), flush=True)
g = E.g
u, v, q = E.u, E.v, E.q
iu, iv, ix = E.idx['u'], E.idx['v'], E.idx['x']
NMAX = 5 if SYMGEO else 6               # --sym: only E2 through degree 5 (memory)


def trunc(p, deg=NMAX):
    d = {m: c for m, c in p.to_dict().items() if m[iu] + m[iv] <= deg}
    return E.ctx.from_dict(d) if d else E.zero


def mul(a, b, deg=NMAX):
    return trunc(E.red(trunc(a, deg) * trunc(b, deg)), deg)


def hom(p, k):
    d = {m: c for m, c in E.red(p).to_dict().items() if m[iu] + m[iv] == k}
    return E.ctx.from_dict(d) if d else E.zero


X = [E.zero] * 3
for Vn in (E.V[1], E.V[2], E.V[3], E.V[4], V5):
    X = [X[i] + Vn[i] for i in range(3)]
beta = E.beta[1] + E.beta[2] + E.beta[3]
Bf = E.Bforms()
Bm = E.one + sum((Bf[k] for k in range(1, 6)), E.zero)
nu, pp, pp2, I2, I4, j2, j4 = g['nu'], g['pp'], g['pp2'], g['I2'], g['I4'], g['j2'], g['j4']
# profiles (M23 engine_p.py docstring: h2 = G2 + nu I2 = -pp/2, (G + iota I)_4 from E5 on the particular branch)
G2 = -pp / 2 - nu * I2
GI4 = j2 * I2 / 2 - (pp / 4) * (fmpq(3, 2) - g['b20'] - g['b02'] - pp / 2) - pp2 / 4
G4 = GI4 - nu * I4 - j2 * I2
Gp = E.one + G2 * q + G4 * q * q
Ip = I2 * q + I4 * q * q
io = nu + j2 * q + j4 * q * q
Gpsi = 2 * G2 + 4 * G4 * q
Ipsi = 2 * I2 + 4 * I4 * q
ppsi = pp + pp2 * q
# 1/B^2 by series inversion
B2 = mul(Bm, Bm)
parts = {0: E.one}
inv = E.one
for k in range(1, NMAX + 1):
    acc = E.zero
    for j in range(1, k + 1):
        acc = acc - hom(B2, j) * parts[k - j]
    parts[k] = acc
    inv = inv + acc
S = mul(Gp + mul(io, Ip), inv)


def ds(p):
    return E.red(p.derivative(ix) * E.dtab['x']) if p.degrees()[ix] > 0 else E.zero


def Tth(p):
    return -v * p.derivative(iu) + u * p.derivative(iv)


def Eul(p):
    return u * p.derivative(iu) + v * p.derivative(iv)


tau, kap = E.tau, E.kap
xs = [ds(X[0]) - tau * X[1] + kap * X[2], ds(X[1]) + tau * X[0], ds(X[2]) - kap * X[0] + 1]
Dx = [xs[i] + mul(io, Tth(X[i])) for i in range(3)]


def dot(a, b):
    return mul(a[0], b[0]) + mul(a[1], b[1]) + mul(a[2], b[2])


E2 = dot(Dx, [Tth(c) for c in X]) - mul(Ip, S)
ok = True
if not SYMGEO:
    E1 = dot(Dx, [Eul(c) for c in X]) - mul(mul(q, beta), S)
    E3 = dot(Dx, xs) - mul(Gp, S)
    xu = [c.derivative(iu) for c in X]
    xv = [c.derivative(iv) for c in X]
    det = mul(xu[0], mul(xv[1], xs[2]) - mul(xv[2], xs[1])) - mul(xu[1], mul(xv[0], xs[2]) - mul(xv[2], xs[0])) \
        + mul(xu[2], mul(xv[0], xs[1]) - mul(xv[1], xs[0]))
    E4 = det - S
    E5 = ds(beta) + mul(io, Tth(beta)) - Gpsi - mul(io, Ipsi) - mul(ppsi, S)
    for name, Ex, dmax in (('E1', E1, 5), ('E3', E3, 5), ('E4', E4, 4), ('E5', E5, 3)):
        z = all(hom(Ex, k).is_zero() for k in range(dmax + 1))
        print('%s vanishes identically in degrees 0..%d: %s' % (name, dmax, z))
        ok &= z
for k in (0, 1, 2):
    z = hom(E2, k).is_zero()
    print('[E2]_%d == 0: %s' % (k, z))
    ok &= z
for n in (2, 3, 4):
    c, ode = conds[n]
    pred = ode * E.nui / (n - 1) * u ** (n - 1)
    for k in range(2, n):
        pred = pred + c[k] * u ** (n - 1 - k) * v ** k
    z = E.red(hom(E2, n + 1) - q * E.red(pred)).is_zero()
    print('[E2]_%d - q (level-%d conditions) == 0: %s' % (n + 1, n + 1, z))
    ok &= z
# ODE_4 from the direct residual alone
E25 = hom(E2, 5)
quo, rem = divmod(E25, q)
assert rem.is_zero(), '[E2]_5 not divisible by q'
ode4 = E.red(3 * nu * E.coeff_uv(quo, 3, 0))
deg = ode4.degrees()[ix]
topd = {}
for m, c in ode4.to_dict().items():
    if m[ix] == deg:
        mm = list(m)
        mm[ix] = 0
        topd[tuple(mm)] = c
top = E.ctx.from_dict(topd)
symdeg = [n for n in SYM if top.degrees()[E.idx[n]] > 0]
k0v, T0v, I2v, nuv, nuiv = g['k0'], g['T0'], g['I2'], g['nu'], g['nui']
pred_top = E.red((10584 * k0v ** 2 * T0v - 9828 * k0v ** 2 * I2v - 6588 * nuv) * nuiv ** 3 / 5)
same = E.red(top - pred_top).is_zero()
print('ODE_4 from [E2]_5: degree %d in x; top coefficient (x^%d) contains level-5 constants: %s; top = %s; '
      'lane formula (10584 k0^2 T0 - 9828 k0^2 I2 - 6588 nu)/(5 nu^3) = %s; equal: %s'
      % (deg, deg, symdeg or 'none', top, pred_top, same))
xc = sorted({m[ix] for m in ode4.to_dict()})
print('x-exponents present in ODE_4:', xc)
ok &= (not symdeg and same)
print('ALL CHECKS HOLD:', ok, ' (%.1fs)' % (time.time() - t0))
