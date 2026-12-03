"""Compute the ambient Ricci tensor at marked regular points in the two sharpness shells."""
import sympy as sp


def ric_at(metric, xyz, point):
    """Christoffel formula, evaluating the metric derivatives before inverting the matrix."""
    def at(matrix):
        return matrix.subs(point, simultaneous=True).applyfunc(sp.simplify)
    g = at(metric)
    gi = g.inv()
    dg = [at(metric.diff(x)) for x in xyz]
    ddg = [[at(metric.diff(x, y)) for y in xyz] for x in xyz]
    dgi = [-gi * matrix * gi for matrix in dg]

    def christoffel(k, i, j):
        return sum(gi[k, h]*(dg[i][h, j]+dg[j][h, i]-dg[h][i, j]) for h in range(3))/2

    def derivative(n, k, i, j):
        return sum(dgi[n][k, h]*(dg[i][h, j]+dg[j][h, i]-dg[h][i, j])
                   + gi[k, h]*(ddg[n][i][h, j]+ddg[n][j][h, i]-ddg[n][h][i, j])
                   for h in range(3))/2

    R = sp.Matrix(3, 3, lambda i, j: sum(derivative(k, k, i, j) - derivative(j, k, i, k)
                  + sum(christoffel(k, k, h)*christoffel(h, i, j)
                        - christoffel(k, j, h)*christoffel(h, i, k) for h in range(3)) for k in range(3)))
    return R.applyfunc(sp.simplify)


def run(which):
    I, u, t = xyz = sp.symbols("I u t", real=True)
    eps = sp.Rational(1, 2) + I
    if which == 1:
        mean = 2 + I/4
        b = mean + eps*sp.cos(u)
        lsq = 1/b
        Nsq = lsq
        Pp = -sp.sqrt(mean**2-eps**2)/4
        mode = lsq*sp.cos(t-u)
    else:
        N = 1 + eps*sp.cos(u)
        b = 1/N
        lsq = 1
        Nsq = N**2
        Pp = -eps/(1-eps**2)**sp.Rational(3, 2)
        mode = N**3*sp.cos(t-u-eps*sp.sin(u))
    # At u=0 the integrand e_u is even, so this expression has exactly the
    # same derivatives through order two there as the specified primitive.
    e = u*(b.diff(I) + Pp/b).subs(u, 0)
    Au = e/b + mode
    At = -b*mode
    g = sp.Matrix([[Nsq+Au**2+lsq*At**2, Au, lsq*At],
                   [Au, 1, 0], [lsq*At, 0, lsq]])
    point = {I: sp.Rational(1, 8), t: sp.pi/4, u: 0}
    R = ric_at(g, xyz, point)
    normal = (sp.Matrix([1, -Au, -At])/sp.sqrt(Nsq)).subs(point)
    mixed = [sp.simplify((normal.T*R)[i]) for i in (1, 2)]
    assert mixed[2-which] == 0, (which, mixed)
    assert mixed[which-1] != 0, (which, mixed)
    print(f"Shell {which}: Ric(nu,du-vector), Ric(nu,dt-vector) = {mixed}")


if __name__ == "__main__":
    run(1)
    run(2)
    print("ALL CHECKS PASSED")
