"""Independent exact check of X325's P4 witness for 26C, against my re-implementation of the Lean definitions."""
from fractions import Fraction as Fr
import qs, dring
from dring import NF, Fun
dring.install()
from qs import *

# constant field Q(om), om^4 = 729/(16 A^2), A^2 = 101/89
NF.deg = 4; NF.c = Fr(729 * 89, 16 * 101)
om = NF([0, 1])
A = Fr(27, 4) / (om * om)
assert A * A == Fr(101, 89) and om * om * A == Fr(27, 4)
print("A ~ %.12f  om ~ %.12f" % (float(A), float(om)))
Fun.A = A; Fun.W2 = om * om
a = Fr(4, 3)
n = om * a
I2 = A * om / 3
bv = {(0, 2): Fr(989, 404), (2, 0): Fr(545, 202), (1, 2): Fr(-529, 6464), (3, 0): Fr(-125, 6464)}
prof = Profiles(lambda i, j: bv.get((i, j), Fr(0)), n, I2, I2 * Fr(231, 404), Fr(0), Fr(0), Fr(0), Fr(-444, 101), Fr(0), Fr(0))
k = Fun({(1, 0): Fr(1)}); w = Fun({(0, 1): Fr(1)})
K = k * k
# the ring's relations are those of the positive conic k = sqrt(A + sqrt(A^2-1) cos(2 om (l - l0)))
assert (w * w - (K.inv() * (-1) + (-K) + A * 2) * (om * om)).is_zero() and (k.der() - w).is_zero()
sigma = w * k.inv() * (1 / om)                      # (Dk / k) / om
tau = K.inv() * (-om) + (I2 + (1 - a) * A * om)     # I2 + (1-a) A om - om / K
xi = K - A; eta = -(k * w) * (1 / om)
assert (xi * xi + eta * eta - (A * A - 1)).is_zero()         # |Z|^2 = A^2 - 1
U, V = Fr(1), Fr(1)
x33 = xi * xi - eta * eta; y33 = xi * eta * 2
ma = {(3, 3): x33 * U - y33 * V}; mb = {(3, 3): x33 * V + y33 * U}
# RegularOn.modes for (3,3)
assert (ma[(3, 3)].der() + mb[(3, 3)] * (n * 3)).is_zero() and (mb[(3, 3)].der() - ma[(3, 3)] * (n * 3)).is_zero()
d = Data(prof, k, tau, sigma, ma, mb, 0)
print("Riccati residual zero:", riccati(d).is_zero())
cx = Ctx(d)
rows = [("Q2", Q(cx, 2)), ("C32", C(cx, 3, 2)), ("Q3", Q(cx, 3)), ("C42", C(cx, 4, 2)), ("C43", C(cx, 4, 3)), ("Q4", Q(cx, 4))]
for nm, r in rows:
    print("%-4s zero: %-5s %s" % (nm, r.is_zero(), "" if r.is_zero() else "(%d nonzero terms k^j w^e, e.g. %s)" % (
        len(r.d), ", ".join("k^%d w^%d: %.6g" % (j, e, float(c)) for (j, e), c in sorted(r.d.items())[:3]))))
print("pivots C21, C31, C41 zero:", C(cx, 2, 1).is_zero(), C(cx, 3, 1).is_zero(), C(cx, 4, 1).is_zero())
# the same with the wave removed: P4 does not read it
d0 = Data(prof, k, tau, sigma, {}, {}, 0); cx0 = Ctx(d0)
print("without the cubic: Q2, C32, Q3 zero:", Q(cx0, 2).is_zero(), C(cx0, 3, 2).is_zero(), Q(cx0, 3).is_zero())
print("increments of the level-four rows match HasIncrementsOn.cubic:",
      (C(cx, 4, 2) - C(cx0, 4, 2) - mb[(3, 3)] * Fr(-9, 5)).is_zero(),
      (C(cx, 4, 3) - C(cx0, 4, 3) - ma[(3, 3)] * Fr(3, 5)).is_zero())
