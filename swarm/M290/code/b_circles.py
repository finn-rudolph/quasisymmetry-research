"""M290 (B), axes that are not straight lines: circles (axisymmetric fields) and coaxial helices.  Beltrami, lam = 1.

S_k := Re CK(0, k) is axisymmetric and z-periodic; its poloidal flux r J_1(gamma r) cos(kz) has O-points on circles,
so its magnetic axes are circles about the rotation axis.
Controls (same axis => shared symmetry => sum QS in the linear class, T = 0 expected):
 (S1) L + 0.2 S_{1/2} + 0.2 S_{1/3}, all about the z-axis (coaxial circles, shared d_theta);
 (S2) L + 0.2 CK(1,1/3) + 0.2 CK(2,2/3) about the z-axis (equal pitch, shared screw d_z - (1/3) d_theta).
Different axes (T != 0 expected):
 (C1) S_{1/2} about the z-axis + S_{1/2} about the parallel axis through (0.25, 0, 0) (circles about parallel axes);
 (C2) S_{1/2} about the z-axis + S_{1/2} about the axis through 0 tilted by 0.4 about the x-axis (circles about
      intersecting axes);
 (C3) L + 0.2 S_{1/2} about the z-axis + the same about the parallel axis through (0.25, 0, 0).
"""
import sys
sys.path.insert(0, 'swarm/M290/code')
from cjets import *


def Qrotx(t):
    t = arb(t)
    c, s = t.cos(), t.sin()
    return [[1, 0, 0], [0, c, -s], [0, s, c]]


lam = 1
half, third = arb(1) / 2, arb(1) / 3
a = arb('0.25')
amp = arb(1) / 5
pts = [(arb('0.31'), arb('0.22'), arb('0.4')), (arb('-0.2'), arb('0.45'), arb('-1.1')), (arb('0.15'), arb('-0.33'), arb('2.3'))]


def fmt(T):
    return '%s %s' % (T.real.str(3, radius=False), 'NZ' if certified_nonzero(T) else '0? (|T|<=%.0e)' % float(abs(T).upper()))


print('== controls (same axis; T = 0 expected)')
for p in pts:
    f0 = Frame(p)
    S1 = add(lundquist_field(f0, lam), real_ck_field(f0, 0, half, lam, amp), real_ck_field(f0, 0, third, lam, amp))
    S2 = add(lundquist_field(f0, lam), real_ck_field(f0, 1, third, lam, amp), real_ck_field(f0, 2, 2 * third, lam, amp))
    print('  pt', [float(x.mid()) for x in p], '| S1 coaxial circles T=%s | S2 coaxial equal-pitch helices T=%s | curl %.1e div %.1e' % (
        fmt(T_cart(S1)), fmt(T_cart(S2)), float(curl_res(S1, lam)), float(div_res(S1))), flush=True)
print('== different axes (T != 0 expected)')
for p in pts:
    f0 = Frame(p)
    fa = Frame(p, c=(a, 0, 0))
    ft = Frame(p, Q=Qrotx(arb('0.4')))
    C1 = add(real_ck_field(f0, 0, half, lam), real_ck_field(fa, 0, half, lam))
    C2 = add(real_ck_field(f0, 0, half, lam), real_ck_field(ft, 0, half, lam))
    C3 = add(lundquist_field(f0, lam), real_ck_field(f0, 0, half, lam, amp), lundquist_field(fa, lam), real_ck_field(fa, 0, half, lam, amp))
    one = real_ck_field(ft, 0, half, lam)
    print('  pt', [float(x.mid()) for x in p], '| C1 T=%s | C2 T=%s | C3 T=%s | single tilted S: %s | curl(C2) %.1e' % (
        fmt(T_cart(C1)), fmt(T_cart(C2)), fmt(T_cart(C3)), fmt(T_cart(one)), float(curl_res(C2, lam))), flush=True)
