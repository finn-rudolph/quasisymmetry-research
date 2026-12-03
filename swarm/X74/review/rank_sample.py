"""X74 brief writer's first test, part 3: X18's stage-9 criterion at random points of Solov'ev c = 2.

Random rational points (R, z) with psi = (R^2-1)^2 + 2 R^2 z^2 < 0.95 (the nested-tori region is psi < 1), plus points
on the second zero curve of G (16 R^2 (R^2-1)(R^2-2) + 1 + 32 R^4 z^2 + 32 R^2 z^4 - 64 R^2 z^2 = 0 near z = 0).
Reports any point where the nullity of the stage-9 Jacobian mod p exceeds 5L + 13 = 58.
Usage: python swarm/X74/brief/rank_sample.py [N] [prime]
"""
import sys, random
from fractions import Fraction
from flint import nmod_mat
sys.path.insert(0, 'swarm/X25')
from solovev_certificate import seed  # noqa: E402
from linearize import jacobian        # noqa: E402

N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
p = int(sys.argv[2]) if len(sys.argv) > 2 else 40009
rng = random.Random(74)
pts = []
while len(pts) < N:
    R = Fraction(rng.randint(5, 140), 100); z = Fraction(rng.randint(-60, 60), 100)
    if (R * R - 1) ** 2 + 2 * R * R * z * z < Fraction(95, 100):
        pts.append((R, z))
# second zero curve of G on z = 0: 16 R^2 (R^2-1)(R^2-2) + 1 = 0 has roots R^2 = 1.04.., 1.95..; rational points close to it
pts += [(Fraction(102, 100), Fraction(0)), (Fraction(1021, 1000), Fraction(0)), (Fraction(1397, 1000), Fraction(0)),
        (Fraction(1021, 1000), Fraction(1, 100))]
bad = 0
for R, z in pts:
    S, X = seed(9, p, Rc=str(R), zc=str(z))
    r = nmod_mat(jacobian(S, X).tolist(), p).rank()
    psi = (R * R - 1) ** 2 + 2 * R * R * z * z
    flag = '' if S.nunk - r == 58 else '  <-- RANK DROP'
    bad += bool(flag)
    print(f'R={str(R):>9} z={str(z):>7} psi={float(psi):.4f} rank={r} nullity={S.nunk - r}{flag}', flush=True)
print(f'{len(pts)} points, prime {p}: {bad} with nullity > 58')
