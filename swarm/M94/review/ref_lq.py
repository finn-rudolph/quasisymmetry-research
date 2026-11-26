"""Referee of M94: the two constants of the hand derivation of Fact 2 (theorem.md Sec. 1), from the Taylor jet.

For F = |grad chi|^2 the derivation needs  F_yz(0) + 2h = g  and  F_yy(0) = 2 Lq = -4 e3_3 + 2hg - 2h^2  (the
coefficients the exact Q-model rows carry, sbrows.txt).  Both involve only the jet through level 3, which M40's
jet map X0 (swarm/M65/work/x0_Q.pkl, via M94's Jet9) produces for ANY values of the kernel coordinates.  We evaluate
at random rational coordinates and (h, g, s) (arb, 200 bits; the comparison is to 1e-50), and also the second jet
and q = d_x^2 u_z(0) against -2 e3_3 - 4hs (M40's dictionary used by M94 for Lq).
usage: ref_lq.py [NPOINTS]
"""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M94'))
import flint
from flint import arb, fmpq
flint.ctx.prec = 200
from jetF import QModel, Jet9

QM = QModel(); J9 = Jet9()
names = QM.names
rnd = random.Random(94)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
worst = 0.0
for t in range(n):
    val = [arb(fmpq(rnd.randint(-9, 9), rnd.randint(1, 7))) for _ in names]
    for nm in ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6'):
        val[names.index(nm)] = arb(0)
    h, g, s = val[QM.ih], val[QM.ig], val[QM.is_]
    X, _ = J9.taylor(val)
    chi, u = J9.polys(X)
    c = lambda *m: chi[sum(m)].get(tuple(m), arb(0))
    # F = sum_i (d_i chi)^2 ; second-order coefficients at 0 from chi of degree <= 3
    B0 = [c(1, 0, 0), c(0, 1, 0), c(0, 0, 1)]
    H = [[c(2, 0, 0) * 2, c(1, 1, 0), c(1, 0, 1)], [c(1, 1, 0), c(0, 2, 0) * 2, c(0, 1, 1)], [c(1, 0, 1), c(0, 1, 1), c(0, 0, 2) * 2]]
    def d3(i, j, k):   # third derivative of chi at 0
        m = [0, 0, 0]
        for a in (i, j, k):
            m[a] += 1
        f = 1
        for e in m:
            for q in range(2, e + 1):
                f *= q
        return c(*m) * f
    Fyy = 2 * sum(H[1][a] * H[1][a] + B0[a] * d3(a, 1, 1) for a in range(3))
    Fyz = 2 * sum(H[1][a] * H[2][a] + B0[a] * d3(a, 1, 2) for a in range(3))
    e33 = val[names.index('e3_3')]
    q = 2 * u[2][2].get((2, 0, 0), arb(0))
    r1 = Fyz + 2 * h - g
    r2 = Fyy - (-4 * e33 + 2 * h * g - 2 * h * h)
    r3 = q - (-2 * e33 - 4 * h * s)
    sec = (B0, H[0][1], H[0][2], H[1][1], H[0][0])
    worst = max(worst, max(abs(float(r.mid())) for r in (r1, r2, r3)))
    print('point %d (h, g, s) = (%s, %s, %s): B(0) = (%.1e, %.1e, %.3f), chi_xy %.6f chi_xz %.3f | F_yz+2h-g = %.1e, '
          'F_yy-(-4e3_3+2hg-2h^2) = %.1e, q-(-2e3_3-4hs) = %.1e' %
          (t, h.str(4), g.str(4), s.str(4), float(B0[0].mid()), float(B0[1].mid()), float(B0[2].mid()),
           float(H[0][1].mid()), float(H[0][2].mid()), float(r1.mid()), float(r2.mid()), float(r3.mid())))
print('max |residual| over all points: %.1e  (%s)' % (worst, 'IDENTITIES HOLD at these points' if worst < 1e-40 else 'FAIL'))
