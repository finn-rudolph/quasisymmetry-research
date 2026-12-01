"""Referee check (X59, turn 2): local claims of result.md, by own expansions from the definitions.

1. Stops (l. 266-281): at p = 0 with E constant, the energy conditions, Phi = S'' = (A+E)D - BC,
   Psi + m Phi = C/6, and the jets in terms of h; at h = 0 the contradiction H'' = -2|p''|^2.
2. Algebraic theorem, pole analysis (l. 442-465), with generic subleading terms:
   - higher pole of omega (model D = (1 + delta/v) d/dv, v -> oo; w = C v^r (1 + e1/v + e2/v^2)):
     x ~ r/(2v), S ~ -w y/4, H ~ -3w^2/16 (H from its smooth definition), (Psi + m Phi)/w ~ -3r/(8v);
     at r = 4: Phi/w -> -15Y/2, and P(m) ~ -45/(4v) against the required -3/(2v);
   - zero of w at a holomorphic point of omega (D = d/dt, w = C t^n (1 + e1 t + e2 t^2)), n = 3, 4, 5:
     T = uH - m S' ~ E n (n-1) u / t^2, so T' has a pole of order n + 3 > n;
   - pole of w at a holomorphic point (w = C t^-n (1 + ...)), n = 3, 4: S'' has pole order 3n/2 + 2 > n.
3. The cubic identity T' + z S'' = P(z)/u - (2i/3) P'(z) on (10), and the gradient of log(|P|^2/u^3).
4. The force identities (l. 481-490): |F| = E, F' = b G', (gamma x F - G)' = b (gamma x G + t)' on the frame
   equations x' = (2y-b)y - w/4, y' = (b-2y)x.
"""
import sys

import sympy as sp

ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok &= bool(cond)


# ---------------------------------------------------------------- 1. stops
t = sp.symbols("t")
A, B, C, D, x3, y3, E, m0 = sp.symbols("A B C D x3 y3 E m0", real=True)
x = A * t + C * t**2 / 2 + x3 * t**3 / 6
y = B * t + D * t**2 / 2 + y3 * t**3 / 6
order = 5
w = sp.series(4 * E * sp.exp(sp.integrate(2 * x, t)), t, 0, order).removeO()
u = sp.series(1 / w, t, 0, order).removeO()
m = m0 + sp.integrate(sp.series(2 * u * y, t, 0, order).removeO(), t)
R = x**2 + y**2
energy = sp.expand(sp.series(R + w / 4 - E, t, 0, 4).removeO())
c2, c3 = energy.coeff(t, 2), energy.coeff(t, 3)
check("stop: t^2 energy condition is A(A+E)+B^2", sp.expand(c2 - (A * (A + E) + B**2)) == 0)
check("stop: t^3 energy condition is (3A+E)C+3BD (up to factor)",
      sp.simplify(c3 / ((3 * A + E) * C + 3 * B * D)).is_constant())
xd, yd = sp.diff(x, t), sp.diff(y, t)
Ssm = xd * 0 + (x * yd - y * xd) + (E + R) * y
Phi0 = sp.expand(sp.diff(Ssm, t, 2).subs(t, 0))
check("stop: Phi = (A+E)D - BC", sp.expand(Phi0 - ((A + E) * D - B * C)) == 0)
H = 2 * E**2 + w**2 / 16 - (xd - 2 * y**2) ** 2 - (yd + 2 * x * y) ** 2
T = u * H - m * sp.diff(Ssm, t)
Psi0 = sp.expand(sp.diff(T, t).subs(t, 0))
# use the t^3 energy condition to eliminate D (B != 0) or C
lhs = sp.expand(Psi0 + m0 * Phi0)
red = sp.simplify(lhs.subs(D, -(3 * A + E) * C / (3 * B)))
check("stop: Psi + m Phi = C/6 on the energy conditions", sp.simplify(red - C / 6) == 0)
h, Ph = sp.symbols("h Phi", real=True)
jets = {A: -h**2 * E / (1 + h**2), B: -h * E / (1 + h**2), C: 3 * h * Ph / E, D: Ph * (1 - 2 * h**2) / E}
check("stop: jets satisfy both energy conditions",
      sp.simplify(c2.subs(jets)) == 0 and sp.simplify(c3.subs(jets)) == 0)
check("stop: jets give Phi", sp.simplify(Phi0.subs(jets) - Ph) == 0)
check("stop: jets give 2E(Psi + m Phi)/Phi = h", sp.simplify((2 * E * (Psi0 + m0 * Phi0) / Phi0).subs(jets) - h) == 0)
check("stop: Im(conj p' p'') = 2 h^2 Phi", sp.simplify((A * D - B * C).subs(jets) - 2 * h**2 * Ph) == 0)
# h = 0: p' = 0, then H'' = -2|p''|^2 at the stop
H0 = H.subs({A: 0, B: 0})
check("stop: at p' = 0, H'' = -2|p''|^2", sp.simplify(sp.diff(H0, t, 2).subs(t, 0) + 2 * (C**2 + D**2)) == 0)

# ---------------------------------------------------------------- 2. pole analysis, generic numeric coefficients
# Coefficients are fixed generic rationals (C = -4 Y^2 so that Y is rational); exponents are integers after
# substituting s = sig^2 (half-integer powers). Leading terms are read from truncated Laurent series.
sig = sp.symbols("sigma", positive=True)
Yr, e1, e2, dl, Ev = sp.Rational(3, 2), sp.Rational(2, 7), sp.Rational(-5, 3), sp.Rational(4, 11), sp.Rational(13, 5)
Cc = -4 * Yr**2


def lead(expr, var, nmax=12):
    """(exponent, coefficient) of the lowest-order term of a Laurent polynomial/series in var."""
    e = sp.expand(sp.series(expr, var, 0, nmax).removeO())
    terms = sp.Add.make_args(e)

    best = None
    for t in terms:
        c, k = t.as_coeff_exponent(var)
        if c != 0 and (best is None or k < best[0]):
            best = (k, c)
    # collect all terms with that exponent
    k0 = best[0]
    coeff = sum(t.as_coeff_exponent(var)[0] for t in terms if t.as_coeff_exponent(var)[1] == k0)
    return k0, sp.nsimplify(coeff)


# 2a. higher pole of omega: v = 1/s = sig^-2, D = (1 + delta/v) d/dv = (1 + delta sig^2)(-sig^3/2) d/dsig
def Dv(f):
    return sp.expand((1 + dl * sig**2) * (-sig**3 / 2) * sp.diff(f, sig))


NN = 16
for r in (1, 3, 4, 5, 6):
    v = sig**-2
    wv = Cc * v**r * (1 + e1 / v + e2 / v**2)
    xv = sp.series(Dv(wv) / (2 * wv), sig, 0, NN).removeO()
    rad = sp.series(sp.expand((Ev - wv / 4 - xv**2) / (Yr**2 * v**r)), sig, 0, NN).removeO()
    yv = sp.expand(Yr * v ** sp.Rational(r, 2) * sp.series(sp.sqrt(rad), sig, 0, NN).removeO())
    Sv = sp.expand(xv * Dv(yv) - yv * Dv(xv) + (2 * Ev - wv / 4) * yv)
    Hv = sp.expand(2 * Ev**2 + wv**2 / 16 - (Dv(xv) - 2 * yv**2) ** 2 - (Dv(yv) + 2 * xv * yv) ** 2)
    uv = sp.series(1 / wv, sig, 0, NN + 4 * r).removeO()
    k, c = lead(xv, sig)
    check(f"pole r={r}: x ~ r/(2v)", k == 2 and c == sp.Rational(r, 2))
    k, c = lead(sp.expand(Sv * uv / yv), sig, NN)
    check(f"pole r={r}: S/(w y) -> -1/4", k == 0 and c == sp.Rational(-1, 4))
    k, c = lead(sp.expand(Hv * uv**2), sig, NN)
    check(f"pole r={r}: H/w^2 -> -3/16", k == 0 and c == sp.Rational(-3, 16))
    mprime = sp.expand(2 * yv * uv)
    PsimPhi_w = sp.expand((Dv(sp.expand(uv * Hv)) - mprime * Dv(Sv)) * uv)
    k, c = lead(PsimPhi_w, sig, NN)
    check(f"pole r={r}: (Psi + m Phi)/w ~ -3r/(8v)", k == 2 and c == sp.Rational(-3 * r, 8))
    if r == 4:
        k, c = lead(sp.expand(Dv(Dv(Sv)) * uv), sig, NN)
        check("pole r=4: Phi/w -> -15Y/2", k == 0 and c == -sp.Rational(15, 2) * Yr)
        km, cm = lead(mprime, sig, NN)  # Dm ~ cm sig^km = cm / v^2  ->  m - m* ~ -cm / v
        check("pole r=4: m - m* ~ -(2Y/C)/v", km == 4 and cm == 2 * Yr / Cc)
        check("pole r=4: v P(m) -> 3 (Phi/w) (-cm) = -45/4", sp.simplify(3 * c * (-cm) + sp.Rational(45, 4)) == 0)
        check("pole r=4: required -3r/8 = -3/2 differs from -45/4", sp.Rational(-3, 2) != sp.Rational(-45, 4))

# 2b. zero of w at a holomorphic point: D = d/dt, w = C t^n (1 + e1 t + e2 t^2); y = i x sqrt(1 - (E - w/4)/x^2)
t2 = sp.symbols("t", positive=True)
for n in (3, 4, 5):
    NN2 = n + 8
    wt = Cc * t2**n * (1 + e1 * t2 + e2 * t2**2)
    xt = sp.series(sp.diff(wt, t2) / (2 * wt), t2, 0, NN2).removeO()
    rad = sp.series(1 - (Ev - wt / 4) / xt**2, t2, 0, NN2).removeO()
    yt = sp.expand(sp.I * xt * sp.series(sp.sqrt(rad), t2, 0, NN2).removeO())
    ut = sp.series(1 / wt, t2, 0, NN2).removeO()
    mt = sp.integrate(sp.expand(sp.series(2 * ut * yt, t2, 0, NN2).removeO()), t2) + sp.Rational(7, 3)
    St = sp.expand(xt * sp.diff(yt, t2) - yt * sp.diff(xt, t2) + (2 * Ev - wt / 4) * yt)
    Ht = sp.expand(2 * Ev**2 + wt**2 / 16 - (sp.diff(xt, t2) - 2 * yt**2) ** 2 - (sp.diff(yt, t2) + 2 * xt * yt) ** 2)
    Tt = sp.expand(ut * Ht - mt * sp.diff(St, t2))
    k, c = lead(Tt, t2, NN2)
    check(f"w zero n={n}: T ~ E n(n-1)/(C t^(n+2))", k == -(n + 2) and sp.simplify(c - Ev * n * (n - 1) / Cc) == 0)

# 2c. pole of w at a holomorphic point: w = C t^-n (1 + e1 t + e2 t^2), n = 3, 4 (t = sig^2)
for n in (3, 4):
    NN3 = 14
    tt_ = sig**2
    wt = Cc * tt_**-n * (1 + e1 * tt_ + e2 * tt_**2)

    def Dt(f):
        return sp.expand(sp.diff(f, sig) / (2 * sig))

    xt = sp.series(Dt(wt) / (2 * wt), sig, 0, NN3).removeO()
    rad = sp.series(sp.expand((Ev - wt / 4 - xt**2) / (Yr**2 * tt_**-n)), sig, 0, NN3).removeO()
    yt = sp.expand(Yr * tt_ ** sp.Rational(-n, 2) * sp.series(sp.sqrt(rad), sig, 0, NN3).removeO())
    St = sp.expand(xt * Dt(yt) - yt * Dt(xt) + (2 * Ev - wt / 4) * yt)
    k, c = lead(Dt(Dt(St)), sig, NN3)
    check(f"w pole n={n}: S'' has pole order 3n/2 + 2 in t", k == -2 * (sp.Rational(3 * n, 2) + 2) and c != 0)

# ---------------------------------------------------------------- 3. cubic identity
mm, uu, kk, cc, dd, gg = sp.symbols("m u k c d g", real=True)
z = mm + sp.I * uu
qq = mm**2 + uu**2
Pz = lambda v: kk + 3 * cc * v - sp.Rational(3, 2) * dd * v**2 - gg * v**3 / 2  # noqa: E731
vv = sp.symbols("v")
Phi_ = (1 / uu) * (cc - dd * mm - gg * qq / 2)
Psi_ = (1 / uu) * (kk + 2 * cc * mm - dd * qq / 2)
lhs = Psi_ + z * Phi_
rhs = Pz(z) / uu - 2 * sp.I / 3 * sp.diff(Pz(vv), vv).subs(vv, z)
check("cubic identity T' + z S'' = P(z)/u - (2i/3) P'(z)", sp.simplify(sp.expand(lhs - rhs)) == 0)
Vfun = sp.log(Pz(z) * Pz(mm - sp.I * uu)) - 3 * sp.log(uu)
dz = (sp.diff(Vfun, mm) - sp.I * sp.diff(Vfun, uu)) / 2
check("d_z log(|P|^2/u^3) = (3i/2)(T' + z S'')/P(z)",
      sp.simplify(sp.expand(dz * Pz(z) - sp.Rational(3, 2) * sp.I * lhs)) == 0)

# ---------------------------------------------------------------- 4. force and torque
kap, X_, Y_, bb, E_ = sp.symbols("kappa x y b E", real=True)
wk = kap**2
# frame components (t, n, b) and derivatives along s using kappa' = kappa x, tau = y, and the frame equations
x1 = (2 * Y_ - bb) * Y_ - wk / 4
y1 = (bb - 2 * Y_) * X_
Erel = X_**2 + Y_**2 + wk / 4
Fv = sp.Matrix([wk / 2 - Erel, kap * X_, kap * Y_])
Gv = sp.Matrix([0, 0, kap])
check("|F|^2 = E^2", sp.simplify(Fv.dot(Fv) - Erel**2) == 0)


def dframe(vec, dvec):
    """d/ds of sum vec_i e_i with Frenet e' = [[0,k,0],[-k,0,tau],[0,-tau,0]] acting on (t, n, b)."""
    a, b_, c = vec
    return sp.Matrix([dvec[0] - kap * b_, dvec[1] + kap * a - Y_ * c, dvec[2] + Y_ * b_])


def dscal(f):  # d/ds of a function of (kappa, x, y, b), with b' = beta
    beta = sp.symbols("beta")
    return sp.diff(f, kap) * kap * X_ + sp.diff(f, X_) * x1 + sp.diff(f, Y_) * y1 + sp.diff(f, bb) * beta


Fd = dframe(Fv, [dscal(f) for f in Fv])
Gd = dframe(Gv, [dscal(f) for f in Gv])
check("F' = b G'", sp.simplify(Fd - bb * Gd) == sp.zeros(3, 1))
tv = sp.Matrix([1, 0, 0])
check("G' = t x F", sp.simplify(Gd - tv.cross(Fv)) == sp.zeros(3, 1))


# ---------------------------------------------------------------- 5. identities used by the uniform theorems
xx, yy, ww, mmm, b0, b1, b2 = sp.symbols("x y w m b b1 b2", real=True)
fl = {xx: (2 * yy - b0) * yy - ww / 4, yy: (b0 - 2 * yy) * xx, ww: 2 * xx * ww, mmm: 2 * yy / ww, b0: b1, b1: b2}


def Dd(f):
    return sp.expand(sum(sp.diff(f, v_) * fl[v_] for v_ in fl))


Rr = xx**2 + yy**2
Ee = Rr + ww / 4
check("E constant on the magnetic frame equations", sp.simplify(Dd(Ee)) == 0)
Ss = xx * Dd(yy) - yy * Dd(xx) + (Ee + Rr) * yy
check("S (smooth) = R b + w y/2", sp.simplify(Ss - (Rr * b0 + ww * yy / 2)) == 0)
check("S' = R b'", sp.simplify(Dd(Ss) - Rr * b1) == 0)
Hs = 2 * Ee**2 + ww**2 / 16 - (Dd(xx) - 2 * yy**2) ** 2 - (Dd(yy) + 2 * xx * yy) ** 2
check("H (smooth) = 2E^2 - b S", sp.simplify(Hs - (2 * Ee**2 - b0 * Ss)) == 0)
check("(16): S^2 - w y S/2 = R(2E^2 - H)", sp.simplify(Ss**2 - ww * yy * Ss / 2 - Rr * (2 * Ee**2 - Hs)) == 0)
Tt_ = Hs / ww - mmm * Dd(Ss)
check("(19): x H + (bR + Ey) b' = -(w/2)(T' + m S'')",
      sp.simplify(xx * Hs + (b0 * Rr + Ee * yy) * b1 + ww / 2 * (Dd(Tt_) + mmm * Dd(Dd(Ss)))) == 0)
k1 = ww * (b0 - 2 * yy)
check("k1' = w b' (horizontal Killing identity)", sp.simplify(Dd(k1) - ww * b1) == 0)
check("S = E b - k1/4", sp.simplify(Ss - (Ee * b0 - k1 / 4)) == 0)
check("2x' = -k1 m' - w/2", sp.simplify(2 * Dd(xx) + k1 * Dd(mmm) + ww / 2) == 0)

print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
