"""V(b) = {v: div v = 0, S_v b = 0} for special direction fields (float SVD, prolonged to N): map of the
"flexible locus" (V larger than Killing).  Run: swarm/sw run C4 swarm/C4/linV_special.py N"""
import sys, math
import numpy as np, jax, jax.numpy as jnp
from pjets import PAlg
from linV import count
jax.config.update("jax_enable_x64", True)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
A = PAlg(N, 0.3)
x0 = (0.61, 0.37, 0.23)
X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
s = A.mul(X, X) + A.mul(Y, Y)
one = A.const(1.0)

# (i) screw pinch direction: (-y g, x g, 1), g = 0.5 + 0.4 s - 0.2 s^2
g = 0.5 * one + 0.4 * s - 0.2 * A.mul(s, s)
count(A, [-A.mul(Y, g), A.mul(X, g), one], "screw pinch direction (twisted, curved, 2 Killing symmetries)")

# (ii) generic polynomial field, no symmetry
rng = np.random.default_rng(1)
def rp():
    c = rng.normal(size=10)
    return (c[0] * one + c[1] * X + c[2] * Y + c[3] * Z + c[4] * A.mul(X, Y) + c[5] * A.mul(Y, Z) + c[6] * A.mul(X, Z)
            + c[7] * A.mul(X, X) + c[8] * A.mul(Y, Y) + c[9] * A.mul(Z, Z))
count(A, [rp(), rp(), rp()], "random quadratic field (no symmetry)")

# (iii) sheared straight field e(x) = (0, sin a, cos a): a = k x  and a = k x + q x^2
def trig(arg0, darg):   # cos, sin of a polynomial series arg = arg0 + darg (darg has zero constant term)
    c, sn, term = A.const(0.0), A.const(0.0), one
    for n in range(N + 1):
        c = c + math.cos(arg0 + n * math.pi / 2) / math.factorial(n) * term
        sn = sn + math.sin(arg0 + n * math.pi / 2) / math.factorial(n) * term
        term = A.mul(term, darg)
    return c, sn
dx = X - A.const(x0[0])
for q, lab in ((0.0, "a''=0"), (0.5, "a''!=0")):
    a0 = 0.9 * x0[0] + q * x0[0]**2
    da = (0.9 + 2 * q * x0[0]) * dx + q * A.mul(dx, dx)
    ca, sa = trig(a0, da)
    count(A, [A.const(0.0), sa, ca], f"sheared straight e(x), {lab} (twisted, straight)")

# (iv) axisymmetric MHS-like direction with toroidal + poloidal part but Psi = Psi(s) only: b = b(r): (-y g, x g, h(s))
h = one + 0.3 * s
count(A, [-A.mul(Y, g) + 0.2 * X, A.mul(X, g) + 0.2 * Y, h], "b(r) with radial part (spiral, 2 Killing symmetries)")
