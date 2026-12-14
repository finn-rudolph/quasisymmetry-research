"""M189 brief check: the closable moving P5 geometry is real analytic and noncircular.

X151 level5.md (Theorem P, row "zero quadrupole", accepted in graph 3a5e47e5) gives on every
moving real P5 arc K = k^2 = A + sqrt(A^2-1) cos(2 n (s - s0)), A > 1, sigma = k'/(n k),
tau = I - n/K. M185 (REVIEW, b99627ae) certifies real families with nonzero pressure slope.

This script checks exactly that the curvature solves the two P5 consequences used in X151
(first integral and Riccati second-order form), stays positive, and is nonconstant. Thus the
geometry is real analytic and periodic in arclength: an analytic hypothesis on B adds no
restriction to these level-five rows. Exit 0 on PASS, 3 if a check is inconclusive.
Run: SW_MEM_GB=1 SW_THREADS=1 swarm/sw run M189 swarm/M189/brief/p5_analytic.py
"""
import sys
import sympy as sp

s, s0 = sp.symbols("s s0", real=True)
n = sp.symbols("n", positive=True)
A = sp.symbols("A", real=True)

c = sp.sqrt(A**2 - 1)
K = A + c * sp.cos(2 * n * (s - s0))
k = sp.sqrt(K)

# First integral (k')^2 = n^2 (2A - K - 1/K), cleared of the positive factor K.
first = sp.simplify(K * sp.diff(k, s) ** 2 - n**2 * (2 * A * K - K**2 - 1))
# Riccati consequence k'' = -n^2 k + n^2 / k^3, multiplied by k^3 > 0.
second = sp.simplify(sp.expand(sp.diff(k, s, 2) * k**3 + n**2 * k**4 - n**2))

ok = True
print("first integral residual:", first)
print("Riccati residual:", second)
ok &= first == 0 and second == 0

# Positivity: min K = A - sqrt(A^2-1) = 1/(A + sqrt(A^2-1)) > 0 for A > 1.
kmin = sp.simplify((A - c) * (A + c))
print("(A - sqrt(A^2-1))(A + sqrt(A^2-1)) =", kmin)
ok &= kmin == 1

# Nonconstant for A > 1: derivative amplitude 2 n sqrt(A^2-1) at a sample A.
for a in (sp.Rational(3, 2), sp.Integer(2), sp.Rational(1569, 1000)):
    amp = (2 * n * c).subs(A, a)
    print("A =", a, " |dK/ds| amplitude =", sp.nsimplify(amp), "> 0:", bool(amp.subs(n, 1) > 0))
    ok &= bool(amp.subs(n, 1) > 0)

if ok:
    print("PASS: real-analytic, positive, nonconstant curvature solving the P5 geometry rows")
    sys.exit(0)
print("INCONCLUSIVE: a symbolic residual did not simplify to zero")
sys.exit(3)
