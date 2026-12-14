"""M189: second exact check of Lemma F, Step 5 (proof.md), with generic higher-order terms.

check_formal.py inserts only the leading terms of the background and of W = K - R.  Here every
series carries further generic homogeneous terms with free symbolic coefficients:
    s = s1 + s2,  q = q1 + q2,  Bphi = 1 + B1 + B2,  eta_rho = q1 + e2,  eta_y = s1 + g2,
    u = u_{m+1} + u_{m+2},  Z = f x^m + Z_{m+1},  h = P_{m-1} + h_m      (m >= 2)
and for m = 1:  h = h_1 (the defect vanishes on the axis),  eta_rho = q1 + f x + e2 (B x W enters).
The phi-derivatives of f and of the generic terms are independent symbols.  The script extracts the
degree m-1 part of (F3)
    d_phi(Z_x - u_y - 2 Z/rho) - rho^2 { d_x(T2/rho) - d_y(T1/rho) }
and checks that it equals   m f' x^{m-1} + m f {(m+1) a x^{m-1} + (m-1) beta x^{m-2} y} + L P,
so no generic term survives; all lower degrees vanish.  m = 1..6.

Method: polynomial arithmetic truncated in total (x, y)-degree.  T1, T2 are kept through degree m+1
(degree m-1 of (F3) sees them through degree m).  1/rho is its geometric series through degree m+1.
1/Bphi is kept through degree 2: it multiplies h*eta, which starts in degree m (m >= 2) or 2 (m = 1).

Exit 0 on PASS, 1 on a failed identity.
Run: SW_MEM_GB=1 SW_THREADS=1 swarm/sw run M189 swarm/M189/checks/check_generic.py
"""
import sys
import sympy as sp

x, y = sp.symbols("x y")
a, beta, c = sp.symbols("a beta c")
s1, q1 = a * x + beta * y, c * x + a * y
count = [0]


def gen(deg, tag):
    """generic homogeneous polynomial of degree deg with fresh symbols."""
    count[0] += 1
    return sum(sp.Symbol(f"{tag}{count[0]}_{j}") * x**(deg - j) * y**j for j in range(deg + 1))


def parts(expr):
    """dict total degree -> homogeneous part (expanded)."""
    out = {}
    for (i, j), co in sp.Poly(sp.expand(expr), x, y).terms():
        out[i + j] = out.get(i + j, 0) + co * x**i * y**j
    return out


def trunc(expr, d):
    return sum(v for k, v in parts(expr).items() if k <= d)


ok = True
for m in range(1, 7):
    D = m + 1                                           # working truncation degree: T1, T2 through degree m+1
    f, fp = sp.symbols("f fp")                          # f(phi) and f'(phi) at a fixed phi
    s = s1 + gen(2, "s")
    q = q1 + gen(2, "q")
    B1 = gen(1, "B") + gen(2, "B")
    invB = trunc(1 - B1 + B1**2, 2)                               # 1/Bphi through degree 2; h*eta starts in degree >= D-1
    invrho = sum((-x)**j for j in range(0, D + 1))                 # 1/rho through degree D
    rho = 1 + x
    u, u_phi = gen(m + 1, "u") + gen(m + 2, "u"), gen(m + 1, "up") + gen(m + 2, "up")
    Z = f * x**m + gen(m + 1, "Z")
    Z_phi = fp * x**m + gen(m + 1, "Zp")
    if m >= 2:
        P = gen(m - 1, "P")
        h = P + gen(m, "h")
        eta_rho, eta_y = q1 + gen(2, "e"), s1 + gen(2, "g")
    else:
        P = sp.Integer(0)
        h = gen(1, "h")
        eta_rho, eta_y = q1 + f * x + gen(2, "e"), s1 + gen(2, "g")
    S_ry = sp.diff(u, y) + sp.diff(Z, x)
    T1 = trunc(q * S_ry - 2 * s * sp.diff(u, x) - trunc(h * eta_rho, D) * invB, D)
    T2 = trunc(-s * S_ry + 2 * q * sp.diff(Z, y) - trunc(h * eta_y, D) * invB, D)
    left = sp.diff(Z_phi, x) - sp.diff(u_phi, y) - 2 * trunc(Z_phi * invrho, D)
    right = trunc(rho**2 * (sp.diff(trunc(T2 * invrho, D), x) - sp.diff(trunc(T1 * invrho, D), y)), D - 1)
    pr = parts(left - right)
    got = sp.expand(pr.get(m - 1, 0))
    LP = s1 * sp.diff(P, x) - q1 * sp.diff(P, y)
    if m >= 2:
        want = m * fp * x**(m - 1) + m * f * ((m + 1) * a * x**(m - 1) + (m - 1) * beta * x**(m - 2) * y) + LP
    else:
        want = fp + 2 * a * f
    good = sp.expand(got - want) == 0
    print(("ok   " if good else "FAIL ") + f"m={m}: degree {m-1} of (F3) with generic higher terms equals (F4)", flush=True)
    ok &= good
    low = all(sp.expand(pr.get(d, 0)) == 0 for d in range(0, m - 1))
    print(("ok   " if low else "FAIL ") + f"m={m}: all degrees below {m-1} of (F3) vanish identically", flush=True)
    ok &= low

print("PASS" if ok else "FAILED")
sys.exit(0 if ok else 1)
