"""Solov'ev tokamak (guide Example 2.2) on its symmetry line l = {phi = 0, Z = 0} (x = R):
    psi = (R^2-1)^2 + c R^2 Z^2,  B = (2cRZ, 1/R, -4(R^2-1) - 2cZ^2),  u = R e_phi (u.B = 1, B x u = grad psi),
    P = dp/dpsi = -(8 + 2c), l = D = 0.   On l:  c_1 = B_y - i B_z = 1/x + 4i (x^2 - 1),  a = -4x(x^2-1),
    q = (1/4) Lap_perp psi = (x^2 - 1) + c x^2/2,  P~_0 = -(8+2c)/b^2.
Exact rational power series in X = x - x0: s^ = 0, m_v'' = 0 (m_v = u_c = x), E4 = E6 = 0 to all computed orders, at the
axis crossing x0 = 1 and at generic points."""
from fractions import Fraction as Fr
from flint import fmpq_series, fmpq, ctx as fctx
from plib import *
B, cond, extra = run_engine(6)
NX = 12
fctx.cap = NX
def F(v):
    v = Fr(v); return fmpq(v.numerator, v.denominator)
allok = True
for c_, x0 in ((Fr(2), Fr(1)), (Fr(1, 3), Fr(1)), (Fr(2), Fr(3, 2)), (Fr(5, 4), Fr(2, 3))):
    x = fmpq_series([F(x0), 1])
    one = fmpq_series([1])
    By = x.inv(); Bz = (x * x - one) * (-4)
    b2 = By * By + Bz * Bz; ib2 = b2.inv()
    dBy, dBz = By.derivative(), Bz.derivative()
    k = (dBy * By + dBz * Bz) * ib2
    h = (-dBz * By + dBy * Bz) * ib2
    a = x * (x * x - one) * (-4)
    q = (x * x - one) + x * x * F(c_ / 2)
    P0 = ib2 * F(-(8 + 2 * c_))
    zero = fmpq_series([0])
    K = k - a * P0
    half = fmpq(1, 2)
    sh = h + a.derivative() * half + q * 2 - K * a + (one - a * a) * P0 * half
    Q = (one + a * a).inv()
    da = a.derivative()
    pr = a * da * Q - k                      # Re m_v'/m_v  (l = 0)
    pi = -(da * Q) - h
    # m_v'' = 0  <=>  pi_v' + pi_v^2 = 0
    r1 = pr.derivative() + pr * pr - pi * pi
    r2 = pi.derivative() + pr * pi * 2
    val = {'K0': K, 'Q': Q}
    cur = k
    for i in range(1, B.nk + 1):
        cur = cur.derivative(); val['k%d' % i] = cur
    for nm, f0 in (('h', h), ('a', a), ('q', q)):
        cur = f0
        for i in range(7):
            val['%s%d' % (nm, i)] = cur
            cur = cur.derivative()
    # P~_j = P^(j)(psi)/b^2 = 0 for j >= 1 (P constant);  l_j = 0
    for j in range(7):
        val['P%d' % j] = P0 if j == 0 else zero
        val['l%d' % j] = zero
    def evalpoly(f):
        out = fmpq_series([0])
        for mon, co in f.to_dict().items():
            term = None
            for i, e in enumerate(mon):
                for _ in range(e):
                    term = val[B.names[i]] if term is None else term * val[B.names[i]]
            out = out + (term * co if term is not None else fmpq_series([co]))
        return out
    nz = lambda s, n: all(cf == 0 for cf in (s.coeffs() + [fmpq(0)] * n)[:n])
    res = {'s^': nz(sh, NX - 2), "m_v''": nz(r1, NX - 3) and nz(r2, NX - 3)}
    for nm, E in cond.items():
        E2, e = clearKI(B, E)
        res[nm] = nz(evalpoly(E2), NX - 6)
    ok = all(res.values())
    allok = allok and ok
    print('c = %s, x0 = %s (a(x0) = %s): ' % (c_, x0, a.coeffs()[0] if a.coeffs() else 0) + ', '.join('%s %s' % (kk, 'zero' if vv else 'NON-ZERO') for kk, vv in res.items()))
print("SOLOV'EV:", 'ALL OK' if allok else 'FAILED')
