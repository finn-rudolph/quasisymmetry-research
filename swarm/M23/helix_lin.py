"""Linearisation of the vacuum third-order system (Riccati, Q2, C3, Q3) about a circular helix.

Unknown functions kappa, tau, sigma (g = eta = 1).  At a helix all jets vanish and the conditions are algebraic.
Perturbations ~ exp(lambda*phi): 3 conditions on (dkappa, dtau) after eliminating dsigma with the linearised Riccati
equation.  Prints the three 2x2 minors' gcd in lambda (nontrivial gcd = nearby non-helical local solutions).
"""
import sys, random
from fractions import Fraction as Fr
from flint import fmpq, fmpq_poly
from engine import Engine

E = Engine()
E.setB(); E.first_order()
c2, ode2 = E.level(2)
c3, ode3 = E.level(3)
conds = {'Q2': ode2, 'C3': c3[2], 'Q3': ode3}
ric = E.dtab['s']

def num(p, vals):
    r = p.subs(vals)
    d = r.to_dict()
    assert all(sum(m) == 0 for m in d), 'not numeric'
    return sum(d.values(), fmpq(0))

def Qf(x):
    if isinstance(x, fmpq): return x
    x = Fr(x)
    return fmpq(x.numerator, x.denominator)

def helix_point(kap, sig, nu, free, seed=0):
    """Return dict of all generator values at a helix satisfying Riccati, Q2, C3, Q3 (b20, j2, c30 solved)."""
    kap, sig, nu = Qf(kap), Qf(sig), Qf(nu)
    tau = -nu * (kap * kap * (1 + sig * sig) + 1 / (kap * kap)) / 2
    vals = {'k0': kap, 'L': 1 / kap, 's': sig, 'nu': nu, 'nui': 1 / nu, 't0': tau, 'I2': fmpq(0), 'j4': fmpq(0)}
    for i in range(1, E.kmax + 1): vals['k%d' % i] = fmpq(0)
    for i in range(1, E.tmax + 1): vals['t%d' % i] = fmpq(0)
    for n in ('e40', 'e31', 'e22', 'e13', 'e04'): vals[n] = fmpq(0)
    vals.update({k: Qf(v) for k, v in free.items()})
    # solve Q2 for b20, C3 for j2, Q3 for c30 (each linear in its unknown at the helix point)
    def solve_lin(P, name):
        rest = {k: v for k, v in vals.items() if k != name}
        p = P.subs(rest)
        # p is a polynomial in the one generator `name` (and possibly unresolved ones)
        d = p.to_dict()
        i = E.idx[name]
        c0 = fmpq(0); c1 = fmpq(0)
        for m, c in d.items():
            assert sum(m) == m[i], ('unresolved generators', name)
            if m[i] == 0: c0 += c
            elif m[i] == 1: c1 += c
            else: raise RuntimeError('nonlinear in ' + name)
        assert c1 != 0, 'degenerate ' + name
        return -c0 / c1
    vals['b20'] = fmpq(0); vals['j2'] = fmpq(0); vals['c30'] = fmpq(0)
    vals['b20'] = solve_lin(conds['Q2'], 'b20')
    # C3 and Q3 are jointly linear in (j2, c30)
    def lin2(P):
        base = num(P, vals)
        v1 = dict(vals); v1['j2'] = fmpq(1)
        v2 = dict(vals); v2['c30'] = fmpq(1)
        return base, num(P, v1) - base, num(P, v2) - base
    a0, a1, a2 = lin2(conds['C3'])
    b0, b1, b2 = lin2(conds['Q3'])
    det = a1 * b2 - a2 * b1
    assert det != 0, 'degenerate (j2, c30)'
    vals['j2'] = (-a0 * b2 + a2 * b0) / det
    vals['c30'] = (-a1 * b0 + a0 * b1) / det
    return vals

def grad(P, vals):
    """d/d(kappa_i), d/d(tau_i), d/d(sigma) at the point, with L = 1/k0 handled."""
    gk, gt = [], []
    iL = E.idx['L']
    for i in range(E.kmax + 1):
        d = P.derivative(E.idx['k%d' % i])
        if i == 0:
            d = d - E.g['L'] * E.g['L'] * P.derivative(iL)
        gk.append(num(d, vals))
    for i in range(E.tmax + 1):
        gt.append(num(P.derivative(E.idx['t%d' % i]), vals))
    gs = num(P.derivative(E.idx['s']), vals)
    return gk, gt, gs

def analyse(kap, sig, nu, free):
    vals = helix_point(kap, sig, nu, free)
    for name, P in conds.items():
        assert num(P, vals) == 0, name
    assert num(ric, vals) == 0
    Rk, Rt, Rs = grad(ric, vals)
    rows = []
    lam = fmpq_poly([0, 1])
    for name, P in conds.items():
        gk, gt, gs = grad(P, vals)
        pk = fmpq_poly(gk); pt = fmpq_poly(gt)
        # (lam - Rs) dsig = Rk[0] dkap + Rt[0] dtau   (the Riccati right side has no jets beyond order 0)
        rowk = (lam - Rs) * pk + gs * Rk[0]
        rowt = (lam - Rs) * pt + gs * Rt[0]
        rows.append((name, rowk, rowt))
    minors = []
    for i in range(3):
        for j in range(i + 1, 3):
            minors.append(rows[i][1] * rows[j][2] - rows[i][2] * rows[j][1])
    gcd = minors[0]
    for m in minors[1:]:
        gcd = gcd.gcd(m)
    return vals, rows, minors, gcd

if __name__ == '__main__':
    random.seed(1)
    tests = [(1, 0, 1), (Fr(3, 2), Fr(1, 3), Fr(2, 5)), (2, Fr(-1, 2), Fr(-3, 7)), (Fr(4, 5), Fr(2, 3), Fr(5, 3))]
    for (kap, sig, nu) in tests:
        free = {n: Fr(random.randint(-5, 5), random.randint(1, 4)) for n in ('b11', 'b02', 'c21', 'c12', 'c03')}
        try:
            vals, rows, minors, gcd = analyse(kap, sig, nu, free)
        except AssertionError as ex:
            print('helix', (kap, sig, nu), 'skipped:', ex); continue
        print('helix kappa,sigma,nu =', (kap, sig, nu), 'tau =', vals['t0'], 'free', free)
        print('  b20, j2, c30 =', vals['b20'], vals['j2'], vals['c30'])
        for name, rk, rt in rows:
            print('  row', name, 'deg in lambda (kappa, tau):', rk.degree(), rt.degree())
        print('  minors degrees:', [m.degree() for m in minors])
        print('  gcd of minors:', gcd, ' degree', gcd.degree())
