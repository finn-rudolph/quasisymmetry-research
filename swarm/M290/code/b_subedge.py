"""M290 (B): sub-edge coefficients, for pairs whose top Fourier coefficients vanish (null Beltrami modes).

For B = e0 B0 + e1 Re b1 + e2 Re b2 with single modes b1, b2 and (d_z, d_th)-invariant B0, the Fourier coefficient
of T at mode (n, 8-n) in (chi1, chi2) comes only from products of 8 factors b and one factor B0; it equals
e0 (e1/2)^n (e2/2)^(8-n) d_n with d_n the coefficient of e0^1 s^n in T(e0 B0 + s b1 + b2).  A certified d_n != 0
(1 <= n <= 7) gives T != 0 for every amplitude triple with e0 e1 e2 != 0.
Also: the exception (null j=0) + (null j=1), B0 = 0, checked at several points and amplitude ratios (T = 0), and
the same pair on a Lundquist background at finite amplitudes (T != 0).
"""
import sys
import itertools
sys.path.insert(0, 'swarm/M290/code')
from b_modes import *
from b_null import null_mode, real_null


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


def lin3(B0, b1, b2, e0, s1):
    return [B0[i] * e0 + b1[i] * s1 + b2[i] for i in range(3)]


lam = arb(1)
pts = [(arb('0.8'), arb('0.9'), arb('0.35')), (arb('0.55'), arb('2.1'), arb('-0.7'))]
print('== sub-edge d_n (n=0..8) for null + null on a Lundquist background: #certified nonzero among n=1..7')
for j1, j2 in itertools.combinations(range(4), 2):
    for pt in pts[:1]:
        P = Point(*pt)
        B0 = lundquist(P, lam)
        for tag, b2 in (('+', null_mode(P, j2, lam)), ('-', null_mode(P, j2, lam, conj=True))):
            d = subedge(P, B0, null_mode(P, j1, lam), b2)
            nz = [n for n in range(1, 8) if certified_nonzero(d[n])]
            print('(j1,j2)=(%d,%d) edge%s | #NZ %d  n=%s | max|d| %.2e' % (
                j1, j2, tag, len(nz), nz, max(float(abs(x).mid()) for x in d)), flush=True)
print()
print('== exception: Re[(c0 + c1 w)(1,i,0) e^{iz}] = shifted null mode; T at points and ratios (B0 = 0)')
for pt in pts + [(arb('0.31'), arb('-1.2'), arb('1.9'))]:
    for (a1, a2) in [(1, 1), (arb('0.3'), arb('2.5')), (acb('0.7', '0.4'), 1)]:
        P = Point(*pt)
        b = add(real_part(null_mode(P, 0, lam, ), null_mode(P, 0, lam, conj=True)), [x * 0 for x in null_mode(P, 0, lam)])
        # complex amplitude a1 on null_0: Re(a1 N0) = (a1 N0 + conj(a1) conj N0)/2
        a1c = acb(a1)
        f1 = [(x * a1c + y * a1c.conjugate()) * acb(0.5) for x, y in zip(null_mode(P, 0, lam), null_mode(P, 0, lam, conj=True))]
        f2 = scale(real_null(P, 1, lam), a2)
        T0 = T_of(add(f1, f2), P)[0]
        T1 = T_of(add(lundquist(P, lam), f1, f2), P)[0]
        print('pt r=%.2f amps (%s, %s): T(B0=0) contains 0: %s |T|<=%.1e ; with Lundquist B0: T=%s certified nonzero %s' % (
            float(pt[0].mid()), a1, a2, T0.contains(0), float(abs(T0).upper()), s(T1, 3), certified_nonzero(T1)), flush=True)
