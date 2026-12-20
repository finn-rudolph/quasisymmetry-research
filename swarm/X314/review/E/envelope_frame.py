"""Sub-referee E, X314: independent check of the frame identities of envelope.md (Prop. 13) §2-3.

Independent of the lane's envelope_check.py: everything is computed from Cartesian
derivatives in the meridional plane (x = r, y = z), with a generic level function t(x,y),
a generic profile Q = Phi(t), and generic sheet data.  The two sheets are
v_pm = a N + (m +- h) T with a = 1/|grad t| (unit rate of t along every sheet),
m = (T a)/d (this enforces the difference of the two normal equations, i.e. (3)),
and h arbitrary.  The Newton residual of a velocity field v is
    Res(v) = (v.grad) v - grad Q - (F - |v|^2) e_r / r,   F = 2 (Phi(t) - p_S),
which is the meridional part of (1) with l^2 = r^2 (F - |v|^2).
Each claimed identity is checked to hold exactly up to explicit linear combinations of
the residuals E = N.Res, G = T.Res of the two sheets (so it holds when both sheets solve
Newton).  Evaluation at random rational points with 60 digits.
"""
import sys
import random
import sympy as sp

x, y = sp.symbols("x y", real=True)
DIG = 60


def grad(f):
    return sp.Matrix([sp.diff(f, x), sp.diff(f, y)])


def ddir(V, f):
    return (V.T * grad(f))[0]


def cov(V, W):  # (V.grad) W for a vector field W
    return sp.Matrix([ddir(V, W[0]), ddir(V, W[1])])


def dot(U, W):
    return (U.T * W)[0]


def main():
    tt = x + y / 3 + x**2 / 7 - x * y / 5 + y**3 / 11 + x**2 * y / 13
    s = sp.Symbol("s")
    Phi = sp.Rational(2) + s / 2 + s**2 / 3 + s**3 / 13
    pS = sp.Rational(1, 5)
    Q = Phi.subs(s, tt)
    F = 2 * (Q - pS)
    Fdot = 2 * sp.diff(Phi, s).subs(s, tt)          # dF/dt as a function of position
    gt = grad(tt)
    nrm = sp.sqrt(dot(gt, gt))
    N = gt / nrm
    T = sp.Matrix([-N[1], N[0]])
    a = 1 / nrm
    er = sp.Matrix([1, 0])
    k = dot(cov(T, N), T)
    kap = N[0] / x
    mu = T[0] / x
    d = k - kap
    Ta = ddir(T, a)
    m = Ta / d
    h = sp.Rational(1, 3) + x / 5 - y**2 / 7 + x * y / 17
    H = h**2
    P = Fdot / (2 * a**2)
    V = a * N + m * T

    def Res(w):
        v = a * N + w * T
        return cov(v, v) - grad(Q) - (F - dot(v, v)) * er / x

    wp, wm = m + h, m - h
    Rp, Rm = Res(wp), Res(wm)
    Ep, Em = dot(N, Rp), dot(N, Rm)
    Gp, Gm = dot(T, Rp), dot(T, Rm)

    def E_formula(w):  # (2): LHS - RHS
        return a * ddir(N, a) + 2 * w * Ta - d * w**2 - kap * (F - a**2) - Fdot / (2 * a)

    R4a = ddir(V, a) - (P * a + kap * (F - a**2) + d * H)
    R4b = ddir(V, m) - (-a * kap * m + mu * (F - a**2 - m**2 - H) - ddir(T, H) / 2)
    bdot_b = a * k + ddir(T, m)
    R4c = ddir(V, H) + 2 * H * (bdot_b + 2 * mu * m)
    checks = {
        "(2) normal equation = N.Res (+ sheet)": Ep - E_formula(wp),
        "(2) normal equation = N.Res (- sheet)": Em - E_formula(wm),
        "(3) Ta = d m makes E+ = E-": Ep - Em,
        "(4) a-dot residual = (E+ + E-)/2": R4a - (Ep + Em) / 2,
        "(4) m-dot residual = (G+ + G-)/2": R4b - (Gp + Gm) / 2,
        "(4) H-dot residual = h (G+ - G-)": R4c - h * (Gp - Gm),
        "kappa-dot = -a kappa^2": ddir(V, kap) + a * kap**2,
        "T kappa = mu d": ddir(T, kap) - mu * d,
        "d-dot = d(mu m - bdot/b - a kappa)": ddir(V, d) - d * (mu * m - bdot_b - a * kap),
        "N-dot = kappa m T (x)": cov(V, N)[0] - kap * m * T[0],
        "N-dot = kappa m T (y)": cov(V, N)[1] - kap * m * T[1],
        "[V,T] = -(bdot/b) T (x)": (cov(V, T) - cov(T, V))[0] + bdot_b * T[0],
        "[V,T] = -(bdot/b) T (y)": (cov(V, T) - cov(T, V))[1] + bdot_b * T[1],
        "commutator: d(Pm - 3/2 TH - mu H) - (Td) H = T(R4a) - d R4b":
            d * (P * m - sp.Rational(3, 2) * ddir(T, H) - mu * H) - ddir(T, d) * H
            - ddir(T, R4a) + d * R4b,
    }
    acc = cov(V, V) - (a * P * N + (F - a**2 - m**2) * er / x + H * (d * N - mu * T)
                       - ddir(T, H) / 2 * T) - R4a * N - R4b * T
    checks["mean acceleration (x)"] = acc[0]
    checks["mean acceleration (y)"] = acc[1]
    # l^2 along the mean flow on a fold (H = 0, TH = P m / c) is checked by the lane;
    # here the general identity without H = 0:
    l2 = x**2 * (F - a**2 - m**2)
    l2dot_formula = (2 * x**2 * (a * kap + mu * m) * (F - a**2 - m**2)
                     + x**2 * (2 * a**2 * P
                               - 2 * a * (P * a + kap * (F - a**2) + d * H + R4a)
                               - 2 * m * (-a * kap * m + mu * (F - a**2 - m**2 - H)
                                          - ddir(T, H) / 2 + R4b)))
    checks["l^2-dot along mean flow"] = ddir(V, l2) - l2dot_formula
    checks["r-dot/r = a kappa + mu m"] = ddir(V, x) / x - (a * kap + mu * m)
    random.seed(314)
    pts = [(sp.Rational(random.randint(80, 140), 100), sp.Rational(random.randint(-30, 30), 100))
           for _ in range(3)]
    worst = 0
    for name, expr in checks.items():
        vals = []
        for (px, py) in pts:
            vals.append(abs(sp.N(expr.subs({x: px, y: py}), DIG)))
        mx = max(vals)
        worst = max(worst, mx)
        status = "passed" if mx < sp.Float(10) ** (-45) else "FAILED"
        print(f"{name}: max |residual| = {sp.N(mx, 3)} {status}")
    # sanity: the combinations are nontrivial (residuals themselves are not zero)
    for (px, py) in pts[:1]:
        print("sanity |E+| =", sp.N(abs(Ep.subs({x: px, y: py})), 5),
              " |G+| =", sp.N(abs(Gp.subs({x: px, y: py})), 5),
              " |R4b| =", sp.N(abs(R4b.subs({x: px, y: py})), 5))
    if worst < sp.Float(10) ** (-45):
        print("All frame identities hold up to the stated residual combinations (60 digits).")
    else:
        print("Some identity FAILED")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
