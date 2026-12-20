"""M292 check 12 (numerical, float64, CLAIM): the helix face q = 0 (A = 1) and the near-parallel end.

(a) On the face a = b = p (helices of curvature 1 and torsion tau = alpha - omega), structure.md Lemma 3'':
        kappa = sqrt((1-r)^2 + p^2) = sqrt(1 + tau^2)/omega  is a first integral of V,
        cos Theta = -cos(pi kappa/2),     |pitch| = pi |1-r| / kappa.
    Compared with the frame integration (lib.cell).
(b) The exact identities  d/ds (u^2 + p^2) = 2 u q^2,  d/ds (v^2 + q^2) = 2 v p^2  (u = 1-r, v = 1+r) along V,
    by sympy.
(c) The near-parallel recorded meetings of Gamma_1 and Gamma_0: kappa at the meeting against the nearest even
    integer 2k, and q there. In the helix limit the lines are parallel iff kappa is an even integer.
"""
import sys
import numpy as np
import sympy as sp

sys.path.insert(0, 'swarm/M292')
from lib import cell
from meetings import read185, ab


def main():
    print('(a) helix face: p, r, kappa, cos Theta (frame), -cos(pi kappa/2), diff, |pitch| (frame), pi|1-r|/kappa, diff')
    worst = 0.0
    for p, r in [(0.3, 0.2), (0.9, -0.4), (1.5, 0.7), (2.0, -1.3), (0.5, 1.0), (3.0, 2.5), (4.73, -32.66848),
                 (1.2, -4.1), (0.05, 0.97), (6.0, 0.0)]:
        k = np.hypot(1 - r, p)
        c, z, e, Y, M = cell(p, p, r, rtol=1e-13)
        d1 = abs(c + np.cos(np.pi*k/2))
        d2 = abs(abs(z) - np.pi*abs(1 - r)/k)
        worst = max(worst, d1, d2)
        print(f'    p={p:<6.3f} r={r:<+10.5f} kappa={k:<10.6f} {c:+.12f} {-np.cos(np.pi*k/2):+.12f} {d1:.1e}   '
              f'{abs(z):.12f} {np.pi*abs(1-r)/k:.12f} {d2:.1e}')
    print(f'    largest difference: {worst:.1e}')

    P, Q, R = sp.symbols('p q r', real=True)
    V = lambda f: sp.expand((1 - R)*P*sp.diff(f, P) + (1 + R)*Q*sp.diff(f, Q) + (P**2 - Q**2)*sp.diff(f, R))
    i1 = sp.expand(V((1 - R)**2 + P**2) - 2*(1 - R)*Q**2)
    i2 = sp.expand(V((1 + R)**2 + Q**2) - 2*(1 + R)*P**2)
    print(f'(b) V(u^2+p^2) - 2 u q^2 = {i1};   V(v^2+q^2) - 2 v p^2 = {i2}   (exact)')
    assert i1 == 0 and i2 == 0

    print('(c) recorded meetings with A < 1.06: A, r, p, q, kappa = sqrt((1-r)^2+p^2), nearest even integer 2k, '
          'kappa - 2k, (kappa - 2k)*kappa, theta/pi (source)')
    data = {}
    for path in ("swarm/M185/brief/scan.txt", "swarm/M185/brief/scan2.txt"):
        for kk, v in read185(path).items():
            data.setdefault(kk, []).extend(v)
    for fam, pts in data.items():
        for A, w, r, th in sorted(pts):
            if A > 1.06:
                continue
            a, b = ab(A, w)
            p, q = (a + b)/2, (a - b)/2
            k = np.hypot(1 - r, p)
            n = 2*round(k/2)
            print(f'    {fam}  A={A:<9.6f} r={r:<+10.5f} p={p:<8.5f} q={q:<8.5f} kappa={k:<10.6f} 2k={n:<3d} '
                  f'{k-n:+.2e}  {(k-n)*k:+.4f}  {th:.9f}')


if __name__ == '__main__':
    main()
