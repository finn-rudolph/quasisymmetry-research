"""Independent exact verification on the class G = 0 with pressure and current, all constants symbolic.

The coordinate map x = x0 + V1 + ... + V5 (V_n homogeneous of degree n in u = r cos theta, v = r sin theta; V5 = V5^*),
beta = beta1 + beta2 + beta3 and the profiles are substituted DIRECTLY into the Boozer equations

  E1 = Dx.(r x_r) - q beta S,   E2 = Dx.x_theta - I S,   E3 = Dx.x_s - G S,   E4 = det(x_u, x_v, x_s) - S,
  E5 = D beta - G_psi - iota I_psi - p_psi S,     S = (G + iota I)/B^2,  D = d_s + iota T_theta,  q = u^2 + v^2 = 2 psi.

Claims checked as polynomial identities over Q (flint):
  E1 = 0 through degree 5, E3 = 0 through degree 5, E4 = 0 through degree 4, E5 = 0 through degree 3  (identically);
  [E2]_2 = 0,  [E2]_(n+1) = q { ODE_n/((n-1) nu) u^(n-1) + sum_(k>=2) c_k u^(n-1-k) v^k }  for n = 2, 3, 4,
where c_k, ODE_n are the engine's level-n conditions.  Hence: the level conditions vanish  <=>  P5 is complete.
Only the recurrence OUTPUT (V_n, beta_n, c_k, ODE_n) and the derivation d/ds on the class are used.

To keep the polynomials small all constants except nu and A are set to random rationals (seed argv[1]) AFTER the
symbolic recurrence; the identities are then exact identities in (u, v, kappa, kappa', nu, A) at those constants.
"""
import time, sys, random
from flint import fmpq
from engine_g0_5 import EngineG05
t0 = time.time()
E = EngineG05()
g = E.g
E.setB(); E.first_order()
conds = {}
for n in (2, 3, 4):
    conds[n] = E.level(n)
V5 = E.reconstruct(5)
print('engine: %.0fs' % (time.time() - t0), flush=True)
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
rv = {n: fmpq(random.randint(-9, 9), random.randint(1, 7)) for n in E.cnames}
SOLVED = len(sys.argv) > 2 and sys.argv[2] == 'solved'
if SOLVED:
    # Theorem 6 constants at the rational point (nu, A, I2) = (3/7, 5/3, 2/5); c21 = c03 random, higher constants random
    from fractions import Fraction as Fr
    nuv, Av, i2 = Fr(3, 7), Fr(5, 3), Fr(2, 5)
    b02 = -(2*Av**2*i2**2*nuv**2 + 2*Av*i2**2 - Av*nuv**2 - 2*i2**2*nuv**2 + 4*i2*nuv - 1)/4
    c12 = (8*Av**3*i2**4*nuv + 6*Av**3*i2**2*nuv**3 - 8*Av**2*i2**3*nuv**2 - 8*Av**2*i2**2*nuv - 3*Av**2*nuv**3 - 8*Av*i2**4*nuv
           - 6*Av*i2**2*nuv**3 + 12*Av*i2*nuv**2 + 2*Av*nuv + 8*i2**3*nuv**2 - 8*i2**2*nuv + 8*i2 + 2*nuv**3)/(16*Av*nuv)
    sv = {'b11': Fr(0), 'b02': b02, 'b20': b02 + Fr(1, 2), 'I2': i2,
          'pp': nuv*(2*Av**2*i2**2*nuv - Av*nuv - 2*i2**2*nuv + 4*i2)/2,
          'j2': -nuv*(2*Av*i2**2 - 1)/4, 'c12': c12, 'c30': c12 + Fr(1, 6),
          'I4': (4*Av**3*i2**4*nuv - 2*Av**2*i2**3*nuv**2 - 4*Av**2*i2**2*nuv - 4*Av*i2**4*nuv - 4*Av*i2**3 + Av*i2*nuv**2
                 + Av*nuv + 2*i2**3*nuv**2 - 4*i2**2*nuv + 6*i2)/8}
    for k, val in sv.items():
        rv[k] = fmpq(val.numerator, val.denominator)
    rv['c21'] = rv['c03']
    NUM = {'nu': fmpq(nuv.numerator, nuv.denominator), 'nui': fmpq(nuv.denominator, nuv.numerator),
           'A': fmpq(Av.numerator, Av.denominator)}
print('constants:', {k: str(v) for k, v in rv.items()})
sub = lambda p: E.red(p.subs(rv))
for n in (1, 2, 3, 4):
    E.V[n] = [sub(c) for c in E.V[n]]
V5 = [sub(c) for c in V5]
for k in (1, 2, 3):
    E.beta[k] = sub(E.beta[k])
conds = {n: ([sub(c) for c in conds[n][0]], sub(conds[n][1])) for n in conds}
E.tau = sub(E.tau)
gsym = dict(g)
g = {k: (sub(val) if k in rv else val) for k, val in gsym.items()}
u, v, q = E.u, E.v, E.q
iu, iv = E.idx['u'], E.idx['v']
NMAX = 6
def trunc(p, deg=NMAX):
    d = {m: c for m, c in p.to_dict().items() if m[iu] + m[iv] <= deg}
    return E.ctx.from_dict(d) if d else E.zero
def mul(a, b, deg=NMAX):
    return trunc(E.red(trunc(a, deg) * trunc(b, deg)), deg)
x = [E.zero, E.zero, E.zero]
for n, Vn in ((1, E.V[1]), (2, E.V[2]), (3, E.V[3]), (4, E.V[4]), (5, V5)):
    for i in range(3):
        x[i] = x[i] + Vn[i]
beta = E.beta[1] + E.beta[2] + E.beta[3]
Bf = E.Bforms()
Bm = E.one + sum((sub(Bf[k]) for k in range(1, 6)), E.zero)
nu, pp, pp2, I2, I4, j2 = g['nu'], g['pp'], g['pp2'], g['I2'], g['I4'], g['j2']
G2 = -pp / 2 - nu * I2
GI4 = j2 * I2 / 2 - (pp / 4) * (fmpq(3, 2) - g['b20'] - g['b02'] - pp / 2) - pp2 / 4
G4 = GI4 - nu * I4 - j2 * I2
Gp = E.one + G2 * q + G4 * q * q
Ip = I2 * q + I4 * q * q
io = nu + j2 * q
Gpsi = 2 * G2 + 4 * G4 * q
Ipsi = 2 * I2 + 4 * I4 * q
ppsi = pp + pp2 * q
# 1/B^2 by direct series inversion
B2 = mul(Bm, Bm)
inv = E.one
parts = {0: E.one}
for k in range(1, NMAX + 1):
    acc = E.zero
    for j in range(1, k + 1):
        acc = acc - E.hom(B2, j) * parts[k - j]
    parts[k] = E.red(acc)
    inv = inv + parts[k]
S = mul(Gp + mul(io, Ip), inv)
ds = E.dphi
T = lambda p: -v * p.derivative(iu) + u * p.derivative(iv)
Eul = lambda p: u * p.derivative(iu) + v * p.derivative(iv)
tau, kap = E.tau, E.kap
xs = [ds(x[0]) - E.red(tau * x[1]) + E.red(kap * x[2]), ds(x[1]) + E.red(tau * x[0]), ds(x[2]) - E.red(kap * x[0]) + 1]
Dx = [xs[i] + mul(io, T(x[i])) for i in range(3)]
dot = lambda a, b: mul(a[0], b[0]) + mul(a[1], b[1]) + mul(a[2], b[2])
E1 = dot(Dx, [Eul(c) for c in x]) - mul(mul(q, beta), S)
E2 = dot(Dx, [T(c) for c in x]) - mul(Ip, S)
E3 = dot(Dx, xs) - mul(Gp, S)
xu = [c.derivative(iu) for c in x]; xv = [c.derivative(iv) for c in x]
det = mul(xu[0], mul(xv[1], xs[2]) - mul(xv[2], xs[1])) - mul(xu[1], mul(xv[0], xs[2]) - mul(xv[2], xs[0])) \
    + mul(xu[2], mul(xv[0], xs[1]) - mul(xv[1], xs[0]))
E4 = det - S
E5 = mul(io, T(beta)) - Gpsi - mul(io, Ipsi) - mul(ppsi, S)
print('residuals built: %.0fs' % (time.time() - t0), flush=True)
ok = True
for name, Ex, dmax in (('E1', E1, 5), ('E3', E3, 5), ('E4', E4, 4), ('E5', E5, 3)):
    z = [E.red(E.hom(Ex, k)).is_zero() for k in range(dmax + 1)]
    print(name, 'vanishes identically in degrees 0..%d:' % dmax, all(z))
    ok = ok and all(z)
for k in (0, 1, 2):
    z = E.red(E.hom(E2, k)).is_zero()
    print('E2 degree', k, 'zero:', z); ok = ok and z
for n in (2, 3, 4):
    c, ode = conds[n]
    pred = E.red(ode * E.nui) / (n - 1) * u ** (n - 1)
    for k in range(2, n):
        pred = pred + c[k] * u ** (n - 1 - k) * v ** k
    diff = E.red(E.hom(E2, n + 1) - q * pred)
    print('[E2]_%d - q*(level-%d conditions) == 0:' % (n + 1, n), diff.is_zero())
    ok = ok and diff.is_zero()
print('ALL IDENTITIES HOLD:', ok, ' time %.0fs' % (time.time() - t0))
if SOLVED:
    print('--- Theorem 6 constants at (nu, A, I2) = (3/7, 5/3, 2/5): E2 by direct substitution')
    for k in range(0, 6):
        val = E.hom(E2, k).subs(NUM)
        print('   [E2]_%d == 0:' % k, val.is_zero())
