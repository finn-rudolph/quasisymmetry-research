# Last updated 2026-11-22 01:35 by M66 (Claude Fable 5.2)
"""M66 a9: engine G1 specialised to half-turn-invariant jets against M63's refereed formulas (fact f306189d).

Invariant 2-jet: P = u11 = 0, u12 = h - g/2, u21 = 2s - h + g/2; odd level-3 / level-4 coordinates 0.
M63's X0 = (2h+s) g(Im z^7) - s s(Re z^7) + ... is X(c = -i) of G1 (nu = 2h + s, sigma = i s), i.e. minus the column
'Xi'.  Checks on that column: [x^3 z^3] = 2240 h s; l1 = [x z^5], l2 = [x y z^4], l3 = 3[x^3z^3] + [xy^2z^3],
l4 = [x^3yz^2] + [xy^3z^2] - 12(h+2s)[x^3z^3] vanish; l5o = [x^3y^2z] + 2[xy^4z] - 2(h+2s)([x^3yz^2] - [xy^3z^2])
equals M63's Omega (result.md Sec. 5) with q = 2[x^2]u_z etc. read from G1's background.
usage: swarm/sw run M66 swarm/M66/a9_m63check.py
"""
from m66lib import *

h = GEN['h']
g, s = GEN['e0'], GEN['e1']
half = cst(Fraction(1, 2))
t = [GEN[v] for v in T3]
w = [GEN[v] for v in W4]
# odd coordinates: stream Im z^3 (t1), g(Re z^3) (t4), kk(Im z^2) (t7); level 4: stream Im z^4 (w1), x y^3 (w3),
# g(Re z^4) (w5), kk(Im z^3) (w8)
sub3 = [t[0], ZERO, t[2], ZERO, ZERO, t[5], t[6], ZERO]
sub4 = [w[0], ZERO, w[2], ZERO, w[4], ZERO, w[6], w[7], ZERO]
E = Engine(9, verbose=False, j2=[ZERO, h, ZERO, h - half * g, cst(2) * s - h + half * g], sub3=sub3, sub4=sub4)
chi, u = E.bg
# invariance of the background
odd = [m for m in bysp(chi) if (m[1] + m[2]) % 2 == 0] + [m for m in bysp(u[0]) if (m[1] + m[2]) % 2 == 0] \
    + [m for i in (1, 2) for m in bysp(u[i]) if (m[1] + m[2]) % 2 == 1]
print('background invariant under the half-turn: %s' % (not odd))
cols = {k: E.dPsi(d, 6) for k, d in x_dirs(E, 7).items()}
c = lambda m: -cols['Xi'].get(m, ZERO)          # X(-i) = -X(i)
cu = [bysp(v) for v in u]
cf = bysp(chi)
q_ = cst(2) * cu[2].get((2, 0, 0), ZERO)
uy_x2 = cu[1].get((2, 0, 0), ZERO)
ux_xy = cu[0].get((1, 1, 0), ZERO)
chi_x2y = cf.get((2, 1, 0), ZERO)
hs2 = h + cst(2) * s
Om = (cst(-13440) * h * uy_x2 - cst(20160) * h * ux_xy + cst(53760) * s * chi_x2y
      + q_ * (cst(134400) * h * h + cst(134400) * h * s - cst(107520) * s * s)
      + cst(967680) * h ** 3 * s - cst(436800) * h * h * g * s + cst(322560) * h * h * s * s
      - cst(430080) * h * g * s * s - cst(967680) * h * s ** 3 - cst(40320) * h * s + cst(3360) * g * s)
ok = True


def chk(label, val):
    global ok
    ok &= bool(val)
    print('%-70s %s' % (label, val))


chk('[x^3 z^3] = 2240 h s', (c((3, 0, 3)) - cst(2240) * h * s).is_zero())
chk('l1 = [x z^5] = 0, l2 = [x y z^4] = 0', c((1, 0, 5)).is_zero() and c((1, 1, 4)).is_zero())
chk('l3 = 3[x^3z^3] + [xy^2z^3] = 0', (cst(3) * c((3, 0, 3)) + c((1, 2, 3))).is_zero())
chk('l4 = [x^3yz^2] + [xy^3z^2] - 12(h+2s)[x^3z^3] = 0',
    (c((3, 1, 2)) + c((1, 3, 2)) - cst(12) * hs2 * c((3, 0, 3))).is_zero())
l5o = c((3, 2, 1)) + cst(2) * c((1, 4, 1)) - cst(2) * hs2 * (c((3, 1, 2)) - c((1, 3, 2)))
chk('l5o(X0) = Omega of M63 (intrinsic form), identically in h, g, s and the invariant 3-jet', (l5o - Om).is_zero())
chk('control: l5o(X0) = Omega + h s is false', not (l5o - Om - h * s).is_zero())
oddrows = [m for m in cols['Xi'] if m[2] > 0 and (m[1] + m[2]) % 2 == 0]
chk('X(-i) has no odd-type z-rows at invariant jets', not oddrows)
print('ALL CHECKS PASS' if ok else 'SOME CHECK FAILED')
