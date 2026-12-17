"""Explore the finite pressure comparisons for X306. No Lean data generated."""
import contextlib
import io
import runpy
import sys

import sympy as sp

A, B, C, W, Y, H = sp.symbols("A B C W Y H")


def compute(n, zero_A):
    sys.argv[1:] = [str(n)]
    with contextlib.redirect_stdout(io.StringIO()):
        return runpy.run_path("swarm/X293/edge.py", init_globals={"zero_A": zero_A})["responses"]


def check_linear(x, y, rows):
    """Nonzero determinant, with no division by a possible pivot."""
    m = sp.Matrix(rows).jacobian([x, y])
    assert all(sp.expand(z) == 0 for z in sp.Matrix(rows) - m * sp.Matrix([x, y]))
    det = sp.factor(m.det())
    assert det.is_Rational and det != 0
    return det


r = compute(10, False)
assert sp.expand(r[4] + 6*A**2*(Y-16)*(2*Y+3)/25) == 0
for y in [16, sp.Rational(-3, 2)]:
    # A nonzero forces B zero. At order 8 the norm starts with 2AC,
    # hence the pole constraint gives WC = 0. Remove H in the last row.
    b = sp.cancel(r[5].subs(Y, y)/(A*B))
    assert b.is_Rational and b != 0
    last = sp.cancel(r[10]/A**2 + (Y+14)*r[8]/(5*A))
    assert not last.has(H)
    for keep, drop in [(C, W), (W, C)]:
        rows = [z.subs({Y:y, B:0, drop:0}).expand().subs(A**3,A) for z in [r[6],last]]
        print("A nonzero, Y =", y, "keeping", keep, check_linear(A,keep,rows))

r = compute(18, True)
assert sp.expand(r[6] + (288*B**2+28*C*Y-176*C+9*W)/12) == 0
assert sp.expand(r[9] + 7*B*C*(173*Y-2332)/144) == 0
w = -32*B**2 - (28*Y-176)*C/9
# C nonzero. When B is nonzero, the order-nine equation fixes Y.
q = {n: sp.cancel(r[n].subs(W,w)/(B*C if n == 15 else C)) for n in (12,15,18)}
rows = [q[n].subs({Y:sp.Rational(2332,173), B**2:B}) for n in (12,15)]
print("A zero, BC nonzero",check_linear(B,C,rows))
# B zero. Remove powers of C from orders 12 and 18.
p, t = [sp.primitive(q[n].subs({B:0,C:1}),Y)[1] for n in (12,18)]
assert sp.expand(q[12].subs(B,0)-C*q[12].subs({B:0,C:1})) == 0
assert sp.expand(q[18].subs(B,0)-C**2*q[18].subs({B:0,C:1})) == 0
assert sp.gcd(p,t) == 1
print("A = B = 0, C nonzero, coprime",p,t)
