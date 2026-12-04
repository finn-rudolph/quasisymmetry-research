"""T7: round/solovev.md cross-check at sample points with the referee engine and X18's engine:
psi = a(R^2-1)^2 + c R^2 z^2, I = 1. Axis (1,0) for c != 4a: expect dim V_8 = 23 (J9 nullity 58);
round c = 4a: axis 25; round moving centre (rho,0) with 4 a rho (rho^2-1) = 1: expect 23."""
import sys, json, random
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/X79/review/core')
from vjet import Ring, dims
from t2_formula1 import B_solovev, x18_solovev
rng = random.Random(7)
pts = []
for _ in range(8):
    a = Fr(rng.randint(1, 40), rng.randint(1, 9)); c = Fr(rng.randint(1, 40), rng.randint(1, 9))
    pts.append((a, c, '1', '0', 'axis'))
pts.append((Fr(3, 7), Fr(12, 7), '1', '0', 'axis round c=4a'))
for rho in (Fr(2), Fr(3, 2), Fr(5, 4)):
    a = 1 / (4 * rho * (rho * rho - 1)); pts.append((a, 4 * a, str(rho), '0', f'round moving centre rho={rho}'))
for p in (40009, 40031):
    for a, c, Rc, zc, name in pts:
        R = Ring(9, p)
        d = dims(B_solovev(R, a, c, 1, 1, Rc, zc), R, 8)
        nx = x18_solovev(9, p, str(a), str(c), 1, 1, Rc, zc)
        print(json.dumps(dict(case=name, a=str(a), c=str(c), Rc=Rc, p=p, dimV8=d['dimV'], J9_nullity_formula=35 + d['dimV'],
                              x18_nullity=nx)), flush=True)
