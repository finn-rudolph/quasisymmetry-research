"""M292 check 4 (numerical, float64): the pitch of the cell screw is pi times a Jacobi field of Painleve III.

Claim: pitch(a,b,r) = Y.e (lib.cell, phi-units) equals  +-pi * J(x),  where along the orbit through (a,b,r)
J = dU/dc0 at fixed exponent r0 solves  J'' + J'/x + cosh(U) J = 0,  J(0) = 1 (no log term).
Meetings on an orbit are the zeros of J (conjugate points of the family of orbits with the same exponent).
Also prints the round-trip error of (U, r) and the number of zeros of J on (0, x].
"""
import sys
import numpy as np

sys.path.insert(0, 'swarm/M292')
from lib import cell, abr
from p3 import jacobi


def main():
    rng = np.random.default_rng(2)
    pts = [(1.7, 0.6, 0.47), (3.1, 0.25, -0.8), (1.2, 1.0, 0.35), (6.0, 0.4, 0.2), (2.5, 1.5, -0.3),
           (9.0, 0.7, 0.55), (14.0, 0.5, 0.3)]
    for A, w, al in [(1.5694991569, 0.7200682861, 0.3608938253), (2.8830015231, 0.4409837858, 0.2740596437),
                     (1.9206, 0.8136, 0.3840)]:
        pts.append(abr(A, w, al))
    for _ in range(6):
        a = rng.uniform(0.5, 8); b = rng.uniform(0.05, 0.9)*a; r = rng.uniform(-1.0, 1.0)
        pts.append((a, b, r))
    worst = 0
    for a, b, r in pts:
        c, z, e, Y, M = cell(a, b, r)
        J, nz, rt, r0, c0 = jacobi(a, b, r)
        # the sign of e is fixed by sin Theta > 0; compare signed values
        d = min(abs(z - np.pi*J), abs(z + np.pi*J))
        worst = max(worst, d)
        print(f'a={a:.5f} b={b:.5f} r={r:+.5f}: r0={r0:+.9f} c0={c0:+.9f} pitch/pi={z/np.pi:+.9f} '
              f'J={J:+.9f} zeros={nz} roundtrip=({rt[0]:.1e},{rt[1]:.1e}) diff={d:.1e}')
    print(f'max | |pitch| - pi |J| | = {worst:.2e}')


if __name__ == '__main__':
    main()
