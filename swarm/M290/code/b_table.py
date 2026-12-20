"""M290 (B): table over mode pairs.  For each pair of helical modes (m1,k1), (m2,k2) with K1 not parallel to K2:

 Beltrami (lam = 1, B0 = Lundquist): c11 (small-amplitude coefficient; certified nonzero?), and the two edges
   E+ = T(s b1 + b2), E- = T(s b1 + conj b2): number of certified nonzero top Fourier coefficients n = 1..8.
 Vacuum (B0 = z-hat): c11 (vanishes: F0' = 0), c21, c12 (order 3), c31, c22, c13 (order 4); edges E+, E-.
A certified nonzero edge coefficient gives T != 0 for EVERY amplitude pair e1 e2 != 0 and every (d_z, d_th)-invariant
background B0 (the top Fourier coefficients do not involve B0).  Balls: python-flint acb, 212 bits.
Null modes (gamma = 0, k = +-lam) are treated separately (b_null.py).
"""
import sys
import itertools
sys.path.insert(0, 'swarm/M290/code')
from b_modes import *

PT = (arb('0.8'), arb('0.9'), arb('0.35'))


def count_nonzero(e):
    return sum(1 for n in range(1, 9) if certified_nonzero(e[n]))


def cert(x):
    return 'NZ' if certified_nonzero(x) else ('0?' if abs(x).upper() < 1e-50 else '?')


def conj_field(f):
    return f


def beltrami_pair(m1, k1, m2, k2, lam=arb(1)):
    P = Point(*PT)
    B0 = lundquist(P, lam)
    B1 = real_ck(P, m1, k1, lam)
    B2 = real_ck(P, m2, k2, lam)
    c = coeffs(P, B0, B1, B2)
    b1 = ck_mode(P, m1, k1, lam)
    b2 = ck_mode(P, m2, k2, lam)
    b2c = ck_mode(P, m2, k2, lam, conj=True)
    ep, em = edge(P, b1, b2), edge(P, b1, b2c)
    return c, ep, em


def vacuum_pair(m1, k1, m2, k2):
    P = Point(*PT)
    B0 = uniform_z(P, 1)
    B1 = real_vac(P, m1, k1)
    B2 = real_vac(P, m2, k2)
    c = coeffs(P, B0, B1, B2)
    b1 = vac_mode(P, m1, k1)
    b2 = vac_mode(P, m2, k2)
    b2c = vac_mode(P, m2, k2, conj=True)
    ep, em = edge(P, b1, b2), edge(P, b1, b2c)
    return c, ep, em


def parallel(m1, k1, m2, k2):
    return m1 * k2 - m2 * k1 == 0


if __name__ == '__main__':
    half, third = arb(1) / 2, arb(1) / 3
    ks = [('0', arb(0)), ('1/2', half), ('-1/2', -half), ('1/3', third), ('2', arb(2)), ('-2', arb(-2))]
    ms = [0, 1, 2, 3, -1]
    modes = [(m, kn, kv) for m in ms for kn, kv in ks if not (m == 0 and kn == '0')]
    print('== Beltrami lam=1, B0 = Lundquist, point', [float(x) for x in PT])
    print('pair | c11 | #NZ edge+ (of 8) | #NZ edge- (of 8)')
    nb = 0
    fails_b = []
    for (m1, k1n, k1), (m2, k2n, k2) in itertools.combinations(modes, 2):
        if parallel(m1, float(k1.mid()), m2, float(k2.mid())):
            continue
        c, ep, em = beltrami_pair(m1, k1, m2, k2)
        nz11 = cert(c[1][1])
        a, b = count_nonzero(ep), count_nonzero(em)
        nb += 1
        line = '(%d,%s)+(%d,%s) | c11 %s %s | %d | %d' % (m1, k1n, m2, k2n, nz11, s(c[1][1], 3), a, b)
        if nz11 != 'NZ' or a + b == 0:
            fails_b.append(line)
        print(line, flush=True)
    print('Beltrami pairs: %d; without certified c11 or without any certified edge coefficient: %d' % (nb, len(fails_b)))
    for l in fails_b:
        print('   ', l)
    print()
    print('== Vacuum, B0 = z-hat, point', [float(x) for x in PT])
    print('pair | c11 | c21 c12 | c31 c22 c13 | #NZ edge+ | #NZ edge-')
    ksv = [('0', arb(0)), ('1', arb(1)), ('-1', arb(-1)), ('1/2', half), ('2', arb(2))]
    msv = [1, 2, 3, -1, -2, 0]
    modesv = [(m, kn, kv) for m in msv for kn, kv in ksv if not (m == 0 and kn == '0')]
    nv = 0
    fails_v = []
    for (m1, k1n, k1), (m2, k2n, k2) in itertools.combinations(modesv, 2):
        if parallel(m1, float(k1.mid()), m2, float(k2.mid())):
            continue
        c, ep, em = vacuum_pair(m1, k1, m2, k2)
        a, b = count_nonzero(ep), count_nonzero(em)
        o3 = (cert(c[2][1]), cert(c[1][2]))
        o4 = (cert(c[3][1]), cert(c[2][2]), cert(c[1][3]))
        nv += 1
        line = '(%d,%s)+(%d,%s) | %s | %s %s | %s %s %s | %d | %d' % (m1, k1n, m2, k2n, cert(c[1][1]), *o3, *o4, a, b)
        if a + b == 0 or ('NZ' not in o3 and 'NZ' not in o4):
            fails_v.append(line)
        print(line, flush=True)
    print('Vacuum pairs: %d; flagged (no certified edge coefficient, or orders 3 and 4 both not certified): %d' % (nv, len(fails_v)))
    for l in fails_v:
        print('   ', l)
