"""M290 (B): amplitude and Fourier structure of T for B = B0 + e1 B1 + e2 B2 (certified balls).

 coeffs(P, B0, B1, B2): exact coefficients c[a][b] of T(B0 + e1 B1 + e2 B2) = sum c_ab e1^a e2^b, a+b <= 9,
   from a 2-D DFT over 10th roots of unity (T is a polynomial of degree 9 in (e1, e2) when B0 has weight 1).
 edge(P, b1, b2): coefficients of T(s b1 + b2) in s for complex single modes b1, b2: the top Fourier coefficients
   (n, 9-n) of T for every real field B0 + e1 Re b1 + e2 Re b2 (any B0 of the linear class), up to (e1/2)^n (e2/2)^(9-n).
 T11_formula: the small-amplitude coefficient c_11 = F0' * (m1 k2 - m2 k1) / r * [d1 G1 d2 H2 - d2 G2 d1 H1] in T_cyl
   normalisation; here computed directly from the first-order responses G_i = B0(F_i) + B_i(F0), H_i = B0(G_i).
"""
import sys
sys.path.insert(0, 'swarm/M290/code')
from jets import *

N = 10
OMEGA = [(acb(2 * j) / N).exp_pi_i() for j in range(N)]


def lin(B0, B1, B2, e1, e2):
    return [B0[i] + B1[i] * e1 + B2[i] * e2 for i in range(3)]


def coeffs(P, B0, B1, B2, deg=9):
    vals = [[T_of(lin(B0, B1, B2, OMEGA[j], OMEGA[l]), P)[0] for l in range(N)] for j in range(N)]
    c = [[acb(0)] * N for _ in range(N)]
    for a in range(N):
        for b in range(N):
            s = acb(0)
            for j in range(N):
                for l in range(N):
                    s += vals[j][l] * OMEGA[(-a * j) % N] * OMEGA[(-b * l) % N]
            c[a][b] = s / (N * N)
    return c


def edge(P, b1, b2):
    zero = [Jet.const(0, P.order) for _ in range(3)]
    vals = [T_of(lin(zero, b1, b2, OMEGA[j], 1), P)[0] for j in range(N)]
    out = []
    for n in range(N):
        s = acb(0)
        for j in range(N):
            s += vals[j] * OMEGA[(-n * j) % N]
        out.append(s / N)
    return out


def first_order(P, B0, Bi):
    F0 = dot3(B0, B0)
    Fi = dot3(B0, Bi) * 2
    Gi = Bop(B0, Fi, P) + Bop(Bi, F0, P)
    Hi = Bop(B0, Gi, P)
    return F0, Gi, Hi


def dot3(A, B):
    return A[0] * B[0] + A[1] * B[1] + A[2] * B[2]


def T11_direct(P, B0, B1, B2):
    """c_11 from the formula F0' dr ^ (dG1 ^ dH2 + dG2 ^ dH1) (T_cyl normalisation)."""
    F0, G1, H1 = first_order(P, B0, B1)
    _, G2, H2 = first_order(P, B0, B2)
    F0r = F0.grad()[0]
    g1, h1, g2, h2 = G1.grad(), H1.grad(), G2.grad(), H2.grad()
    # dr ^ dX ^ dY coefficient = X_th Y_z - X_z Y_th
    w = lambda X, Y: X[1] * Y[2] - X[2] * Y[1]
    return F0r * (w(g1, h2) + w(g2, h1))


def real_ck(P, m, k, lam):
    return real_part(ck_mode(P, m, k, lam), ck_mode(P, m, k, lam, conj=True))


def real_vac(P, m, k):
    return real_part(vac_mode(P, m, k), vac_mode(P, m, k, conj=True))


def s(x, n=4):
    return x.real.str(n, radius=False) + ('' if abs(x.imag).upper() < 1e-40 else ' %+si' % x.imag.str(n, radius=False))


if __name__ == '__main__':
    import time
    t0 = time.time()
    lam = arb(1)
    P = Point(arb('0.43'), arb('0.9'), arb('0.35'))
    B0 = lundquist(P, lam)
    B1 = real_ck(P, 1, arb(1) / 2, lam)
    B2 = real_ck(P, 2, arb(1) / 3, lam)
    c = coeffs(P, B0, B1, B2)
    print('Beltrami, Lundquist + (1,1/2) + (2,1/3), point (0.43,0.9,0.35); %.1fs' % (time.time() - t0))
    for a in range(4):
        print('  ', ' '.join('c%d%d=%s' % (a, b, s(c[a][b], 3)) for b in range(4)))
    print('  c_a0, c_0b (must vanish: single-mode fields are screw invariant):',
          max(float(abs(c[a][0]).upper()) for a in range(1, 10)), max(float(abs(c[0][b]).upper()) for b in range(1, 10)))
    t11 = T11_direct(P, B0, B1, B2)
    print('  T11 formula = %s ; |c11 - formula| <= %.1e ; c11 certified nonzero: %s' % (
        s(t11, 8), float(abs(c[1][1] - t11).upper()), certified_nonzero(c[1][1])))
    e = edge(P, ck_mode(P, 1, arb(1) / 2, lam), ck_mode(P, 2, arb(1) / 3, lam))
    print('  edge coefficients n=0..9:', ' '.join(s(x, 3) for x in e))
    print('  %.1fs' % (time.time() - t0))
