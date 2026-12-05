"""Referee consistency check: a screw pinch B = (-y, x, 1 + c(x^2+y^2)) (Bt = r, Bz = 1 + c r^2; an equilibrium
with p(r) from radial balance) is isodynamic and symmetric, so by X81 sectors.md its V(B) is infinite-dimensional;
by [936d52e4] it then has no ordinary centre. X79's referee engine vjet.py: dim V_n - (n + 9) should grow with n
(at an ordinary centre it is dim W_n <= 14), and the 3-jet image dim W_n should stay above 6.
Control: a generic polynomial perturbation of B (not symmetric), same centre."""
import sys
sys.path.insert(0, 'swarm/X79/review/core')
from vjet import Ring, dims
p = 40009
for label, c, pert in (('screw pinch c=2', 2, False), ('screw pinch c=0 (helix)', 0, False), ('perturbed control', 2, True)):
    for n in range(5, 13):
        R = Ring(n, p)
        x = R.var(0, 1); y = R.var(1, 0); z = R.var(2, 0)   # centre (1, 0, 0)
        r2 = (R.mul(x, x) + R.mul(y, y)) % p
        B = [(-y) % p, x.copy(), (R.const(1) + c * r2) % p]
        if pert:
            B[0] = (B[0] + 3 * R.mul(z, z) + R.mul(x, R.mul(y, z))) % p
            B[2] = (B[2] + 5 * R.mul(y, z) + 2 * R.mul(z, R.mul(z, x))) % p
        d = dims(B, R, n, ks=(3,))
        print(label, 'n', n, 'dimV', d['dimV'], 'dimV-(n+9)', d['dimV'] - n - 9, 'dimW3', d['dimW3'], flush=True)
