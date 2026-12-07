"""M151 check (group 4, Result D, converse direction at the instances): do the local solutions of JSL's corrected
second-order system near the instances' jets all come from level 3?
 (a) The compatibility condition of JSL's system (jsl_vs_c3.py, M3[4,3] corrected) has kappa^(6) as its leading
     derivative at the instance: change only the Taylor coefficient kappa_6 (resp. kappa_7) of a level-3 solution;
     the first nonzero residual must appear at order 3 (resp. 4), and the order-3 residual must be affine in kappa_6
     with nonzero slope.
 (b) The constants (b20, b11, b02) reach every nearby 5-jet: the Jacobian of (kappa''', kappa'''', kappa^(5)) at s = 0
     with respect to (b20, b11, b02) is invertible at the instance (exact, sympy).
Then near the instance's jet, formal solutions of JSL's condition (fixed sigma0, tau) are fixed by kappa, ..., kappa^(5),
and the level-3 solution with the same 5-jet exists by (b) and satisfies JSL by Result D; so the two families coincide
there (one-sided at each further instance, of course)."""
import sys
from fractions import Fraction as Fr
import sympy as sp
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M151/checks')
import jsl_vs_c3 as JV
from jsl_derive_data import DATA

JV.FIX = True
JV.DIAG = True
for inst, data in enumerate(DATA):
    out = {}
    for name, kick in (('kappa_6 + 1/10', (6, Fr(1, 10))), ('kappa_6 + 2/10', (6, Fr(2, 10))), ('kappa_7 + 1/10', (7, Fr(1, 10)))):
        JV.run(**data, kick=kick)
        res = list(JV.LASTRES)
        first = next((i for i, x in enumerate(res) if x != 0), None)
        out[name] = res
        print('instance %d, %-15s first nonzero residual at order %s' % (inst, name, first))
    r1, r2 = out['kappa_6 + 1/10'][3], out['kappa_6 + 2/10'][3]
    print('instance %d, order-3 residual affine in kappa_6 with slope != 0: %s' % (inst, r2 == 2 * r1 and r1 != 0))

    # (b) Jacobian of (kappa''', kappa'''', kappa^(5)) at s = 0 in (b20, b11, b02)
    nu = sp.Rational(data['nu'].numerator, data['nu'].denominator)
    k, k1, k2, k3, sg, ta, t1, t2, t3 = sp.symbols('k k1 k2 k3 sg ta t1 t2 t3')
    b = sp.symbols('b20 b11 b02')
    sig1 = -nu * (1 + sg**2 + 1 / k**4) - 2 * ta / k**2
    def dd(e):
        return (sp.diff(e, k) * k1 + sp.diff(e, k1) * k2 + sp.diff(e, k2) * k3 + sp.diff(e, sg) * sig1
                + sp.diff(e, ta) * t1 + sp.diff(e, t1) * t2 + sp.diff(e, t2) * t3)
    w = k1 / k; P = w - nu * sg; T = ta + nu / k**2
    P1 = dd(P); T1 = dd(T); P2 = dd(P1); T2 = dd(T1)
    f = sp.Rational; a2 = 1 / k**2; a4 = a2**2; KK2 = k**2
    Th = (P**2 + T**2) / 2; Th1 = P * P1 + T * T1; Th2 = P * P2 + P1**2 + T * T2 + T1**2
    Q2 = (f(8, 3) * Th2 + f(4, 3) * w * (Th1 + 2 * P * Th) - f(20, 3) * P * Th1 - f(8, 3) * P * P * Th
          + (f(16, 3) * nu**2 * a4 + f(4, 3) * nu**2 - 8 * nu * a2 * T) * Th + f(4, 3) * nu * a2 * (P1 * T - P * T1) - 4 * nu * T
          + f(2, 3) * KK2 * (P1 - 2 * P * P + w * P + w * w) - f(1, 3) * nu**2 * KK2 + f(2, 3) * nu**2 * a2
          + b[0] * (-f(4, 3) * nu**2 * a2 + f(2, 3) * nu**2 * KK2 - f(4, 3) * KK2 * (w - P)**2 + f(16, 3) * nu * T)
          + b[2] * (f(2, 3) * nu**2 * a2 - f(4, 3) * nu**2 * KK2 + f(2, 3) * KK2 * (w - P)**2 - f(8, 3) * nu * T)
          + b[1] * (-4 * nu * a2 * P - 4 * (w - P) * T - 2 * nu * KK2 * (w - P)))
    num = sp.expand(sp.numer(sp.together(sp.expand(Q2))))
    c3 = num.coeff(k3, 1); R = -(sp.expand(num - c3 * k3)) / c3          # kappa''' on level 3
    tp = list(data['tau_poly']) + [Fr(0)] * 4
    pt = {k: data['kap0'], k1: data['kap1'], k2: data['kap2'], sg: data['sig0'], ta: tp[0], t1: tp[1], t2: 2 * tp[2], t3: 6 * tp[3]}
    pt = {x: sp.Rational(v.numerator, v.denominator) for x, v in pt.items()}
    # V = d/ds on jets along level 3 (tau a polynomial of degree <= 3, so tau'''' = 0)
    def V(e):
        return (sp.diff(e, k) * k1 + sp.diff(e, k1) * k2 + sp.diff(e, k2) * R + sp.diff(e, sg) * sig1
                + sp.diff(e, ta) * t1 + sp.diff(e, t1) * t2 + sp.diff(e, t2) * t3)
    J1 = R; J2 = V(R); J3 = V(J2)
    bpt = {b[0]: sp.Rational(data['b20'].numerator, data['b20'].denominator),
           b[1]: sp.Rational(data['b11'].numerator, data['b11'].denominator),
           b[2]: sp.Rational(data['b02'].numerator, data['b02'].denominator)}
    Jac = sp.Matrix([[sp.diff(Ji, bj).subs(pt).subs(bpt) for bj in b] for Ji in (J1, J2, J3)])
    Jac = Jac.applyfunc(sp.nsimplify)
    print('instance %d, det d(kappa\'\'\', kappa\'\'\'\', kappa^(5))/d(b20, b11, b02) at s = 0:' % inst, sp.nsimplify(Jac.det()),
          '(nonzero: %s)' % (Jac.det() != 0))
    # consistency with the series: kappa''' etc. at the instance equal 6 kappa_3, 24 kappa_4, 120 kappa_5
    kc, _, _ = JV.run(**data, return_series=True)
    vals = [sp.nsimplify(Ji.subs(pt).subs(bpt)) for Ji in (J1, J2, J3)]
    print('instance %d, jets agree with the series:' % inst,
          [v == sp.Rational(c.numerator, c.denominator) * f_ for v, c, f_ in zip(vals, kc[3:6], (6, 24, 120))])
