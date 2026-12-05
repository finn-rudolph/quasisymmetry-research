"""X81 referee (part S): germ dimension of V(B) at X20's hyperboloidal pressure seed (cited in result_1 item 6),
X79's referee engine. N = R t B = (2 z x - t y, 2 z y + t x, R^2), t = sqrt(4 z^2 - 2 R^2), centre (2, 0, -3/2), t = 1."""
import sys
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/X79/review/core'); sys.path.insert(0, 'swarm/X81/review/spherical')
from vjet import Ring, dims
from pitch_vjet import sqrt1
for p in (40009, 40031):
    Rg = Ring(13, p)
    x = Rg.var(0, 2); y = Rg.var(1, 0); z = Rg.var(2, (-3 * pow(2, -1, p)) % p)
    q = (Rg.mul(x, x) + Rg.mul(y, y)) % p
    T2 = (4 * Rg.mul(z, z) - 2 * q) % p
    t = sqrt1(Rg, T2)
    N = [(2 * Rg.mul(z, x) - Rg.mul(t, y)) % p, (2 * Rg.mul(z, y) + Rg.mul(t, x)) % p, q]
    print(p, [(n, d['dimV'], d['dimW3']) for n in range(6, 13) for d in [dims(N, Rg, n)]], flush=True)
