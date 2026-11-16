"""Independent check of the G = 0 class with the original engine (kappa, tau, sigma jets):
kappa^2 = A + B cos(2 nu s), A^2 - B^2 = 1, tau = -nu/kappa^2, sigma = kappa'/(nu kappa);  b2 = u^2/2.
Evaluates Riccati, Q2, and (C3, Q3) residual structure at several points with 40-digit arithmetic."""
import sympy as sp, mpmath as mp
from engine import Engine
mp.mp.dps = 40
E = Engine()
E.setB(); E.first_order()
c2, Q2 = E.level(2)
c3, Q3 = E.level(3)
s = sp.symbols('s')
nu = sp.Rational(3, 7); B = sp.Rational(4, 3); A = sp.sqrt(1 + B ** 2)
kap = sp.sqrt(A + B * sp.cos(2 * nu * s)); tau = -nu / kap ** 2; sig = sp.diff(kap, s) / (nu * kap)
ric = sp.diff(sig, s) + nu * (1 + sig ** 2 + kap ** -4) + 2 * tau / kap ** 2
kd = [kap]; td = [tau]
for i in range(7):
    kd.append(sp.diff(kd[-1], s)); td.append(sp.diff(td[-1], s))
def evalpoly(P, s0, consts):
    vals = {'L': 1 / kap, 'nui': 1 / nu, 's': sig, 'nu': nu, 'I2': 0, 'j4': 0}
    for i in range(7):
        vals['k%d' % i] = kd[i]; vals['t%d' % i] = td[i]
    vals.update(consts)
    num = {k: mp.mpf(sp.N(sp.sympify(v).subs(s, s0), 40)) for k, v in vals.items()}
    tot = mp.mpf(0)
    for m, c in P.to_dict().items():
        term = mp.mpf(int(c.p)) / mp.mpf(int(c.q))
        for i, e in enumerate(m):
            if e:
                term *= num[E.names[i]] ** int(e)
        tot += term
    return tot
consts = {'b20': sp.Rational(1, 2), 'b11': 0, 'b02': 0, 'c30': sp.Rational(1, 3), 'c21': sp.Rational(2, 5), 'c12': -sp.Rational(1, 4),
          'c03': sp.Rational(2, 5), 'j2': sp.Rational(3, 8), 'e40': 0, 'e31': 0, 'e22': 0, 'e13': 0, 'e04': 0}
for s0 in (sp.Rational(3, 10), sp.Rational(11, 10), sp.Rational(-7, 5)):
    r = mp.mpf(sp.N(ric.subs(s, s0), 40))
    q2 = evalpoly(Q2, s0, consts)
    k = mp.mpf(sp.N(kap.subs(s, s0), 40)); k1 = mp.mpf(sp.N(kd[1].subs(s, s0), 40))
    q3 = evalpoly(Q3, s0, consts)
    nuf = mp.mpf(3) / 7; c30, c12, j2 = mp.mpf(1) / 3, -mp.mpf(1) / 4, mp.mpf(3) / 8
    En = nuf ** 2 * mp.sqrt(1 + mp.mpf(16) / 9)
    pred = nuf ** 2 / k ** 2 + k ** 2 * (3 * nuf * j2 + 3 * nuf ** 2 * c30 - 3 * nuf ** 2 * c12 - nuf ** 2 / 2) \
        + 2 * En * (-j2 / (2 * nuf) - 3 * c30 + c12 + mp.mpf(1) / 2) + nuf ** 4 / 2
    print('s=%s: Riccati %.1e, Q2 %.1e, Q3 %.6f, formula %.6f, diff %.1e' % (s0, float(r), float(q2), float(q3), float(pred), float(q3 - pred)))
