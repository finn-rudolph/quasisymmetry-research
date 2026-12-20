"""M290 (B), different axes.  Controls, then sums of screw-symmetric fields about different straight axes.

Controls: (i) Cartesian T reproduces the cylindrical T of brief/beltrami_sum.txt (T_cart = T_cyl / r);
(ii) a single helical field about a shifted and tilted axis has T = 0; (iii) curl/div residuals.
Cases:
 (D1) Lundquist + CK(1,1/2) about the z-axis  +  Lundquist + CK(1,1/2) about the parallel axis through (a,0,0):
      same pitch, parallel axes;
 (D2) the same with the second axis tilted by an angle t about the x-axis;
 (D3) Lundquist about the z-axis + Lundquist about a tilted axis (two 'straight' Killing-QS fields, 2-dim symmetry each);
 (D4) vacuum: z-hat + grad(I_3 sin(z+3th)) about the z-axis + the same about a parallel axis;
 (E3) exception check: Lundquist about (a,0,0) + Re N_0 (T = 0 expected), and the near-miss Lundquist(a) + Re N_1.
"""
import sys
import math
sys.path.insert(0, 'swarm/M290/code')
from cjets import *


def rotx(t):
    c, s = math.cos(t), math.sin(t)
    # exact-enough rational-free: use arb cos/sin
    return None


def Qrotx(t):
    t = arb(t)
    c, s = t.cos(), t.sin()
    return [[1, 0, 0], [0, c, -s], [0, s, c]]


lam = 1
half = arb(1) / 2
pts = [(arb('0.31'), arb('0.22'), arb('0.4')), (arb('-0.2'), arb('0.45'), arb('-1.1')), (arb('0.15'), arb('-0.33'), arb('2.3'))]

print('== controls')
for p in pts[:2]:
    fr = Frame(p)
    B = add(lundquist_field(fr, lam), real_ck_field(fr, 1, half, lam, arb(1) / 5), real_ck_field(fr, 2, arb(1) / 3, lam, arb(1) / 5))
    T = T_cart(B)
    r = (p[0] ** 2 + p[1] ** 2).sqrt()
    print('  brief sum (1,1/2)+(2,1/3) at', [float(x.mid()) for x in p], ': T_cart * r =', (T * r).real.str(6, radius=False),
          '| curl res %.1e div res %.1e' % (float(curl_res(B, lam)), float(div_res(B))))
    frs = Frame(p, c=(arb('0.1'), arb('-0.05'), 0), Q=Qrotx(arb('0.3')))
    Bs = add(lundquist_field(frs, lam), real_ck_field(frs, 1, half, lam, arb(1) / 5))
    print('  single helical field about a shifted tilted axis: T contains 0:', T_cart(Bs).contains(0),
          '|T| <= %.1e' % float(abs(T_cart(Bs)).upper()), '| curl res %.1e' % float(curl_res(Bs, lam)))
# cross-check with the cylindrical value at the brief's first point (0.3, 0.7, 0.4): T_cyl = -4.4735e-6
p = (arb('0.3') * arb('0.7').cos(), arb('0.3') * arb('0.7').sin(), arb('0.4'))
fr = Frame(p)
B = add(lundquist_field(fr, lam), real_ck_field(fr, 1, half, lam, arb(1) / 5), real_ck_field(fr, 2, arb(1) / 3, lam, arb(1) / 5))
print('  brief point (r,th,z)=(0.3,0.7,0.4): T_cart * r = %s (brief: T_cyl = -4.474e-06)' % (T_cart(B) * arb('0.3')).real.str(6, radius=False))

print('== different axes (Beltrami lam = 1)')
a = arb('0.25')
for p in pts:
    f0 = Frame(p)
    fa = Frame(p, c=(a, 0, 0))
    ft = Frame(p, c=(a, 0, 0), Q=Qrotx(arb('0.4')))
    amp = arb(1) / 5
    S0 = add(lundquist_field(f0, lam), real_ck_field(f0, 1, half, lam, amp))
    Sa = add(lundquist_field(fa, lam), real_ck_field(fa, 1, half, lam, amp))
    St = add(lundquist_field(ft, lam), real_ck_field(ft, 1, half, lam, amp))
    D1, D2 = T_cart(add(S0, Sa)), T_cart(add(S0, St))
    D3 = T_cart(add(lundquist_field(f0, lam), lundquist_field(ft, lam)))
    print('  pt', [float(x.mid()) for x in p], '| D1 parallel axes T=%s NZ %s | D2 tilted T=%s NZ %s | D3 L+L(tilted) T=%s NZ %s' % (
        D1.real.str(3, radius=False), certified_nonzero(D1), D2.real.str(3, radius=False), certified_nonzero(D2),
        D3.real.str(3, radius=False), certified_nonzero(D3)), flush=True)
print('== different axes (vacuum): z-hat + grad(I3 sin(z+3th)) about z-axis and about the parallel axis through (a,0,0)')
for p in pts:
    f0 = Frame(p)
    fa = Frame(p, c=(a, 0, 0))
    zf = [Jet.const(0, f0.order), Jet.const(0, f0.order), Jet.const(1, f0.order)]
    amp = acb(0, -1)            # Re(-i e^{ix}) = sin x
    V = add(zf, real_vac_field(f0, 3, 1, amp), real_vac_field(fa, 3, 1, amp))
    V1 = add(zf, real_vac_field(fa, 3, 1, amp))
    T = T_cart(V)
    print('  pt', [float(x.mid()) for x in p], '| D4 T=%s NZ %s | control single shifted T contains 0: %s | curl %.1e div %.1e' % (
        T.real.str(3, radius=False), certified_nonzero(T), T_cart(V1).contains(0), float(curl_res(V, 0)), float(div_res(V))), flush=True)
print('== exception E3: Lundquist about (a,0,0) + Re N_0 (N_0 = (1,i,0) e^{iz}); near miss with Re N_1 (about the z-axis)')
for p in pts:
    fa = Fra = Frame(p, c=(a, 0, 0))
    n = fa.order
    ez = fa.angular(0, 1)          # e^{iz} (axis direction = z)
    N0 = [ez, ez * acb(0, 1), Jet.const(0, n)]
    N0r = [(x + Jet({kk: v.conjugate() for kk, v in x.c.items()}, x.order)) * acb(0.5) for x in N0]
    f0 = Frame(p)
    X = [coord(i, p[i], n) for i in range(3)]
    w = X[0] + X[1] * acb(0, 1)
    N1 = [w * ez, w * ez * acb(0, 1), Jet.const(0, n)]
    N1r = [(x + Jet({kk: v.conjugate() for kk, v in x.c.items()}, x.order)) * acb(0.5) for x in N1]
    B = add(lundquist_field(fa, lam), scale(N0r, arb('0.7')))
    Bm = add(lundquist_field(fa, lam), scale(N1r, arb('0.7')))
    TE, TM = T_cart(B), T_cart(Bm)
    print('  pt', [float(x.mid()) for x in p], '| E3 T contains 0: %s (|T|<=%.1e), curl res %.1e | near miss T=%s NZ %s' % (
        TE.contains(0), float(abs(TE).upper()), float(curl_res(B, lam)), TM.real.str(3, radius=False), certified_nonzero(TM)), flush=True)
