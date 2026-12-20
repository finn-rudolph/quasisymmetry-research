"""Sub-referee B: independent check of Theorem M (active-fold.md) (2), (3) and (4).

Independent of active_check.py: does NOT use the lane's m, n variables, the formula for dC/dt, or (3).
It expands an actual meridional Newton orbit and its alpha-variation W in magnetic time t, directly in
cylindrical components, for a general polynomial jet of the rotational total pressure Q(r,z) at the fold point.

Hypotheses imposed (exactly those Theorem M uses at one fold, normalisations l=1, F(0)=1, m=1):
  * W(0) = R - B (fold with m=1), arbitrary initial velocity variation (w1, w2);
  * dQ.B = 0 at t=0 (critical time), dQ.R = 0 (rotational Q);
  * common strength profile along the family:  grad Q . W = 0 for all t (orders 1,2,3 imposed);
  * second equation of (1), used only at orders t^0, t^1: Uddot(0) = 2 p0 L0, L0 = Udot(0)/X;
Then the Gram combination  j G + b C + e S*,  j = J0 + Gamma (1/F - 1),  b = -J0 - e,
is expanded; its t^2 and t^3 coefficients must span the same linear forms in (J0, Gamma, e) as (4).
Generic parameters: we solve the linear constraints for w1, w2, c30, c40 (needs pr != 0).
"""
import sys
import traceback
import sympy as sp

L = 5  # number of Taylor coefficients kept in t (t^0..t^4)
t = sp.Symbol("t")


def trunc(e, n=L):
    e = sp.expand(e)
    return sum(e.coeff(t, k) * t**k for k in range(n))


def invpow(Xs, r0, k, n=L):
    """(r0 + Xs)^(-k) truncated, Xs = O(t)"""
    y = sp.expand(Xs / r0)
    out, term = 0, 1
    for i in range(n):
        out += sp.binomial(-k, i) * term
        term = trunc(term * y, n)
    return trunc(out / r0**k, n)


def coeffs(e, n=L):
    e = sp.expand(e)
    return [e.coeff(t, k) for k in range(n)]


def main(seed):
    import random
    rnd = random.Random(seed)
    R = lambda: sp.Rational(rnd.randint(-40, 40), rnd.randint(1, 17))
    kk = sp.Rational(rnd.randint(2, 9), rnd.randint(11, 19))      # rho = 2k/(1+k^2) in (0,1)
    ss = sp.Rational(rnd.randint(1, 9), rnd.randint(2, 11))
    rho = 2 * kk / (1 + kk**2)
    r0 = (1 + kk**2) / (1 - kk**2)
    pr = rho * (1 - ss**2) / (1 + ss**2)
    sz = rho * 2 * ss / (1 + ss**2)
    assert pr**2 + sz**2 + 1 / r0**2 == 1
    kap = R()
    w1, w2 = sp.symbols("w1 w2")
    x, zz = sp.symbols("x zz")
    cs = {}
    Q = kap * (-sz * x + pr * zz)
    for deg in range(2, 5):
        for i in range(deg + 1):
            c = sp.Symbol(f"c{i}{deg - i}") if (i, deg - i) in [(3, 0), (4, 0)] else R()
            cs[(i, deg - i)] = c
            Q += c * x**i * zz**(deg - i)
    Qx, Qz = sp.diff(Q, x), sp.diff(Q, zz)
    Qxx, Qxz, Qzz = sp.diff(Q, x, 2), sp.diff(Q, x, zz), sp.diff(Q, zz, 2)

    # Newton orbit: r = r0 + X(t), z = Z(t); rdd = Qx + 1/r^3, zdd = Qz.
    rc = [r0, pr] + [sp.Integer(0)] * (L - 1)
    zc = [sp.Integer(0), sz] + [sp.Integer(0)] * (L - 1)
    for k in range(2, L + 1):
        Xs = sum(rc[i] * t**i for i in range(1, k))
        Zs = sum(zc[i] * t**i for i in range(1, k))
        rs = r0 + Xs
        inv3 = invpow(Xs, r0, 3, k)
        fr = trunc(Qx.subs({x: Xs, zz: Zs}) + inv3, k - 1)
        fz = trunc(Qz.subs({x: Xs, zz: Zs}), k - 1)
        rc[k] = sp.expand(fr.coeff(t, k - 2) / (k * (k - 1)))
        zc[k] = sp.expand(fz.coeff(t, k - 2) / (k * (k - 1)))
    Xs = sum(rc[i] * t**i for i in range(1, L + 1))
    Zs = sum(zc[i] * t**i for i in range(1, L + 1))
    rs = r0 + Xs
    rdot = trunc(sp.diff(rs, t)); zdot = trunc(sp.diff(Zs, t))
    inv2 = invpow(Xs, r0, 2)
    inv4 = invpow(Xs, r0, 4)
    inv3 = invpow(Xs, r0, 3)
    sub = {x: Xs, zz: Zs}
    qx, qz = trunc(Qx.subs(sub)), trunc(Qz.subs(sub))
    qxx, qxz, qzz = trunc(Qxx.subs(sub)), trunc(Qxz.subs(sub)), trunc(Qzz.subs(sub))

    # Variation W = (dr, dz, dphi): W(0) = R - B.
    dr = [-pr, w1] + [sp.Integer(0)] * (L - 1)
    dz = [-sz, w2] + [sp.Integer(0)] * (L - 1)
    for k in range(2, L):
        drs = sum(dr[i] * t**i for i in range(k))
        dzs = sum(dz[i] * t**i for i in range(k))
        fr = trunc(qxx * drs + qxz * dzs - 3 * inv4 * drs, k - 1)
        fz = trunc(qxz * drs + qzz * dzs, k - 1)
        dr[k] = sp.expand(fr.coeff(t, k - 2) / (k * (k - 1)))
        dz[k] = sp.expand(fz.coeff(t, k - 2) / (k * (k - 1)))
    drs = sum(dr[i] * t**i for i in range(L))
    dzs = sum(dz[i] * t**i for i in range(L))
    dphidot = trunc(-2 * inv3 * drs)
    dphi = (1 - 1 / r0**2) + trunc(sp.integrate(dphidot, t))

    gW = trunc(qx * drs + qz * dzs)
    F = trunc(rdot**2 + zdot**2 + inv2)
    G = trunc(drs**2 + dzs**2 + trunc(rs**2) * dphi**2)
    C = trunc(trunc(rs**2) * dphi)
    U = trunc(rs * (rdot * dzs - zdot * drs))
    X = r0**2 - 1
    p0 = r0 * pr
    def red(e):
        """exact rational simplification (all parameters are rational numbers here)"""
        return sp.expand(sp.numer(sp.together(e)))

    # sanity: F(0)=1 and Fdot(0)=0
    assert red(coeffs(F)[0] - 1) == 0
    assert red(coeffs(F)[1]) == 0
    U1 = coeffs(U)[1]          # Udot(0)
    U2 = 2 * coeffs(U)[2]      # Uddot(0)
    L0 = U1 / X
    gWc = coeffs(gW)
    assert red(gWc[0]) == 0
    # Solve: gW_1 = 0 and Uddot(0) = 2 p0 L0 for w1, w2 (both linear).
    eqs = [gWc[1], U2 - 2 * p0 * L0]
    solw = sp.solve(eqs, [w1, w2], dict=True)
    assert len(solw) == 1
    solw = solw[0]
    # gW_2 = 0 for c30, gW_3 = 0 for c40 (linear, coefficient ~ pr^k)
    e2 = sp.together(gWc[2].subs(solw))
    s30 = sp.solve(sp.numer(e2), cs[(3, 0)])
    assert len(s30) == 1
    sol = dict(solw); sol[cs[(3, 0)]] = s30[0]
    e3 = sp.together(gWc[3].subs(sol))
    s40 = sp.solve(sp.numer(e3), cs[(4, 0)])
    assert len(s40) == 1
    sol[cs[(4, 0)]] = s40[0]
    print("constraints solved for", list(sol.keys()))

    J0, Gam, e = sp.symbols("J0 Gamma e")
    b = -J0 - e
    Fm1 = sp.expand(F - 1)  # O(t^2)
    invF, term = 0, 1
    for i in range(L):
        invF += (-1)**i * term
        term = trunc(term * Fm1)
    invF = trunc(invF)
    j = J0 + Gam * (invF - 1)
    gram = trunc(trunc(j * G) + b * C + e * trunc(trunc(rs**2) - invF))
    gc = coeffs(gram, 4)
    Fc = coeffs(F)
    H = -Fc[2]                 # h''(0) in action time, = -Fddot/2
    H3 = -3 * Fc[3]            # h'''(0)
    s0 = sz
    d_ = J0 - e
    E4a = d_ * (s0 * L0 + H) + J0 * X * L0**2 + Gam * X * H
    E4b = (d_ + Gam * X) * H3 + 6 * Gam * p0 * H

    def vec(form):
        return [sp.together(sp.diff(form, v).subs(sol)) for v in (J0, Gam, e)]

    for k in (0, 1):
        assert all(red(c) == 0 for c in vec(gc[k])), f"Gram coefficient t^{k} not identically zero"
    print("Gram t^0, t^1 coefficients vanish identically (with J0+b+e=0)")
    rows = {"g2": vec(gc[2]), "g3": vec(gc[3]), "E4a": vec(E4a), "E4b": vec(E4b)}
    # (4a) must be proportional to the t^2 coefficient
    for i in range(3):
        for k in range(i + 1, 3):
            m = rows["g2"][i] * rows["E4a"][k] - rows["g2"][k] * rows["E4a"][i]
            assert red(m) == 0, f"t^2 coefficient not proportional to (4) first, minor {i}{k}"
    print("t^2 coefficient of Gram is proportional to (4) first equation: passed")
    ratio = sp.factor(red(rows["g2"][0]) / red(rows["E4a"][0])) if red(rows["E4a"][0]) != 0 else None
    print("  ratio (first component) =", ratio)
    # (4b) must lie in span{g2, g3}: 3x3 determinant
    Mx = sp.Matrix([rows["g2"], rows["g3"], rows["E4b"]])
    det = red(Mx.det(method="berkowitz"))
    assert det == 0, "(4) second equation not in span of t^2, t^3 Gram coefficients"
    print("(4) second equation lies in span of Gram t^2, t^3 coefficients: passed")
    # and g3 is not proportional to g2 (so the span is 2-dimensional): some 2x2 minor nonzero
    nz = any(red(rows["g2"][i] * rows["g3"][k] - rows["g2"][k] * rows["g3"][i]) != 0
             for i in range(3) for k in range(i + 1, 3))
    print("Gram t^2, t^3 coefficients independent:", nz)
    # (3): grad Q at fold = -H/(X L0) * N, N_merid = r0*(-sz, pr); check kap = -H r0/(X L0)
    chk3 = red(sp.together((kap + H * r0 / (X * L0)).subs(sol)))
    print("(3) g = -H N/(X L0):", "passed" if chk3 == 0 else f"FAILED {chk3}")
    return chk3 == 0
    print("(3) g = -H N/(X L0):", "passed" if chk3 == 0 else f"FAILED {chk3}")


if __name__ == "__main__":
    try:
        for seed in range(5):
            print("--- random rational point, seed", seed, flush=True)
            assert main(seed)
        print("All checks passed in exact arithmetic at 5 random rational points (pr != 0).")
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
