"""Referee check of X59's flux identity (5) and jet structure (1), independent of the lane's check.py.

Route: the space curve is given by (kappa(s), tau(s)) as exact power series at s = 0. The first equation (I constant)
is solved for kappa'' as an ODE (kappa'(0) != 0) by Picard iteration on truncated series with rational coefficients;
m = m0 + int 2 tau / kappa^2. Then p = kappa'/kappa + i tau and its derivatives are series, and
w Im(Phat) - 8 J' is evaluated as a series. It must vanish on solutions (on-shell), for random rational data.
The lane's off-shell form (w Im Phat - 8 J' = u[-16 y H'' + 32 (x y - y') H' + (16 Z - 24 y'') H]) is checked
separately on random polynomial curves that do not solve the first equation. Negative controls must fail.
"""
import random
import sys
import time
from fractions import Fraction as Fr

import sympy as sp

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import CONSTS, P, Q, X, Y, aF, aFF, aFFF, aG, dFG, dGG, eta, load_phat, m, re_im_xy, u  # noqa: E402
from tps import S  # noqa: E402

t0 = time.time()
phat = load_phat()
print("terms of Phat:", len(phat.as_ordered_terms()))

# ---- (1) jet structure ----
assert sp.expand(phat.diff(P[4]) - 8 * u**2 * Q[0]) == 0
assert phat.diff(Q[4]) == 0
low = P[:3] + Q[:3]
rest = sp.expand(phat.xreplace({s: 0 for s in low}) - 2 * u * P[3])
assert not rest.has(*(P + Q)), rest
# every other monomial has a factor p_j or q_j with j <= 2
for t in sp.Add.make_args(sp.expand(phat - 2 * u * P[3] - rest)):
    assert t.has(*low), t
print("(1) jet structure: d/dp4 = 8u^2 q0, d/dq4 = 0, Phat = 2u p3 + jet-free + sum(factor p_j or q_j, j<=2): OK")

re_phat, im_phat = re_im_xy(phat)
jetvars = list(X) + list(Y) + [u, m]


def make_eval(expr, values):
    """Return a function evaluating the polynomial expr (in jets, u, m) on series."""
    e = sp.expand(expr.subs(values))
    poly = sp.Poly(e, *jetvars)
    terms = [(mon, Fr(int(sp.fraction(c)[0]), int(sp.fraction(c)[1]))) for mon, c in poly.terms()]

    def ev(series):  # series: dict sym -> S
        cache = {}

        def pw(i, k):
            if (i, k) not in cache:
                cache[(i, k)] = series[jetvars[i]] ** k
            return cache[(i, k)]

        n = min(sv.n for sv in series.values())
        acc = S.const(0, n)
        for mon, c in terms:
            t = S.const(c, n)
            for i, k in enumerate(mon):
                if k:
                    t = t * pw(i, k)
            acc = acc + t
        return acc

    return ev


def rnd(a=-3, b=3, den=7):
    while True:
        r = Fr(random.randint(a * den, b * den), random.randint(1, den))
        if r != 0:
            return r


def solve_first_equation(k0, k1, m0, tau, C, cF, cG, N):
    """kappa as series to order N solving u(|p|^2)' + x/2 - cF m - cG (m^2+u^2)/2 = C."""
    kap = S([k0, k1], N)
    for _ in range(N + 3):
        u_ = (kap * kap).inv()
        m_ = (2 * tau * u_).integ(m0).trunc(N)
        kp = kap.d()
        x = kp / kap.trunc(N - 1)
        rhs = (C + cF * m_ + cG * (m_ * m_ + u_ * u_) / 2 - 2 * u_ * tau * tau.d() - x / 2)
        kpp = kap.trunc(N - 1) * (x * x + rhs / (2 * u_.trunc(N - 1) * x))
        new = kpp.integ(k1).integ(k0).trunc(N)
        if new.c == kap.c:
            break
        kap = new
    else:
        raise RuntimeError("Picard iteration did not reach a fixed point")
    return kap


def build(kap, tau, m0, N):
    """Series of jets x_j, y_j, u, m, and the auxiliary quantities."""
    u_ = (kap * kap).inv()
    w_ = kap * kap
    m_ = (2 * tau * u_).integ(m0).trunc(N)
    x = kap.d() / kap.trunc(N - 1)
    xs, ys = [x], [tau.trunc(N - 1)]
    for j in range(1, 5):
        xs.append(xs[-1].d())
        ys.append(ys[-1].d())
    return xs, ys, u_, w_, m_


def J_series(xs, ys, u_, w_, m_, C, c):
    x, y, x1, y1 = xs[0], ys[0], xs[1], ys[1]
    R = x * x + y * y
    E = R + w_ / 4
    Z = x * y1 - y * x1
    Sq = Z + (E + R) * y
    V = C + c["aF"] * m_
    J = (u_ * Sq.d().d() - 3 * V * (y1 + 2 * x * y)
         + c["aF"] * u_ * (3 * x1 + (x * x - c["k11"] * y * y) / 2)
         + c["dFG"] * m_ + c["dGG"] * (m_ * m_ + u_ * u_) / 2)
    return J, E, Z, V


random.seed(20261201)
N = 13
results = []
for trial in range(4):
    c = dict(aF=rnd(), dFG=rnd(), dGG=rnd(), eta=rnd(), aFF=rnd(), aFFF=rnd(), k11=Fr(11))
    C = rnd()
    k0 = Fr(random.randint(5, 20), random.randint(5, 10))
    k1 = rnd(-1, 1, 5)
    m0 = rnd()
    tau = S([rnd(-1, 1, 5) for _ in range(N + 2)], N + 1)
    kap = solve_first_equation(k0, k1, m0, tau, C, c["aF"], 0, N)
    xs, ys, u_, w_, m_ = build(kap, tau, m0, N)
    # residual of the first equation (on-shell check)
    x, y = xs[0], ys[0]
    Ival = u_ * (2 * x * xs[1] + 2 * y * ys[1]) + x / 2 - c["aF"] * m_ - C
    assert Ival.trunc(N - 3).is_zero(), "first equation not solved"
    vals = {aF: sp.Rational(c["aF"].numerator, c["aF"].denominator), aG: 0,
            dFG: sp.Rational(c["dFG"].numerator, c["dFG"].denominator),
            dGG: sp.Rational(c["dGG"].numerator, c["dGG"].denominator),
            eta: sp.Rational(c["eta"].numerator, c["eta"].denominator),
            aFF: sp.Rational(c["aFF"].numerator, c["aFF"].denominator),
            aFFF: sp.Rational(c["aFFF"].numerator, c["aFFF"].denominator)}
    ev_im = make_eval(im_phat, vals)
    ser = {**{X[j]: xs[j] for j in range(5)}, **{Y[j]: ys[j] for j in range(5)}, u: u_, m: m_}
    wIm = w_ * ev_im(ser)
    J, E, Z, V = J_series(xs, ys, u_, w_, m_, C, c)
    diff = wIm - 8 * J.d()
    order = diff.n
    ok = diff.is_zero()
    # negative control: 11 -> 12 in J
    c2 = dict(c, k11=Fr(12))
    J2 = J_series(xs, ys, u_, w_, m_, C, c2)[0]
    bad = (wIm - 8 * J2.d()).is_zero()
    # the value of w Im Phat itself is nonzero (so the check is not vacuous)
    nonvac = not wIm.is_zero()
    results.append((ok, bad, nonvac, order))
    print(f"on-shell trial {trial}: w Im Phat - 8 J' = 0 through s^{order}: {ok}; "
          f"control (11->12) vanishes: {bad}; w Im Phat nonzero: {nonvac}")
    assert ok and not bad and nonvac

# ---- off-shell: the lane's explicit form with H = E' - w V ----
for trial in range(3):
    c = dict(aF=rnd(), dFG=rnd(), dGG=rnd(), eta=rnd(), aFF=rnd(), aFFF=rnd(), k11=Fr(11))
    C = rnd()
    N = 12
    kap = S([Fr(random.randint(5, 20), random.randint(5, 10))] + [rnd(-1, 1, 5) for _ in range(N)], N)
    tau = S([rnd(-1, 1, 5) for _ in range(N + 2)], N + 1)
    m0 = rnd()
    xs, ys, u_, w_, m_ = build(kap, tau, m0, N)
    vals = {aF: sp.Rational(c["aF"].numerator, c["aF"].denominator), aG: 0,
            dFG: sp.Rational(c["dFG"].numerator, c["dFG"].denominator),
            dGG: sp.Rational(c["dGG"].numerator, c["dGG"].denominator),
            eta: 0, aFF: 0, aFFF: 0}
    ev_im = make_eval(im_phat, vals)
    ser = {**{X[j]: xs[j] for j in range(5)}, **{Y[j]: ys[j] for j in range(5)}, u: u_, m: m_}
    wIm = w_ * ev_im(ser)
    J, E, Z, V = J_series(xs, ys, u_, w_, m_, C, c)
    H = E.d() - w_.trunc(E.n - 1) * V.trunc(E.n - 1)
    y = ys[0]
    resid = u_ * (-16 * y * H.d().d() + 32 * (xs[0] * y - ys[1]) * H.d() + (16 * Z - 24 * ys[2]) * H)
    d1 = wIm - 8 * J.d()
    ok = (d1 - resid).is_zero()
    offshell_nonzero = not d1.is_zero()
    print(f"off-shell trial {trial}: w Im Phat - 8J' = lane's H-combination: {ok}; "
          f"(and it is nonzero off-shell: {offshell_nonzero})")
    assert ok and offshell_nonzero

print(f"done in {time.time() - t0:.1f} s")
