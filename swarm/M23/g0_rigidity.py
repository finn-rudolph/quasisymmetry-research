"""Is the class G = 0 isolated among third-order MHS solutions?  Linearised tower at a rational point of a G = 0 orbit.

Unknowns: jets of (dP, dT) up to order M, d(kappa), d(kappa'), d(nu) and the variations of all constants entering
levels 2, 3.  Equations: the linearisations of Q2, C3, Q3 (X28 Theorem B, engine_p.py) about P = T = 0 with the
constants of Theorem 6, and their total derivatives along the base orbit, evaluated at the base point (exact, Q).
Trivial solutions: the tangent to the class (d kappa, d kappa', d nu, d I2 with the constants following) and the gauge
d c21 = d c03: 5 dimensions.  usage: g0_rigidity.py [M]
"""
import sys, time
from fractions import Fraction as Fr
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx, Ordering
from engine_p import EngineP
t0 = time.time()
M = int(sys.argv[1]) if len(sys.argv) > 1 else 10
E = EngineP()
g = E.g
E.setB(); E.first_order()
c2, Q2 = E.level(2)
c3, Q3 = E.level(3)
conds = {'Q2': Q2, 'C3': c3[2], 'Q3': Q3}
q = lambda x: fmpq(Fr(x).numerator, Fr(x).denominator)
# base data
nu, I2, k0v, k1v = Fr(3, 7), Fr(2, 5), Fr(5, 4), Fr(1, 3)
A = (k1v**2 + nu**2 * k0v**2 + nu**2 / k0v**2) / (2 * nu**2)
b02 = -(2*A**2*I2**2*nu**2 + 2*A*I2**2 - A*nu**2 - 2*I2**2*nu**2 + 4*I2*nu - 1)/4
c12 = (8*A**3*I2**4*nu + 6*A**3*I2**2*nu**3 - 8*A**2*I2**3*nu**2 - 8*A**2*I2**2*nu - 3*A**2*nu**3 - 8*A*I2**4*nu
       - 6*A*I2**2*nu**3 + 12*A*I2*nu**2 + 2*A*nu + 8*I2**3*nu**2 - 8*I2**2*nu + 8*I2 + 2*nu**3)/(16*A*nu)
consts = {'b11': Fr(0), 'b02': b02, 'b20': b02 + Fr(1, 2), 'I2': I2, 'pp': nu*(2*A**2*I2**2*nu - A*nu - 2*I2**2*nu + 4*I2)/2,
          'j2': -nu*(2*A*I2**2 - 1)/4, 'c12': c12, 'c30': c12 + Fr(1, 6), 'c21': Fr(0), 'c03': Fr(0),
          'I4': (4*A**3*I2**4*nu - 2*A**2*I2**3*nu**2 - 4*A**2*I2**2*nu - 4*A*I2**4*nu - 4*A*I2**3 + A*I2*nu**2 + A*nu
                 + 2*I2**3*nu**2 - 4*I2**2*nu + 6*I2)/8}
print('base point: nu = %s, I2 = %s, kappa = %s, kappa\' = %s, A = %s' % (nu, I2, k0v, k1v, A))
# small ring on the orbit: Q[k1, L, k0] / (k1^2 + nu^2 k0^2 + nu^2 L^2 - 2 nu^2 A, L k0 - 1)
ctx0 = fmpq_mpoly_ctx.get(['k1', 'L', 'k0'], Ordering.lex)
K1, L0, K0 = ctx0.gens()
relE = K1 * K1 + q(nu**2) * K0 * K0 + q(nu**2) * L0 * L0 - q(2 * nu**2 * A)
relL = L0 * K0 - 1
def red0(p):
    while True:
        p0 = p
        p = divmod(p, relE)[1]; p = divmod(p, relL)[1]
        if p == p0: return p
dK1 = red0(-q(nu**2) * K0 + q(nu**2) * L0 ** 3)
def D0(p):
    return red0(p.derivative(2) * K1 + p.derivative(0) * dK1 + p.derivative(1) * (-L0 * L0 * K1))
zero0 = ctx0.from_dict({})
# substitution of the base family into derivatives of the conditions
vals = {('P%d' % i): fmpq(0) for i in range(E.kmax + 1)}
vals.update({('T%d' % i): fmpq(0) for i in range(E.kmax + 1)})
vals.update({k: q(v) for k, v in consts.items()})
vals.update({'nu': q(nu), 'nui': q(1 / nu)})
for n in ('e40', 'e31', 'e22', 'e13', 'e04', 'j4', 'pp2'):
    vals[n] = fmpq(0)
def to0(p):
    p = p.subs(vals)
    d = {}
    for m, c in p.to_dict().items():
        key = (int(m[E.idx['k1']]), int(m[E.idx['L']]), int(m[E.idx['k0']]))
        assert sum(m) == sum(key), 'unexpected generator left'
        d[key] = d.get(key, fmpq(0)) + c
    return red0(ctx0.from_dict(d)) if d else zero0
def dvar(F, name):
    d = F.derivative(E.idx[name])
    if name == 'k0': d = d - g['L'] ** 2 * F.derivative(E.idx['L'])
    if name == 'nu': d = d - g['nui'] ** 2 * F.derivative(E.idx['nui'])
    return d
CONSTS = ['nu', 'I2', 'pp', 'I4', 'b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'j2']
lin = {}
for nm, F in conds.items():
    assert to0(F).is_zero(), nm + ' does not vanish on the base family'
    form = {}
    for i in range(E.kmax + 1):
        for fam in ('P', 'T'):
            cf = to0(dvar(F, '%s%d' % (fam, i)))
            if not cf.is_zero(): form[(fam, i)] = cf
    for name in ['k0', 'k1'] + CONSTS:
        cf = to0(dvar(F, name))
        if not cf.is_zero(): form[(name, 0)] = cf
    lin[nm] = form
    print(nm, 'linearised: max dP order', max([i for (f, i) in form if f == 'P'], default=-1),
          'max dT order', max([i for (f, i) in form if f == 'T'], default=-1), flush=True)
# linearised (K): d kappa'' in terms of the unknowns, at P = T = 0
pin = {('k0', 0): red0(-q(nu**2) - 3 * q(nu**2) * L0 ** 4), ('P', 0): 2 * K1, ('P', 1): K0, ('T', 0): red0(-2 * q(nu) * L0),
       ('nu', 0): red0(-2 * q(nu) * K0 + 2 * q(nu) * L0 ** 3)}
def Dform(form):
    out = {}
    def add(key, cf):
        if cf.is_zero(): return
        out[key] = red0(out.get(key, zero0) + cf)
    for (fam, i), a in form.items():
        add((fam, i), D0(a))
        if fam in ('P', 'T'):
            add((fam, i + 1), a)
        elif fam == 'k0':
            add(('k1', 0), a)
        elif fam == 'k1':
            for key, cf in pin.items():
                add(key, red0(a * cf))
    return {k: v for k, v in out.items() if not v.is_zero()}
def order(form):
    return max([i for (f, i) in form if f in ('P', 'T')], default=0)
eqs = []
for nm, form in lin.items():
    f = form
    while order(f) <= M:
        eqs.append((nm, f)); f = Dform(f)
unk = [('P', i) for i in range(M + 1)] + [('T', i) for i in range(M + 1)] + [('k0', 0), ('k1', 0)] + [(c, 0) for c in CONSTS]
col = {k: j for j, k in enumerate(unk)}
pt = {'k1': q(k1v), 'L': q(1 / k0v), 'k0': q(k0v)}
def num(p):
    d = p.subs(pt).to_dict()
    return sum(d.values(), fmpq(0))
rows = []
for nm, f in eqs:
    r = [fmpq(0)] * len(unk)
    for k, cf in f.items():
        r[col[k]] = num(cf)
    rows.append(r)
Mx = fmpq_mat(rows)
rk = Mx.rank()
print('M = %d: %d equations (%s), %d unknowns, rank %d, nullity %d   (trivial: 5)  t=%.0fs' % (
    M, len(rows), {nm: sum(1 for e in eqs if e[0] == nm) for nm in lin}, len(unk), rk, len(unk) - rk, time.time() - t0))
# ---- structure of the kernel
jP = [col[('P', i)] for i in range(M + 1)] + [col[('T', i)] for i in range(M + 1)]
others = [j for j in range(len(unk)) if j not in jP]
sub = fmpq_mat([[r[j] for j in others] for r in rows])
print('with dP = dT = 0: nullity', len(others) - sub.rank(), '(the class and the gauge)')
# kernel vector with (dP, dT) != 0: solve with dP_0 = 1 imposed if possible, else dT_0 = 1
import itertools
def solve_with(fix):
    A_ = [list(r) for r in rows]; b_ = [fmpq(0)] * len(rows)
    for (j, v) in fix:
        r = [fmpq(0)] * len(unk); r[j] = fmpq(1); A_.append(r); b_.append(fmpq(v))
    Am = fmpq_mat(A_); bm = fmpq_mat([[x] for x in b_])
    aug = fmpq_mat([A_[i] + [b_[i]] for i in range(len(A_))])
    return Am.rank(), aug.rank()
for label, fix in (('dP0 = 1', [(col[('P', 0)], 1)]), ('dT0 = 1', [(col[('T', 0)], 1)]),
                   ('dP0 = 1, dT0 = 0', [(col[('P', 0)], 1), (col[('T', 0)], 0)]),
                   ('dP0 = 0, dT0 = 1', [(col[('P', 0)], 0), (col[('T', 0)], 1)]),
                   ('dP0 = dT0 = 0, dP1 = 1', [(col[('P', 0)], 0), (col[('T', 0)], 0), (col[('P', 1)], 1)])):
    r1, r2 = solve_with(fix)
    print('   kernel vector with %s exists:' % label, r1 == r2)
jT = col[('T', M)]
print('column of dT_%d identically zero (unconstrained top jet):' % M, all(r[jT] == 0 for r in rows))
keep = [j for j in range(len(unk)) if j != jT]
sub2 = fmpq_mat([[r[j] for j in keep] for r in rows])
print('nullity without dT_%d: %d  => solution space of the linearised system = class + gauge iff this is 5' % (M, len(keep) - sub2.rank()))
