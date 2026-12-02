"""Exact linear algebra helpers: Jacobians from the referee engine, sympy matrices."""
import sympy as sp
from fractions import Fraction as Fr
from engine import CQ, directional


def to_sp(c):
    return sp.Rational(c.re.numerator, c.re.denominator) + sp.I * sp.Rational(c.im.numerator, c.im.denominator)


def jacobian(H, x0, w, consts, extra_fns=()):
    """L (7x7), dXi (1x7), value of field, Xi, and gradients of extra functions of (x, extra)."""
    cols, dxi, dex = [], [], {name: [] for name, _ in extra_fns}
    I = CQ(0, 1)
    for i in range(7):
        v = [CQ(1) if j == i else CQ(0) for j in range(7)]
        f, Xi, ex = directional(H, x0, v, w, consts, CQ(0), CQ(1), I, order=1)
        cols.append([to_sp(fj.c[1]) for fj in f])
        dxi.append(to_sp(Xi.c[1]))
        for name, fn in extra_fns:
            dex[name].append(to_sp(fn(f, Xi, ex).c[1]))
        f0 = [to_sp(fj.c[0]) for fj in f]
        xi0 = to_sp(Xi.c[0])
    L = sp.Matrix(cols).T
    return L, sp.Matrix([dxi]), f0, xi0, {k: sp.Matrix([v]) for k, v in dex.items()}


from engine import Jet, reduced_field


def aug_jacobian(H, x0, w, consts, cnames):
    """Jacobian of (field, Xi) in (state, constants cnames), exact; returns F0, Xi0, J_field (7 x n), J_Xi (1 x n), and
    the taus (value, gradient)."""
    I = CQ(0, 1)
    n = 7 + len(cnames)
    cols, dxi, dtau = [], [], []
    for i in range(n):
        one = Jet([CQ(1), CQ(0)])
        xs = [Jet([x0[j], CQ(1) if i == j else CQ(0)]) for j in range(7)]
        cs = {}
        for name, val in consts.items():
            cs[name] = Jet([val, CQ(1) if (name in cnames and 7 + cnames.index(name) == i) else CQ(0)])
        f, Xi, ex = reduced_field(H, xs, one * w, cs, one, one * I)
        cols.append([to_sp(fj.c[1]) for fj in f])
        dxi.append(to_sp(Xi.c[1]))
        dtau.append(to_sp(ex["tau"].c[1]))
    f0 = sp.Matrix([to_sp(fj.c[0]) for fj in f])
    return f0, to_sp(Xi.c[0]), sp.Matrix(cols).T, sp.Matrix([dxi]), to_sp(ex["tau"].c[0]), sp.Matrix([dtau])


def stationary(H, x0, w, consts, cnames):
    """Solve field = 0 for the constants cnames (field affine in them; verified exactly)."""
    f0, _, Jf, _, _, _ = aug_jacobian(H, x0, w, consts, cnames)
    Jc = Jf[:, 7:]
    sol = Jc.solve_least_squares(-f0) if Jc.rows != Jc.cols else Jc.solve(-f0)
    new = dict(consts)
    for name, s in zip(cnames, sol):
        s = sp.nsimplify(s)
        assert s.is_rational, s
        new[name] = new[name] + CQ(R(s.p, s.q))
    f1, *_ = aug_jacobian(H, x0, w, new, [])
    assert all(v == 0 for v in f1), f1
    return new


from fractions import Fraction as R
