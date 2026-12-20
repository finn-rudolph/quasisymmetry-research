"""Sub-referee E, X314: symbolic checks of the 2x2 algebra in coincidence.md (Theorem S)
§§1-3 and paired.md (Theorem T) §1, written from the referee's own derivation."""
import sys
import sympy as sp


def check(name, expr):
    e = sp.simplify(sp.expand(expr))
    if isinstance(e, sp.MatrixBase):
        ok = all(sp.simplify(v) == 0 for v in e)
    else:
        ok = (e == 0)
    print(name, "passed" if ok else f"FAILED: {e}")
    return ok


def main():
    ok = True
    p, q, r = sp.symbols("p q r")
    x11, x12, x21, x22 = sp.symbols("x11 x12 x21 x22")
    X = sp.Matrix([[x11, x12], [x21, x22]])
    M = sp.Matrix([[p, q], [r, -p]])
    I2 = sp.eye(2)
    ok &= check("2x2: XM+MX = tr(X)M + tr(XM)I for traceless M",
                X * M + M * X - X.trace() * M - (X * M).trace() * I2)
    # j=1 finite difference: Mdot = -(A-M)M - MA = -{A-M/2, M}
    A = sp.Matrix(2, 2, sp.symbols("A11 A12 A21 A22"))
    ok &= check("j=1: -(A-M)M - MA = -{A-M/2,M}",
                -(A - M) * M - M * A + ((A - M / 2) * M + M * (A - M / 2)))
    # Theorem S §2: frame with zero symmetric diagonal of calM = [[0,l1],[l2,0]]
    a, c, d, l1, l2 = sp.symbols("a c d l1 l2")
    S = sp.Matrix([[a, -c], [d, -a]])
    calM = sp.Matrix([[0, l1], [l2, 0]])
    St = S - calM                               # finite j=1: S~ = S - calM
    ct, dt = -St[0, 1], St[1, 0]
    ok &= check("tr((S+S~)calM) = -2(cd - c~d~)", ((S + St) * calM).trace() + 2 * (c * d - ct * dt))
    ok &= check("det calM = (c-c~)(d-d~)", calM.det() - (c - ct) * (d - dt))
    # with cd = c~d~: d~ = c d / c~
    ctil = sp.Symbol("ctil")
    dtil = c * d / ctil
    ok &= check("det calM = -(c-c~)^2 d/c~ when cd=c~d~",
                (c - ctil) * (d - dtil) + (c - ctil)**2 * d / ctil)
    # infinitesimal / j>1: tr(S calM) = 0 <=> d l1 = c l2, det = -d l1^2/c
    ok &= check("tr(S calM) = d l1 - c l2", (S * calM).trace() - (d * l1 - c * l2))
    # N = S' + S^2 with constant off-diagonal: (a^2 - cd) I + diag(a', -a')
    s = sp.Symbol("s")
    af = sp.Function("a")(s)
    Sf = sp.Matrix([[af, -c], [d, -af]])
    ok &= check("N = S'+S^2 = (a^2-cd)I + diag(a',-a')",
                Sf.diff(s) + Sf * Sf - ((af**2 - c * d) * I2 + sp.diag(af.diff(s), -af.diff(s))))
    # first coordinate of v'=Sv solves v1'' = (a^2 - cd + a') v1
    v1, v2 = sp.Function("v1")(s), sp.Function("v2")(s)
    v1p = af * v1 - c * v2
    v2p = d * v1 - af * v2
    v1pp = sp.diff(v1p, s).subs({sp.Derivative(v1, s): v1p, sp.Derivative(v2, s): v2p})
    ok &= check("v1'' = (a^2-cd+a') v1", v1pp - (af**2 - c * d + af.diff(s)) * v1)
    # Liouville normalization: zdd = K z (magnetic time), dt = b ds, z = v/sqrt(b)
    # => v'' = (K/b^2 - b'^2/(4b^2) + b''/(2b)) v.   Check with t(s) defined by t' = b.
    bf = sp.Function("b")(s)
    vf = sp.Function("v")(s)
    K = sp.Symbol("K")
    z = vf / sp.sqrt(bf)
    zdot = bf * sp.diff(z, s)          # d/dt = b d/ds (ds/dt = b)
    zddot = bf * sp.diff(zdot, s)
    vpp = sp.solve(sp.Eq(zddot, K * z), sp.diff(vf, s, 2))[0]
    ok &= check("Liouville: v'' = (K/b^2 - b'^2/4b^2 + b''/2b) v",
                vpp - (K / bf**2 - sp.diff(bf, s)**2 / (4 * bf**2) + sp.diff(bf, s, 2) / (2 * bf)) * vf)
    # magnetic: zdot = A z  =>  v' = ((A + bdot/(2b))/b) v with bdot = b b'
    Am = sp.Symbol("Am")
    vprime = sp.solve(sp.Eq(zdot, Am * z), sp.diff(vf, s))[0]
    ok &= check("magnetic normalization S = (A + bdot/(2b))/b",
                vprime - ((Am + bf * sp.diff(bf, s) / (2 * bf)) / bf) * vf)
    # Theorem T §1: x_i' = a x_i - c_i y_i, y_i' = d_i x_i - a y_i, c_i d_i = delta
    ci, cj, delta = sp.symbols("c_i c_j delta", nonzero=True)
    di, dj = delta / ci, delta / cj
    xi, yi, xj, yj = [sp.Symbol(nm) for nm in ("xi", "yi", "xj", "yj")]
    xip, yip = af * xi - ci * yi, di * xi - af * yi
    xjp, yjp = af * xj - cj * yj, dj * xj - af * yj
    Wx = xi * xjp - xip * xj
    Wy = yi * yjp - yip * yj
    ok &= check("T §1: Wy = delta/(c_i c_j) Wx", Wy - delta / (ci * cj) * Wx)
    # Wronskian of x'-a x and y for the sum Z_i + Z_j equals (c_j - c_i) Wr(y_i, y_j)
    # (use only first-derivative data: Wr(f,g) = f g' - f' g with f' computed from the system)
    # f = x' - a x = -c_i y_i - c_j y_j, g = y_i + y_j
    f = -ci * yi - cj * yj
    g = yi + yj
    fp = -ci * yip - cj * yjp
    gp = yip + yjp
    ok &= check("T §1: Wr(x'-ax, y) of Z_i+Z_j = (c_j - c_i) Wr(y_i,y_j)",
                f * gp - fp * g - (cj - ci) * (yi * yjp - yip * yj))
    # Wronskian of beta K + k W with K, W normal Jacobi solutions: beta (k_j - k_i) Wr(K,W)
    print("ALL PASSED" if ok else "SOME FAILED")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
