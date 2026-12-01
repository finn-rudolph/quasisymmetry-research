"""Referee check (X59, turn 2): the real-part first integral (10)-(11) and the a_G = 0 balance behind (21),
on exact formal power-series solutions.

Independent of the lane's check.py / check_real.py:
- the polynomial is read from statements/degenerate_axis.md by the first referee's loader (review/common.py);
- solutions are generated as exact power series over Q of the ODE  "first equation" + "imaginary first integral
  J = c" (a vector field written here from the definitions), with random rational data;
- Phat, S, H, T, K, B are then evaluated from the series jets p^(j) obtained by differentiating the series, with the
  smooth definitions (H = 2E^2 + w^2/16 - |p' + 2iyp|^2), not from the lane's substitutions.

Checks, per trial:
  A (a_F = a_G = 0): E constant, S'' = w(c - d m - g q/2), Im Phat = 0, and Re(Phat)/8 - f/2 = K' with
    K = u T' - 2 c m + d q/2, T = u H - m S'.  Also: K' is not identically 0 (the real equation is a genuine extra
    condition), and a negative control fails.
  B (a_G = 0, a_F != 0): E' = w V, J = c, Im Phat = 0 and Re(Phat)/8 = f/2 + B' - 6V^2 + 3 a m V - 3/2 a^2 q
    - 3 a u^2 (S + 2 E y)  (the lane's balance behind (21)).
  C: symbolically, eta and aFF do not occur in Phat at a_F = a_G = 0, and the jet-free part of Phat there is 4 aFFF.
"""
import random
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "review"))
from common import P, Q, X, Y, CONSTS, aF, aG, dFG, dGG, eta, aFF, aFFF, load_phat, re_im_xy, u as U_, m as M_  # noqa: E402
from tps import S as Ser  # noqa: E402

N = 11  # series order


def compile_poly(expr, gens):
    poly = sp.Poly(sp.expand(expr), *gens)
    return [(Fr(int(sp.numer(c)), int(sp.denom(c))), monom) for monom, c in poly.terms()]


def eval_compiled(terms, gens, vals, n):
    out = Ser.const(0, n)
    for coeff, monom in terms:
        t = Ser.const(coeff, n)
        for g, e in zip(gens, monom):
            if e:
                t = t * (vals[g] ** e)
        out = out + t
    return out


def poly_eval(expr, gens, vals, n):
    """Evaluate a polynomial expression (rational coefficients) on series vals (dict gen -> Ser)."""
    poly = sp.Poly(sp.expand(expr), *gens)
    out = Ser.const(0, n)
    for monom, coeff in poly.terms():
        t = Ser.const(Fr(int(sp.numer(coeff)), int(sp.denom(coeff))), n)
        for g, e in zip(gens, monom):
            if e:
                t = t * (vals[g] ** e)
        out = out + t
    return out


def rat_eval(expr, gens, vals, n):
    num, den = sp.fraction(sp.together(expr))
    return poly_eval(num, gens, vals, n) / poly_eval(den, gens, vals, n)


# ---------------------------------------------------------------- vector field
xs, ys, ws, ms, bs, Bs = st = sp.symbols("x y w m b beta", real=True)
c_, d_, g_, a_, I_ = sp.symbols("c d g a Iconst", real=True)


def field(aval):
    """Vector field on (x, y, w, m, b, beta): p' = (i(b-2y) + wV/(2R)) p - w/4 (general solution of E' = wV with
    R > 0), w' = 2xw, m' = 2y/w, and b'' from J = c (a_G = 0)."""
    x, y, w, m, b, be = st
    u = 1 / w
    R = x**2 + y**2
    V = I_ + aval * m
    lam = w * V / (2 * R)
    h = b - 2 * y
    F = {x: -h * y + lam * x - w / 4, y: h * x + lam * y, w: 2 * x * w, m: 2 * y * u, b: be}

    def L(e):  # Lie derivative along x, y, w, m, b (b' = beta); the beta' component is added separately
        return sum(sp.diff(e, s) * F[s] for s in (x, y, w, m, b))

    q = m**2 + u**2
    S = R * b + w * y / 2
    # J = u S'' - 3V(y' + 2xy) + a u (3x' + (x^2 - 11 y^2)/2) + d m + g q/2 = c
    target_S2 = w * (c_ + 3 * V * (F[y] + 2 * x * y) - aval * u * (3 * F[x] + (x**2 - 11 * y**2) / 2)
                     - d_ * m - g_ * q / 2)
    # S'' = L(L(S)) + (terms in beta) ; S' = L(S) + R*beta ; S'' = L(L(S)+R*beta) + (dS'/dbeta) beta'
    S1 = L(S)  # contains R beta
    S2_wo = L(S1)  # S'' without the beta' contribution
    coef = sp.diff(S1, be)  # = R
    assert sp.simplify(coef - R) == 0
    F[be] = sp.together((target_S2 - S2_wo) / coef)
    return F


def solve_series(F, init, params, n):
    gens = list(st)
    vals = {s: Ser.const(init[s], n) for s in gens}
    comp = {}
    for s in gens:
        num, den = sp.fraction(sp.together(F[s].subs(params)))
        comp[s] = (compile_poly(num, gens), compile_poly(den, gens))
    for _ in range(n + 2):
        new = {}
        for s in gens:
            rhs = eval_compiled(comp[s][0], gens, vals, n) / eval_compiled(comp[s][1], gens, vals, n)
            new[s] = rhs.integ(init[s]).trunc(n)
        vals = new
    return vals


def rand_fr(lo=-3, hi=3, den=7):
    return Fr(random.randint(lo * den, hi * den), den)


def trial(aval, seed, phat_re, phat_im, control=False):
    random.seed(seed)
    params = {c_: rand_fr(), d_: rand_fr(), g_: rand_fr(), I_: (rand_fr() if aval != 0 else 0)}
    eta_v, aff_v, f_v = rand_fr(), rand_fr(), rand_fr()
    init = {xs: rand_fr(), ys: rand_fr(), ws: Fr(random.randint(5, 20), 7), ms: rand_fr(), bs: rand_fr(),
            Bs: rand_fr()}
    if init[xs] == 0 and init[ys] == 0:
        init[xs] = Fr(1)
    F = field(aval)
    sol = solve_series(F, init, {k: sp.Rational(v.numerator, v.denominator) for k, v in params.items()}, N)
    x, y, w, m = sol[xs], sol[ys], sol[ws], sol[ms]
    u = 1 / w
    # jets from the series
    xj, yj = [x], [y]
    for _ in range(4):
        xj.append(xj[-1].d())
        yj.append(yj[-1].d())
    n4 = N - 4
    vals = {X[j]: xj[j].trunc(n4) for j in range(5)}
    vals.update({Y[j]: yj[j].trunc(n4) for j in range(5)})
    vals[U_] = u.trunc(n4)
    vals[M_] = m.trunc(n4)
    cs = {aF: aval, aG: 0, dFG: params[d_], dGG: params[g_], eta: eta_v, aFF: aff_v, aFFF: f_v}
    gens = list(X) + list(Y) + [U_, M_]
    re = poly_eval(phat_re.subs({k: sp.Rational(v.numerator, v.denominator) if isinstance(v, Fr) else v
                                 for k, v in cs.items()}), gens, vals, n4)
    im = poly_eval(phat_im.subs({k: sp.Rational(v.numerator, v.denominator) if isinstance(v, Fr) else v
                                 for k, v in cs.items()}), gens, vals, n4)
    R = x * x + y * y
    E = R + w * Fr(1, 4)
    V = params[I_] + aval * m
    Z = x * y.d() - y * x.d()
    S = Z + (E + R) * y
    Sd = S.d()
    q = m * m + u * u
    H = 2 * E * E + w * w * Fr(1, 16) - (x.d() - 2 * y * y) ** 2 - (y.d() + 2 * x * y) ** 2
    c, d, g = params[c_], params[d_], params[g_]
    out = {}
    out["Im Phat = 0"] = im.is_zero()
    if aval == 0:
        out["E constant"] = E.d().is_zero()
        out["S'' = w(c - dm - g q/2)"] = (Sd.d() - w * (c - d * m - g * q * Fr(1, 2))).is_zero()
        T = u * H - m * Sd
        kc = 3 if control else 2
        K = u * T.d() - kc * c * m + d * q * Fr(1, 2)
        lhs = re * Fr(1, 8) - f_v * Fr(1, 2)
        out["Re(Phat)/8 - f/2 = K'"] = (lhs - K.d()).is_zero()
        out["K' not identically 0"] = not K.d().is_zero()
    else:
        a = aval
        out["E' = wV"] = (E.d() - w * V).is_zero()
        xd, yd = x.d(), y.d()
        Jv = (u * Sd.d() - 3 * V * (yd + 2 * x * y) + a * u * (3 * xd + (x * x - 11 * y * y) * Fr(1, 2))
              + d * m + g * q * Fr(1, 2))
        out["J = c"] = (Jv - c).is_zero()
        Bfl = (u * u * (H.d() - 2 * x * H - 2 * y * Sd) + u * u * (d + g * m) * Fr(1, 2) - 3 * c * m
               + 3 * d * m * m * Fr(1, 2) + g * m * m * m * Fr(1, 2)
               + u * V * (2 * xd - 4 * x * x + 2 * y * y + 6 * E) + a * u * u * (2 * yd - 6 * x * y)
               - 25 * a * m * Fr(1, 8))
        coef = 6 if not control else 5
        rhs = (f_v * Fr(1, 2) + Bfl.d() - coef * V * V + 3 * a * m * V - 3 * a * a * q * Fr(1, 2)
               - 3 * a * u * u * (S + 2 * E * y))
        out["Re(Phat)/8 = f/2 + B' - 6V^2 + 3amV - 3/2 a^2 q - 3a u^2(S+2Ey)"] = (re * Fr(1, 8) - rhs).is_zero()
    return out


def main():
    phat = load_phat()
    # C: symbolic structure at aF = aG = 0
    p0 = sp.expand(phat.subs({aF: 0, aG: 0}))
    print("C: eta, aFF absent at aF=aG=0:", not p0.has(eta) and not p0.has(aFF))
    jetfree = p0.subs({**{P[j]: 0 for j in range(5)}, **{Q[j]: 0 for j in range(5)}})
    print("C: jet-free part of Phat at aF=aG=0:", sp.simplify(jetfree))
    re, im = re_im_xy(phat)
    ok = True
    for seed in (1, 2, 3):
        res = trial(0, seed, re, im)
        print(f"A seed {seed}:", res)
        ok &= all(res.values())
    res = trial(0, 1, re, im, control=True)
    print("A negative control (2cm -> 3cm), must be False:", res["Re(Phat)/8 - f/2 = K'"])
    ok &= not res["Re(Phat)/8 - f/2 = K'"]
    for seed in (4, 5):
        res = trial(Fr(random.Random(seed).randint(1, 9), 5), seed, re, im)
        print(f"B seed {seed}:", res)
        ok &= all(res.values())
    res = trial(Fr(3, 5), 6, re, im, control=True)
    key = "Re(Phat)/8 = f/2 + B' - 6V^2 + 3amV - 3/2 a^2 q - 3a u^2(S+2Ey)"
    print("B negative control (6V^2 -> 5V^2), must be False:", res[key])
    ok &= not res[key]
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
