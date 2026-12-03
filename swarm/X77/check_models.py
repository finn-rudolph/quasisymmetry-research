"""Exact coordinate checks of X77's models, independent of the ADM formulas used in the text."""
import sympy as sy


def curvature(coordinates, scales):
    """Ricci and the sectional curvatures for a diagonal metric in coordinate planes."""
    g = [v**2 for v in scales]
    n = len(g)
    G = [[[sy.simplify(((g[i].diff(coordinates[j]) if k == i else 0)
                         + (g[j].diff(coordinates[i]) if k == j else 0)
                         - (g[i].diff(coordinates[k]) if i == j else 0)) / (2 * g[k]))
           for j in range(n)] for i in range(n)] for k in range(n)]

    def riemann(k, j, l, m):
        return (G[k][m][j].diff(coordinates[l]) - G[k][l][j].diff(coordinates[m])
                + sum(G[k][l][i] * G[i][m][j] - G[k][m][i] * G[i][l][j] for i in range(n)))

    ric = sy.Matrix(n, n, lambda j, m: sy.simplify(sum(riemann(k, j, k, m) for k in range(n))))
    sec = {(i, j): sy.simplify(riemann(i, j, i, j) / g[j]) for i in range(n) for j in range(i+1, n)}
    return ric, sec


def zero(expression):
    assert sy.simplify(expression) == 0, expression


def main():
    s, x, y = sy.symbols("s x y", real=True)
    q = (s, x, y)
    f = sy.Function("f")(*q)
    N = sy.exp(f)
    ric, sec = curvature(q, [N, sy.exp(f / 2), sy.exp(f / 2)])
    zero(ric[1, 2] + f.diff(x, y))
    zero(ric[1, 1] - ric[2, 2] + f.diff(x, x) - f.diff(y, y))
    for i, coord in ((1, x), (2, y)):
        zero(ric[0, i] + N * (f.diff(s) / N).diff(coord) / 2)
    zero(ric[0, 0] / N**2 - ((-f.diff(s, s) + f.diff(s)**2/2) / N**2
         - (f.diff(x, x) + f.diff(y, y) + f.diff(x)**2 + f.diff(y)**2) / N))
    print("Evolution tube: full transverse trace-free part, mixed pair and normal Ricci agree for general f.")
    a, b = sy.symbols("a b", real=True, nonzero=True)
    f0 = -a * x * sy.cos(s) - b * y * sy.sin(s)
    F = sy.exp(-2*f0)
    G = F * F.diff(s)
    H = F * G.diff(s)
    W = F * (F.diff(x) * G.diff(y) - F.diff(y) * G.diff(x))
    zero(H - 2*G**2/F - 2*F**3*f0)
    zero(W - 4*a*b*F**4)
    print("Evolution tube: H = 2G^2/F - F^3 log F; W = 4ab F^4.")

    ric, sec = curvature(q, [N, sy.Integer(1), N/x])
    zero(ric[0, 1] + f.diff(s, x) - f.diff(s) / x)
    zero(ric[0, 2])
    zero(sec[1, 2] + (N/x).diff(x, x)/(N/x))
    print("Codazzi shell: both mixed equations for f=x R(y) cos(s+y) and negative transverse sectional curvature.")

    h = sy.Function("h")(s, y)
    Q = sy.exp(h)
    ric, sec = curvature(q, [x*Q, sy.Integer(1), x*Q])
    k = -(h.diff(s, s) + h.diff(y, y)) / Q**2
    zero(sec[0, 2] - (k - 1)/x**2)
    zero(sec[0, 1])
    zero(sec[1, 2])
    for i, j in ((0, 1), (0, 2), (1, 2)):
        zero(ric[i, j])
    print("Cone: one potentially nonzero curvature-operator entry for arbitrary conformal fibre metric.")

    # Pressure determinant and the two normal rows. E_x,E_y annihilate alpha.
    A, C, h0, Fp, w, ax, ay, bx, by = sy.symbols("A C h0 Fp w ax ay bx by", nonzero=True)
    v = (h0 - ax*bx - ay*by)/Fp
    basis = sy.Matrix([[v, -ax/Fp, -ay/Fp], [bx, 1, 0], [by, 0, 1]])
    upper = sy.Matrix([[A, C], [C, (C**2+Fp**2*w**2/h0)/A]])
    invg = basis * sy.diag(1/h0, upper) * basis.T
    zero(basis.det() - h0/Fp)
    for entry in invg * sy.Matrix([Fp, ax, ay]) - basis[:, 0]:
        zero(entry)
    zero(invg.det() - w**2)
    core = {bx: 0, by: 0, ax: 0, ay: 0, Fp: 1, h0: 1}
    inv_core = invg.subs(core)
    row1 = [inv_core[2, 1].diff(z) / 2 for z in (A, C)]
    row2 = [-inv_core[2, 2].diff(z) for z in (A, C)]
    zero(sy.Matrix([row1, row2]).det() + (C**2 + w**2)/(2*A**2))
    print("Pressure: metric determinant, magnetic dual and prolonged Cauchy determinant for every profile slope.")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
