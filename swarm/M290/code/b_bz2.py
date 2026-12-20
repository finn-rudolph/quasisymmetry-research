"""M290 (B): amplitude-free certificates for the gamma = 0 pairs whose edges vanish (out/b_bz.txt):
(M_0, N_0) [E2 when B0 = 0], (M_1, N_0), (M_2, N_0), (M_0, N_1), (M_0, N_2).

(1) Lundquist background B0 = eps0 L: the (n, 8-n) Fourier coefficient of T is eps0 (eps1/2)^n (eps2/2)^(8-n) d_n
    (exactly one B0 factor, eight + factors; parity excludes other terms).  A certified d_n != 0 gives T != 0 for all
    eps0 eps1 eps2 != 0 and all phases.
(2) B0 = 0: a rotation about the axis and a z-translation make both amplitudes real positive (M_n has mode (-n, lam),
    N_j has (j+1, lam), and lam (j+1) + lam n != 0), and T is homogeneous of degree 9.  So it suffices to show that
    q_x(t) = T(Re M_n + t Re N_j)(x) / t (degree <= 7; T(Re M_n) = T(Re N_j) = 0 by symmetry) does not vanish identically
    in x for any t > 0.  Certificate: the formal Sylvester resultant of q_x1 and q_x2 (degrees 7, 7) excludes 0,
    so q_x1 and q_x2 have no common complex root.
"""
import sys
sys.path.insert(0, 'swarm/M290/code')
from flint import acb_mat
from b_bz import bz_mode, null_mode, real_of, lam, pts   # b_bz runs its own tests on import (about 15 s)
from b_modes import *


def lin3(B0, b1, b2, e0, s1):
    return [B0[i] * e0 + b1[i] * s1 + b2[i] for i in range(3)]


def subedge(P, B0, b1, b2):
    vals = [[T_of(lin3(B0, b1, b2, OMEGA[j], OMEGA[l]), P)[0] for l in range(N)] for j in range(N)]
    out = []
    for n in range(N):
        s_ = acb(0)
        for j in range(N):
            for l in range(N):
                s_ += vals[j][l] * OMEGA[(-1 * j) % N] * OMEGA[(-n * l) % N]
        out.append(s_ / (N * N))
    return out


def ratio_poly(P, B1, B2):
    """Coefficients p_a of T(B1 + t B2) = sum_a p_a t^a (a = 0..9), by a DFT over the 10th roots of unity."""
    vals = [T_of([B1[i] + B2[i] * OMEGA[j] for i in range(3)], P)[0] for j in range(N)]
    return [sum((vals[j] * OMEGA[(-a * j) % N] for j in range(N)), acb(0)) / N for a in range(N)]


def sylvester(p, q):
    """Formal Sylvester resultant of p, q (coefficient lists, lowest degree first, formal degrees len-1)."""
    m, n = len(p) - 1, len(q) - 1
    size = m + n
    rows = []
    for i in range(n):
        row = [acb(0)] * size
        for k, c in enumerate(reversed(p)):
            row[i + k] = c
        rows.append(row)
    for i in range(m):
        row = [acb(0)] * size
        for k, c in enumerate(reversed(q)):
            row[i + k] = c
        rows.append(row)
    return acb_mat(rows).det()


pairs = [(0, 0), (1, 0), (2, 0), (0, 1), (0, 2)]
print()
print('== (1) sub-edge d_n on a Lundquist background (pt0): #certified among n = 1..7, edges + and -')
P = Point(*pts[0])
for n, j in pairs:
    B0 = lundquist(P, lam)
    for tag, b2 in (('+', null_mode(P, j, lam)), ('-', null_mode(P, j, lam, conj=True))):
        d = subedge(P, B0, bz_mode(P, n, lam), b2)
        nz = [k for k in range(1, 8) if certified_nonzero(d[k])]
        print('  M_%d + N_%d edge%s | #NZ %d  n=%s' % (n, j, tag, len(nz), nz), flush=True)

print()
print('== (2) B0 = 0, all amplitude ratios: q_x(t) = T(Re M_n + t Re N_j)/t at 3 points; resultants')
for n, j in pairs:
    qs = []
    for pt in pts:
        P = Point(*pt)
        B1 = real_of(bz_mode(P, n, lam), bz_mode(P, n, lam, True))
        B2 = real_of(null_mode(P, j, lam), null_mode(P, j, lam, True))
        p = ratio_poly(P, B1, B2)
        end = max(float(abs(p[0]).upper()), float(abs(p[9]).upper()))
        q = p[1:9]
        qs.append(q)
        print('  M_%d + N_%d pt r=%.2f | |p_0|,|p_9| <= %.1e | q = [%s] | #certified coeffs %d' % (
            n, j, float(pt[0].mid()), end, ', '.join(s(c, 3) for c in q), sum(certified_nonzero(c) for c in q)))
    for (a, b) in [(0, 1), (0, 2), (1, 2)]:
        R = sylvester(qs[a], qs[b])
        print('    Res(q_%d, q_%d) = %s | excludes 0: %s' % (a, b, s(R, 3), certified_nonzero(R)), flush=True)
