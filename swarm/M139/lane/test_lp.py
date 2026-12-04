# sanity tests of lp.py: flat metric in cylindrical-type coordinates and a round-sphere-like check
from lp import *
from fractions import Fraction
# coordinates (x0,x1,x2) = (r, th, z) ; metric dr^2 + r^2 dth^2 + dz^2 with r = function R(x0), R' = 1 imposed
declare("R", (1, 0, 0))
R = J("R")
g = [[LP.const(1), LP(), LP()], [LP(), R * R, LP()], [LP(), LP(), LP.const(1)]]
ginv = [[LP.const(1), LP(), LP()], [LP(), R ** -2, LP()], [LP(), LP(), LP.const(1)]]
G, Rm, Ric = riemann(g, ginv)
rules = {("R", (1, 0, 0)): LP.const(1), ("R", (2, 0, 0)): LP(), ("R", (3, 0, 0)): LP()}
print("flat cyl:", all(Ric[i][j].subs(rules).iszero() for i in range(3) for j in range(3)))
# cone-like metric dr^2 + f(r)^2 dth^2 + dz^2: Ric_00 = -f''/f
print("Ric00 general:", Ric[0][0])
# flat metric with off-diagonal terms: pull back of dX^2+dY^2+dZ^2 under X = a, Y = b + A(a), Z = c + a*b  (Jacobian 1)
DEPENDS.clear()
declare("a", (1, 0, 0)); declare("b", (0, 1, 0)); declare("A", (1, 0, 0))
a, b = J("a"), J("b"); A1 = J("A", (1, 0, 0))
one = LP.const(1); z = LP()
Jac = [[one, z, z], [A1, one, z], [b, a, one]]          # rows: dX, dY, dZ in (da, db, dc)
g = [[sum((Jac[k][i] * Jac[k][j] for k in range(3)), LP()) for j in range(3)] for i in range(3)]
Jinv = [[one, z, z], [-A1, one, z], [a * A1 - b, -a, one]]
for i in range(3):
    for j in range(3):
        assert sum((Jinv[i][k] * Jac[k][j] for k in range(3)), LP()) == (1 if i == j else 0)
ginv = [[sum((Jinv[i][k] * Jinv[j][k] for k in range(3)), LP()) for j in range(3)] for i in range(3)]
G, Rm, Ric = riemann(g, ginv)
rules = {("a", (1, 0, 0)): one, ("a", (2, 0, 0)): z, ("a", (3, 0, 0)): z, ("b", (0, 1, 0)): one, ("b", (0, 2, 0)): z, ("b", (0, 3, 0)): z}
print("flat, off-diagonal, arbitrary A(a):", all(Ric[i][j].subs(rules).iszero() for i in range(3) for j in range(3)))
# a non-flat check: g = dx^2 + dy^2 + e^{2 h(x)} dz^2 has Ric_xx = -(h'' + h'^2)
DEPENDS.clear(); EXPOF.clear()
declare("h", (1, 0, 0)); EXPOF["H"] = ("h", Fraction(1)); H = J("H")
g = [[one, z, z], [z, one, z], [z, z, H * H]]; ginv = [[one, z, z], [z, one, z], [z, z, H**-2]]
G, Rm, Ric = riemann(g, ginv)
print("warped: Ric_xx =", Ric[0][0], "  (expected -(h'' + h'^2))")
