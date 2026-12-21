"""Sub-referee B: check of the Taylor claims of Theorem M section 6 and section 7 (active-fold.md),
for m_* = 2 and 3, on an explicit meridional model.

Model: Q(r,z) = Q0 + gr*x + sum_{2<=i<m} q_i x^i + Qm(z) x^m + q_{m+1}(z) x^{m+1},  x = r - r0,
Qm(z) = a0 + a1 z + a2 z^2 (generic, nonconstant).  Launch at (r0, z0) with velocity (0, s0), l = 1,
s0^2 = 1 - 1/r0^2 (F(0)=1).  Family parameter alpha with z0 = -s0*alpha (q_alpha = -v at the fold),
phi_alpha(0) = s0^2 (W(0) = R - B), velocity variation zero.
Checks:
 (a) first z0-dependence of r is at t^(2m) with coefficient c2^(m-1) Qm(z0)/(2(2m-1)),  c2 = (gr + 1/r0^3)/2;
 (b) z - z0 - s0 t = O(t^(2m+2)) up to z0-independent terms... (we check the z0-derivative);
 (c) the z0-dependent part of Q along the orbit at t^(2m) is Qm(z0) c2^(m-1) (c2 + gr/(2(2m-1)));
 (d) with J0 = Gamma(1+X), e = Gamma X, b = -Gamma(1+2X): the alpha-derivative of the Gram combination
     j G + b C + e S*, j = J0 + Gamma(1/F - 1), at t^(2m) vanishes, and its full coefficient at t^(2m+1)
     equals -J0 * [phi_alpha]_(2m+1)  with  [phi_alpha]_(2m+1) a nonzero multiple of Qm'(z0).
"""
import sys
import traceback
import sympy as sp

t = sp.Symbol("t")


def trunc(e, n):
    e = sp.expand(e)
    return sum(e.coeff(t, k) * t**k for k in range(n))


def invser(p0, Pm1, n):
    """1/(p0 (1 + Pm1)) truncated, Pm1 = O(t)"""
    out, term = 0, 1
    for i in range(n):
        out += (-1)**i * term
        term = trunc(term * Pm1, n)
    return trunc(out / p0, n)


def run(mstar, seed):
    import random
    rnd = random.Random(seed)
    R = lambda: sp.Rational(rnd.randint(-30, 30), rnd.randint(1, 13))
    n = 2 * mstar + 3  # keep t^0 .. t^(2m+2)
    kk = sp.Rational(rnd.randint(2, 9), rnd.randint(11, 19))
    r0 = (1 + kk**2) / (1 - kk**2)
    s0 = 2 * kk / (1 + kk**2)
    assert s0**2 == 1 - 1 / r0**2
    z0, al, Gam = sp.symbols("z0 alpha Gamma")
    gr = R()
    x, zz = sp.symbols("x zz")
    a0, a1, a2 = R(), R(), R()
    qs = [R() for _ in range(2, mstar)]
    b0, b1 = R(), R()
    Qm = a0 + a1 * zz + a2 * zz**2
    Q = gr * x + sum(qs[i - 2] * x**i for i in range(2, mstar)) + Qm * x**mstar + (b0 + b1 * zz) * x**(mstar + 1)
    Qx, Qz = sp.diff(Q, x), sp.diff(Q, zz)
    zl = z0 - s0 * al     # launch height along the fold
    rc = [r0, 0] + [0] * (n)
    zc = [zl, s0] + [0] * (n)
    for k in range(2, n + 1):
        X = sum(rc[i] * t**i for i in range(1, k))
        Z = sum(zc[i] * t**i for i in range(0, k))
        y = sp.expand(X / r0)
        inv3, term = 0, 1
        for i in range(k):
            inv3 += sp.binomial(-3, i) * term
            term = trunc(term * y, k)
        inv3 = trunc(inv3 / r0**3, k)
        fr = trunc(Qx.subs({x: X, zz: Z}) + inv3, k - 1)
        fz = trunc(Qz.subs({x: X, zz: Z}), k - 1)
        rc[k] = sp.expand(fr.coeff(t, k - 2) / (k * (k - 1)))
        zc[k] = sp.expand(fz.coeff(t, k - 2) / (k * (k - 1)))
    r = sum(rc[i] * t**i for i in range(n + 1))
    z = sum(zc[i] * t**i for i in range(n + 1))
    c2 = (gr + 1 / r0**3) / 2
    # (a)
    dr = [sp.simplify(sp.diff(rc[k], al).subs(al, 0)) for k in range(n + 1)]
    first = [k for k in range(n + 1) if dr[k] != 0]
    exp_a = sp.diff(c2**(mstar - 1) * Qm.subs(zz, zl) / (2 * (2 * mstar - 1)), al).subs(al, 0)
    ok_a = first[0] == 2 * mstar and sp.simplify(dr[2 * mstar] - exp_a) == 0
    print(flush=True); print(f"m*={mstar} (a) first alpha-dependence of r at t^{first[0]}, coefficient as claimed: {ok_a}")
    # (b)
    dz = [sp.simplify(sp.diff(zc[k], al).subs(al, 0)) for k in range(2, n + 1)]
    firstz = [k + 2 for k in range(len(dz)) if dz[k] != 0]
    print(f"m*={mstar} (b) first alpha-dependence of z beyond z0 at t^{firstz[0] if firstz else None}"
          f" (claim >= {2*mstar+2})")
    # (c)
    Qorb = trunc(Q.subs({x: r - r0, zz: z}), n)
    dQ = sp.simplify(sp.diff(Qorb.coeff(t, 2 * mstar), al).subs(al, 0))
    exp_c = sp.diff(Qm.subs(zz, zl), al).subs(al, 0) * c2**(mstar - 1) * (c2 + gr / (2 * (2 * mstar - 1)))
    print(f"m*={mstar} (c) alpha-derivative of Q at t^{2*mstar} as claimed: {sp.simplify(dQ - exp_c) == 0}")
    # (d) family quantities, W = d/dalpha in the ORIGINAL frame, phi_alpha(0) = s0^2
    rdot, zdot = sp.diff(r, t), sp.diff(z, t)
    inv2 = invser(r0**2, sp.expand(trunc(r**2, n) / r0**2 - 1), n)
    phidot = inv2
    phia = s0**2 + trunc(sp.integrate(sp.diff(phidot, al), t), n)
    ra, za = trunc(sp.diff(r, al), n), trunc(sp.diff(z, al), n)
    r2 = trunc(r**2, n)
    G = trunc(ra**2 + za**2 + r2 * phia**2, n)
    C = trunc(r2 * phia, n)
    F = trunc(rdot**2 + zdot**2 + inv2, n)
    invF = invser(1, sp.expand(F - 1), n)
    S = trunc(r2 - invF, n)
    Xv = r0**2 - 1
    J0 = Gam * (1 + Xv); e = Gam * Xv; b = -Gam * (1 + 2 * Xv)
    j = J0 + Gam * (invF - 1)
    gram = trunc(trunc(j * G, n) + b * C + e * S, n)
    g2m = sp.simplify(sp.diff(gram.coeff(t, 2 * mstar), al).subs(al, 0))
    print(f"m*={mstar} (d1) alpha-derivative of Gram at t^{2*mstar} vanishes: {g2m == 0}")
    g2m1 = sp.simplify(gram.coeff(t, 2 * mstar + 1).subs(al, 0))
    pa = sp.simplify(phia.coeff(t, 2 * mstar + 1).subs(al, 0))
    print(f"m*={mstar} (d2) Gram at t^{2*mstar+1} equals -J0*[phi_alpha]: {sp.simplify(g2m1 + J0 * pa) == 0}")
    print(f"m*={mstar}      [phi_alpha]_(2m+1) =", sp.factor(pa))
    # lower odd orders of the Gram combination vanish (all lower odd data are zero)
    lo = [sp.simplify(gram.coeff(t, k).subs(al, 0)) for k in range(1, 2 * mstar + 1, 2)]
    print(f"m*={mstar}      odd Gram coefficients below 2m+1 vanish: {all(v == 0 for v in lo)}")
    return ok_a


def main():
    for ms in (2, 3):
        for seed in range(2):
            print(f"--- m* = {ms}, random rational point {seed}", flush=True)
            run(ms, seed)
    print("done")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
