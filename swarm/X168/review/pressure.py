"""Independent test of the two kernel pivots via the Cartesian pressure residual.

Fill one meridional jet with smooth test functions in an angular eigenmode.
The eigenmode is assigned from the start, never computed by a recursion.
Use tracings of the Cartesian (2)-(4) directly, retaining the second transport
error r even when its value, gradient and Hessian vanish. See audit.md.
"""
import sympy as sp

r, y, l = sp.symbols('rho y l')
A, F = sp.symbols('A F')
s30, s21, s12, s03, z30, z21, z12, z03 = sp.symbols('s30 s21 s12 s03 z30 z21 z12 z03')


def cubic(a, b, c, d):
    x = r - 1
    return a*x**3/6 + b*x**2*y/2 + c*x*y**2/2 + d*y**3/6


S = cubic(s30, s21, s12, s03)
Z = cubic(z30, z21, z12, z03)
B = sp.Matrix([S, 1/r, Z])
C = sp.Matrix([-r**-3, 0, 0])
turn = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
# Scalar angular derivative on the mode is l. Include the connection on vectors.
def jacobian(field, angular):
    return sp.Matrix.hstack(field.diff(r), (angular*field + turn*field)/r, field.diff(y))


def grad(u):
    return sp.Matrix([u.diff(r), l*u/r, u.diff(y)])


def D(u):
    return B.dot(grad(u))


def lap(u):
    return u.diff(r, 2) + u.diff(r)/r + u.diff(y, 2) + l**2*u/r**2


h = 1+l**2
a = r**h*(A*(1-h*l**2*y**2/2) + l**2*F*(y-h*l**2*y**3/6))
f = r*a.diff(y)/l**2
u = -a/r**3
U = sp.Matrix([a, -r*(S*a+Z*f), f])
M = jacobian(B, 0)
# Solve DU - M U = V - u K in meridional slots. The V_phi pairing
# uses the exact field strength. Only magnetic background jets that
# enter the two residuals below are needed.
V0 = jacobian(U, l)*B - M*U
V = sp.Matrix([V0[0], -r*(U.dot(grad(B.dot(B)).subs(l, 0))/2
                         + S*V0[0] + Z*V0[2]), V0[2]])
Q = 2*jacobian(C, 0)*B
e = lap(u) + 2*(M*jacobian(V, l)).trace()
# G = grad D^2 H vanishes through degree three.
defect = D(D(u)) - Q.dot(V) + C.dot(grad(u))


def jet(expr, i, j):
    # Take the requested derivatives before restricting to the support.
    # Evaluating in one variable before differentiating in the other is exact.
    result = expr.diff(y, j).subs(y, 0).diff(r, i).subs(r, 1)
    return sp.factor(result)


def require_zero(value, label):
    if sp.expand(value) != 0:
        raise ArithmeticError((label, sp.factor(value)))


for i, j in [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]:
    require_zero(jet(defect, i, j), ("second transport", i, j))
require_zero(jet(e, 0, 0), "trace constant")
require_zero(jet(e, 0, 1), "trace vertical")
radial = jet(e, 1, 0)
require_zero(radial - 2*l**2*h*A, "radial pivot")
print("First radial derivative of (4) =", radial, flush=True)
# At A=0 the trace and its linear jet vanish. Thus D^2 e is lower.
# De_5 - e_6 = Delta(defect) - C.grad(e) modulo terms of order >= 2.
# Delta(defect) has no contribution from its lower cylindrical terms.
mixed = jet(e, 1, 1).subs(A, 0)
lap_defect_y = (jet(defect, 2, 1) + jet(defect, 0, 3)).subs(A, 0)
vertical = sp.factor(mixed + lap_defect_y)
print("Mixed derivative of (4) on test extension =", mixed)
print("Vertical derivative of Laplacian of second transport defect =", lap_defect_y)
print("Negative vertical derivative of reduced Cartesian (6) =", vertical)
require_zero(vertical - 2*h*F*(l**4+l*(s12-z03)), "vertical pivot")
print("PASS for symbolic l, both initial values and arbitrary real meridional cubics")
