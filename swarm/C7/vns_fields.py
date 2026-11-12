"""Exact vacuum fields of refs/vacuum_nested_surfaces.tex (Sengupta et al., arXiv:2610.28466) in the web
coordinates q = (u, v, zeta), built symbolically (sympy) so that every derivative is exact, then lambdified
to numpy (scipy.special.ellipj) or mpmath.

Covariant components  B_u = b = Im p1,  B_v = e = Im p2,  B_zeta = A = Re(p1 + p2),
p1 = profile(K + kappa (u-u0) + i tau),  p2 = profile(K + kappa (v-v0) + i (K' + tau)),  tau = kappa zeta + delta.
Metric  dX^2 = P^2 (du^2 + dv^2) + 2 P E du dv + D dzeta^2,  D = P^2 - E^2,  sqrt(g) = P D.

Label-free direction of grad psi (the label is conserved for any web metric h = E/P):
    n = (b A, -e A, e^2 - b^2)   (covariant components),  B.n = 0 identically.
Quasisymmetry test (weak QS, non-resonant):  T = det[n; grad F; grad G] = 0 with F = |B|^2, G = B.grad F.
Label-free and psi-free test:  T3 = det[grad F; grad G; grad H] = 0 with H = B.grad G.
"""
import sympy as sp


class sn(sp.Function):
    nargs = 2

    def fdiff(self, argindex=1):
        x, m = self.args
        if argindex == 1:
            return cn(x, m) * dn(x, m)
        raise sp.function.ArgumentIndexError(self, argindex)


class cn(sp.Function):
    nargs = 2

    def fdiff(self, argindex=1):
        x, m = self.args
        if argindex == 1:
            return -sn(x, m) * dn(x, m)
        raise sp.function.ArgumentIndexError(self, argindex)


class dn(sp.Function):
    nargs = 2

    def fdiff(self, argindex=1):
        x, m = self.args
        if argindex == 1:
            return -m * sn(x, m) * cn(x, m)
        raise sp.function.ArgumentIndexError(self, argindex)


u, v, z = sp.symbols("u v zeta", real=True)
m, mg, u0, v0, delta, kappa, eps, Kc, Kpc, Ktg = sp.symbols("m m_g u0 v0 delta kappa epsilon K Kp Ktg", real=True)
Q = (u, v, z)
PARAMS = (m, mg, u0, v0, delta, kappa, eps, Kc, Kpc, Ktg)


def sn_complex(a, bb, mm):
    """Re, Im of sn(a + i bb | mm) from real Jacobi functions."""
    s, c, d = sn(a, mm), cn(a, mm), dn(a, mm)
    s1, c1, d1 = sn(bb, 1 - mm), cn(bb, 1 - mm), dn(bb, 1 - mm)
    den = c1**2 + mm * s**2 * s1**2
    return s * d1 / den, c * d * s1 * c1 / den


def mobius(re, im, e):
    """p -> p / (1 + e p) for p = re + i im (Gardner deformation of the profile)."""
    den = (1 + e * re) ** 2 + e**2 * im**2
    return (re * (1 + e * re) + e * im**2) / den, im / den


def build(geometry, deformed=False):
    tau = kappa * z + delta
    r1, i1 = sn_complex(Kc + kappa * (u - u0), tau, m)
    r2, i2 = sn_complex(Kc + kappa * (v - v0), Kpc + tau, m)
    if deformed:
        r1, i1 = mobius(r1, i1, eps)
        r2, i2 = mobius(r2, i2, -eps)
    b, e, A = i1, i2, r1 + r2
    if geometry == "parab":
        P = sp.cosh(u) * sp.cosh(v)
        E = sp.sinh(u) * sp.sinh(v) - sp.sin(2 * z)
    elif geometry == "ellip":
        R, S, tg = (u + v) / 4, (u - v) / 4, z / 2 + Ktg / 2
        lam = 1 / sn(R, mg) ** 2
        nu = mg * sn(S, mg) ** 2
        mu = 1 - (1 - mg) * sn(tg, 1 - mg) ** 2
        P = (lam - nu) / 4
        E = (lam + nu - 2 * mu) / 4
    else:
        raise ValueError(geometry)
    D = P**2 - E**2
    h = E / P
    Bup = [(b - h * e) / D, (e - h * b) / D, A / D]
    F = (b**2 + e**2 - 2 * h * b * e + A**2) / D
    grad = lambda f: [sp.diff(f, q) for q in Q]
    gF = grad(F)
    G = sum(Bi * gi for Bi, gi in zip(Bup, gF))
    gG = grad(G)
    n = [b * A, -e * A, e**2 - b**2]
    ginv = sp.Matrix([[1, -h, 0], [-h, 1, 0], [0, 0, 1]]) / D
    norm = lambda w: sp.sqrt((sp.Matrix([w]) * ginv * sp.Matrix(w))[0, 0])
    T = sp.Matrix([n, gF, gG]).det() / (P * D)
    out = dict(
        F=F, G=G,
        div=sum(sp.diff(P * D * Bi, q) for Bi, q in zip(Bup, Q)) / (P * D),
        Bn=sum(Bi * ni for Bi, ni in zip(Bup, n)),
        frob=(n[0] * (sp.diff(n[2], v) - sp.diff(n[1], z)) + n[1] * (sp.diff(n[0], z) - sp.diff(n[2], u))
              + n[2] * (sp.diff(n[1], u) - sp.diff(n[0], v))),
        nn=sum(ni**2 for ni in n),
        T=T, Tnorm=T / (norm(n) * norm(gF) * norm(gG)),
        gF=norm(gF), gG=norm(gG), A=A, D=D, P=P,
    )
    if not deformed:
        k = sp.sqrt(m)
        U = cn(kappa * (u - u0), m) / dn(kappa * (u - u0), m)
        V = dn(kappa * (v - v0), m) / (k * cn(kappa * (v - v0), m))
        sf, cf, Lf = sn(tau, 1 - m), cn(tau, 1 - m), dn(tau, 1 - m)
        psi2 = Lf**2 * (U - V) ** 2 / ((cf**2 + m * U**2 * sf**2) * (cf**2 + m * V**2 * sf**2))
        gpsi = grad(psi2)
        out["psi2"] = psi2
        out["Bgradpsi"] = sum(Bi * gi for Bi, gi in zip(Bup, gpsi)) / norm(gpsi) / sp.sqrt(F)
        cr = sp.Matrix(gpsi).cross(sp.Matrix(n))
        out["psi_vs_n"] = sp.sqrt(sum(ci**2 for ci in cr) / (sum(gi**2 for gi in gpsi) * sum(ni**2 for ni in n)))
    return out


def numpy_funcs(exprs, names):
    from scipy.special import ellipj
    mods = [{"sn": lambda x, mm: ellipj(x, mm)[0], "cn": lambda x, mm: ellipj(x, mm)[1],
             "dn": lambda x, mm: ellipj(x, mm)[2]}, "numpy"]
    return sp.lambdify(Q + PARAMS, [exprs[nm] for nm in names], modules=mods, cse=True)


def mpmath_funcs(exprs, names):
    import mpmath as mp
    mods = [{"sn": lambda x, mm: mp.ellipfun("sn", x, m=mm), "cn": lambda x, mm: mp.ellipfun("cn", x, m=mm),
             "dn": lambda x, mm: mp.ellipfun("dn", x, m=mm)}, "mpmath"]
    return sp.lambdify(Q + PARAMS, [exprs[nm] for nm in names], modules=mods, cse=True)
