"""M290 (B): the second family of gamma = 0 Beltrami modes (B_z != 0), and the exception E2.

For k = +lam the regular Beltrami modes with gamma = 0 are (w = x + i y, P = B_x + i B_y, Q = B_x - i B_y):
  N_j : P = 0, Q = 2 w^j, B_z = 0                                  (mode (j+1, lam); code/b_null.py)
  M_n : B_z = wbar^n, P = -i n wbar^(n-1) / lam, Q = -i lam wbar^(n+1) / (n+1)   (mode (-n, lam))
all times e^{i lam z}.  (Derivation: curl B = lam B forces d_w B_z = 0, P = d_y B_z / lam; div B = 0 fixes Q up to
a holomorphic function, which is the N_j family.)  M_n is the normalised gamma -> 0 limit of the CK mode (-n, k), k -> lam;
N_j is the limit of CK (j+1, k).
Shift: M_0(. - a) = M_0 + (i lam conj(a) / 2) N_0.  So Re[c0 M_0 + c1 N_0] is, for every c0 != 0 and c1, the field
Re[c0 M_0] about the axis w = a with conj(a) = 2 c1 / (i lam c0): axisymmetric about that axis, so T = 0 (exception E2).
Tests: curl/div residuals of Re M_n; T for E2 at 3 points x 3 amplitude pairs; near misses; edges of M_n against CK,
N_j and M_n'; small-amplitude c11 on Lundquist for M_n + CK (theorem B1 predicts NZ unless the partner is (+-1, 0)).
"""
import sys
import itertools
sys.path.insert(0, 'swarm/M290/code')
from b_modes import *

I = acb(0, 1)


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


def bz_mode(P, n, lam, conj=False):
    """M_n in physical cylindrical components: S = e^{i(-n th + lam z)},
    B_r + i B_th = -(i n / lam) r^(n-1) S,  B_r - i B_th = -(i lam / (n+1)) r^(n+1) S,  B_z = r^n S."""
    N = P.order + 1
    lam = arb(lam)
    S = angular(n if conj else -n, -lam if conj else lam, P.th0, P.z0, N)
    cj = (lambda a: a.conjugate()) if conj else (lambda a: a)
    rn = radial(power_taylor(n, P.r0, N), N)
    rp = radial(power_taylor(n + 1, P.r0, N), N)
    if n >= 1:
        rm = radial(power_taylor(n - 1, P.r0, N), N)
        am = -I * n / lam
    else:
        rm = Jet.const(0, N)
        am = acb(0)
    ap = -I * lam / (n + 1)
    Br = (rm * cj(am / 2) + rp * cj(ap / 2)) * S
    Bt = (rm * cj(am / (2 * I)) - rp * cj(ap / (2 * I))) * S
    Bz = rn * S
    return [Br, Bt, Bz]


def real_of(fp, fm, c=1):
    """Re[c f] from f and conj f."""
    c = acb(c)
    return [(a * c + b * c.conjugate()) * acb(0.5) for a, b in zip(fp, fm)]


lam = arb(1)
pts = [(arb('0.8'), arb('0.9'), arb('0.35')), (arb('0.55'), arb('2.1'), arb('-0.7')), (arb('0.3'), arb('0.7'), arb('0.4'))]

print('== residuals of Re M_n, n = 0..3, at the 3 points (curl B - B, div B)')
for pt in pts:
    P = Point(*pt)
    print('  pt r=%.2f:' % float(pt[0].mid()),
          ['%.1e/%.1e' % (float(curl_residual(real_of(bz_mode(P, n, lam), bz_mode(P, n, lam, True)), P, lam)),
                          float(div_residual(real_of(bz_mode(P, n, lam), bz_mode(P, n, lam, True)), P))) for n in range(4)])

print('== E2: B0 = 0, B = Re[c0 M_0] + Re[c1 N_0] (classes d_th and d_z - lam d_th); expected T = 0')
amps = [(acb(1), acb(1)), (acb(1), acb('0.6', '0.8')), (acb('0.7', '-0.2'), acb('-1.3', '0.4'))]
for pt in pts:
    P = Point(*pt)
    for c0, c1 in amps:
        B = add(real_of(bz_mode(P, 0, lam), bz_mode(P, 0, lam, True), c0),
                real_of(null_mode(P, 0, lam), null_mode(P, 0, lam, True), c1))
        T = T_of(B, P)[0]
        print('  pt r=%.2f c0=%s c1=%s | T %s | |T| <= %.1e | ball contains 0: %s' % (
            float(pt[0].mid()), s(c0, 2), s(c1, 2), s(T, 3), float(abs(T).upper()), T.contains(0)))

print('== near misses (expected T != 0)')
for pt in pts:
    P = Point(*pt)
    m0 = real_of(bz_mode(P, 0, lam), bz_mode(P, 0, lam, True))
    m1 = real_of(bz_mode(P, 1, lam), bz_mode(P, 1, lam, True))
    n0 = real_of(null_mode(P, 0, lam), null_mode(P, 0, lam, True), acb('0.6', '0.8'))
    n1 = real_of(null_mode(P, 1, lam), null_mode(P, 1, lam, True), acb('0.6', '0.8'))
    cases = [('Re M_0 + Re[c N_1]', add(m0, n1)), ('Re M_1 + Re[c N_0]', add(m1, n0)),
             ('L + Re M_0 + Re[c N_0]', add(lundquist(P, lam), m0, n0)), ('Re M_0 + Re M_1', add(m0, m1))]
    for name, B in cases:
        T = T_of(B, P)[0]
        print('  pt r=%.2f %-24s | T %s | %s' % (float(pt[0].mid()), name, s(T, 3), 'NZ' if certified_nonzero(T) else '?'))

print('== edges (B0-independent) of M_n against CK modes, N_j, M_n\' at pt0; #certified of 8 on edge+ / edge-')
half, third = arb(1) / 2, arb(1) / 3
ks = [('0', arb(0)), ('1/2', half), ('-1/2', -half), ('1/3', third), ('2', arb(2)), ('-2', arb(-2))]
ms = [0, 1, 2, 3, -1]
ck_list = [(m, kn, kv) for m in ms for kn, kv in ks if not (m == 0 and kn == '0')]
P = Point(*pts[0])
npairs, flagged = 0, []
for n in range(3):
    mn, mnc = bz_mode(P, n, lam), bz_mode(P, n, lam, True)
    partners = []
    for (m, kn, kv) in ck_list:
        if -n * float(kv.mid()) - m * 1.0 == 0:      # parallel to (-n, 1)
            continue
        partners.append(('CK(%d,%s)' % (m, kn), ck_mode(P, m, kv, lam), ck_mode(P, m, kv, lam, conj=True)))
    for j in range(3):
        partners.append(('N_%d' % j, null_mode(P, j, lam), null_mode(P, j, lam, True)))
    for n2 in range(n + 1, 3):
        partners.append(('M_%d' % n2, bz_mode(P, n2, lam), bz_mode(P, n2, lam, True)))
    for name, b2, b2c in partners:
        ep, em = edge(P, mn, b2), edge(P, mn, b2c)
        a, b = count_nonzero(ep), count_nonzero(em)
        npairs += 1
        line = '  M_%d + %-10s | %d | %d' % (n, name, a, b)
        if a + b == 0:
            flagged.append(line)
        print(line, flush=True)
print('pairs: %d; with no certified edge coefficient: %d' % (npairs, len(flagged)))
for l in flagged:
    print('   ', l)

print('== small amplitude on Lundquist: c11 for Re M_n + Re CK (theorem B1: NZ unless partner is (+-1,0))')
for n in range(2):
    for (m, kn, kv) in [(1, '1/2', half), (2, '1/3', third), (1, '0', arb(0)), (-1, '1/2', half), (3, '2', arb(2)), (0, '1/2', half)]:
        if -n * float(kv.mid()) - m * 1.0 == 0:
            continue
        B0 = lundquist(P, lam)
        b1 = real_of(bz_mode(P, n, lam), bz_mode(P, n, lam, True))
        c = coeffs(P, B0, b1, real_ck(P, m, kv, lam))
        print('  M_%d + CK(%d,%s) | c11 %s %s | c10 c01 <= %.1e' % (
            n, m, kn, 'NZ' if certified_nonzero(c[1][1]) else '?', s(c[1][1], 3),
            max(float(abs(c[1][0]).upper()), float(abs(c[0][1]).upper()))), flush=True)
