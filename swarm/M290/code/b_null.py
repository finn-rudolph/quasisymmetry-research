"""M290 (B): null Beltrami modes (gamma = 0, k = lam), the case missed by the CK formula.

Complex null mode N_j = w^j (1, i, 0) e^{i lam z} (Cartesian), w = x + i y; in cylindrical physical components
  B_r = r^j e^{i((j+1) th + lam z)},  B_th = i B_r,  B_z = 0;  mode (m, k) = (j+1, lam), screw (j+1) d_z - lam d_th.
All N_j are null and mutually orthogonal (N_j . N_l = 0), so for two null modes with the same sign of k the edge
E+ = T(s N_j + N_l) vanishes identically (F = 0).  Real fields Re N_j have |Re N|^2 = |w^j|^2 independent of z.
Tests: curl residual; edges E+, E- (with conj N_l); small-amplitude c11 on Lundquist; T for B0 = 0 at amplitude 1
(field lines in planes z = const); and null + CK pairs.
"""
import sys
import itertools
sys.path.insert(0, 'swarm/M290/code')
from b_modes import *


def count_nonzero(e):
    return sum(1 for n in range(1, 9) if certified_nonzero(e[n]))


def null_mode(P, j, lam, conj=False):
    n = P.order + 1
    R = radial(power_taylor(j, P.r0, n), n)
    m, k = j + 1, arb(lam)
    E = angular(-m if conj else m, -k if conj else k, P.th0, P.z0, n)
    Br = R * E
    Bt = Br * acb(0, -1 if conj else 1)
    return [Br, Bt, Jet.const(0, n)]


def real_null(P, j, lam):
    return real_part(null_mode(P, j, lam), null_mode(P, j, lam, conj=True))


lam = arb(1)
pts = [(arb('0.8'), arb('0.9'), arb('0.35')), (arb('0.55'), arb('2.1'), arb('-0.7'))]
print('curl residuals of real null modes j=0..3 at pt0:',
      ['%.1e' % float(curl_residual(real_null(Point(*pts[0]), j, lam), Point(*pts[0]), lam)) for j in range(4)],
      ' div:', ['%.1e' % float(div_residual(real_null(Point(*pts[0]), j, lam), Point(*pts[0]))) for j in range(4)])
print('== null + null (different j: different screws)')
for j1, j2 in itertools.combinations(range(4), 2):
    for pt in pts:
        P = Point(*pt)
        b1, b2, b2c = null_mode(P, j1, lam), null_mode(P, j2, lam), null_mode(P, j2, lam, conj=True)
        ep, em = edge(P, b1, b2), edge(P, b1, b2c)
        B0 = lundquist(P, lam)
        c = coeffs(P, B0, real_null(P, j1, lam), real_null(P, j2, lam))
        zero = [Jet.const(0, P.order) for _ in range(3)]
        T0 = T_of(add(real_null(P, j1, lam), real_null(P, j2, lam)), P)[0]
        print('(j1,j2)=(%d,%d) pt r=%.2f | E+ max|c_n| <= %.1e | #NZ E- %d | c11 %s %s | T(B0=0, amps 1) %s %s' % (
            j1, j2, float(pt[0].mid()), max(float(abs(x).upper()) for x in ep), count_nonzero(em),
            'NZ' if certified_nonzero(c[1][1]) else '?', s(c[1][1], 3),
            'NZ' if certified_nonzero(T0) else '?', s(T0, 3)), flush=True)
print('== null + CK')
half, third = arb(1) / 2, arb(1) / 3
for j in range(3):
    for (m, kn, k) in [(1, '1/2', half), (2, '1/3', third), (0, '1/2', half), (1, '0', arb(0)), (-1, '1/2', half), (2, '2', arb(2))]:
        if (j + 1) * float(k.mid()) - m * 1.0 == 0:
            continue
        P = Point(*pts[0])
        b1 = null_mode(P, j, lam)
        b2, b2c = ck_mode(P, m, k, lam), ck_mode(P, m, k, lam, conj=True)
        ep, em = edge(P, b1, b2), edge(P, b1, b2c)
        c = coeffs(P, lundquist(P, lam), real_null(P, j, lam), real_ck(P, m, k, lam))
        print('null j=%d + CK(%d,%s) | #NZ E+ %d | #NZ E- %d | c11 %s %s' % (
            j, m, kn, count_nonzero(ep), count_nonzero(em), 'NZ' if certified_nonzero(c[1][1]) else '?', s(c[1][1], 3)), flush=True)
