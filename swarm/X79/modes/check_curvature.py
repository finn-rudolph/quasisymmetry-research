"""Check the two matrix coefficients in the high-frequency axis calculation."""

import sympy as s


def zero(matrix):
    return all(s.expand(entry) == 0 for entry in matrix)


X, Y, A, H, D, k = s.symbols("X Y A H D k")
J = s.Matrix([[0, 1], [-1, 0]])
identity = s.eye(2)
e, f = identity[0, :], identity[1, :]
u, w = A * X + H * Y, H * X + D * Y


def bottom_from_top(px, qx, qy, source):
    # First curvature row: px_Y-qx_X + px*J − second(P) + source_top.
    return px.diff(Y) - qx.diff(X) + px * J + source[0, :]


def commutator(left, right):
    return left * right - right * left


# Construct both matrices directly from the three differential equations.
px = -u * (f + f) + 2 * w * e
qx = w * (f + f) + 2 * u * e
qy = -px
qx_matrix = qx.col_join(qy)
px_matrix = px.col_join(bottom_from_top(px, qx, qy, s.zeros(2)))
curvature = px_matrix.diff(Y) - qx_matrix.diff(X) + commutator(px_matrix, J)
expected = s.Matrix([[0, 0], [8 * H, 4 * (D - A)]])
assert zero(curvature - expected)
print("first curvature", expected)

round_shape = {A: k, D: k, H: 0}
u, w = u.subs(round_shape), w.subs(round_shape)
L, M = px_matrix.subs(round_shape), qx_matrix.subs(round_shape)
T1 = u * (M[0, :] + L[1, :]) - 2 * w * L[0, :]
U1 = -w * (M[0, :] + L[1, :]) + 2 * u * M[1, :]
N0 = (w ** 2 - u ** 2) * e - 2 * u * w * f
px = (1 - X) * e - T1 + N0.diff(X) + N0
qx = -X * f - U1 + N0.diff(Y) + N0 * J
qy = -px
Q2 = qx.col_join(qy)
P2 = px.col_join(bottom_from_top(px, qx, qy, commutator(L, M)))
curvature = P2.diff(Y) - Q2.diff(X) + commutator(P2, J) + commutator(L, M)
expected = s.Matrix([[0, 0], [-2, 0]])
assert zero(curvature - expected)
print("round second curvature", expected)
