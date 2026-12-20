"""M278 brief, first test: the vacuum fibre over the circle at zero transform, linearised.

Base: B0 = grad(phi) = e_phi / R about the z-axis, axis R = 1, Z = 0, |B0| = 1/R, every line a circle
(iota = 0 = N, the stratum w_0 = 0 of X166 core.md, where X166 Sec. 5 forces the circle but no fact fixes the jet).
Perturbation: Phi = phi + eps * chi, chi = exp(i h phi) F(x, Z), x = R - 1, h a nonzero integer.

Linear conditions (exact, over Q), with all field lines closed at this order (h != 0):
  * curl B = 0 identically; div B = 0 through degree 3   (B through degree 4 needs F through degree 5);
  * QS with iota = 0 means |B| constant on each closed line. Along the displaced line, d(dR)/dphi = R^2 chi_R and
    d|B| = chi_phi / R, so d/dphi [ -dR / R^2 + chi_phi / R ] = 0, i.e.  chi_phiphi = R chi_R, through degree 4 of |B|
    (degree 4 of |B| sees F_5 through dR).
Unknowns: the coefficients of F_0 .. F_5 (21 numbers). Prints the kernel dimension per h and identifies it.
Expected Euclidean part: h = +-1, chi = (a + b Z) exp(i phi) / R (translation, tilt) -> 2 per h = 1, none for |h| >= 2.
"""
import sympy as sp

x, Z = sp.symbols("x Z")
DEG = 5          # F through degree 5
QS_DEG = 4       # |B| through degree 4
DIV_DEG = 3      # div B through degree 3


def homog_part(expr, j):
    p = sp.Poly(sp.expand(expr), x, Z)
    return sum(c * x**a * Z**b for (a, b), c in p.terms() if a + b == j)


def series_trunc(expr, n):
    """Truncate a rational function of x (times polynomials) to total degree <= n in (x, Z)."""
    s = sp.series(expr, x, 0, n + 1).removeO()
    p = sp.Poly(sp.expand(s), x, Z)
    return sum(c * x**a * Z**b for (a, b), c in p.terms() if a + b <= n)


def kernel(h):
    coeffs = []
    F = 0
    for j in range(DEG + 1):
        for a in range(j + 1):
            c = sp.Symbol(f"c_{j}_{a}")
            coeffs.append(c)
            F += c * x**a * Z**(j - a)
    R = 1 + x
    # QS: -h^2 F - R F_x through degree QS_DEG
    G = sp.expand(-h**2 * F - R * sp.diff(F, x))
    # div: F_xx + F_ZZ + F_x / R - h^2 F / R^2 through degree DIV_DEG
    L = sp.diff(F, x, 2) + sp.diff(F, Z, 2) + series_trunc(1 / R, DIV_DEG + 1) * sp.diff(F, x) \
        - h**2 * series_trunc(1 / R**2, DIV_DEG + 1) * F
    L = sp.expand(L)
    eqs = []
    for j in range(QS_DEG + 1):
        eqs += sp.Poly(homog_part(G, j), x, Z).coeffs() if homog_part(G, j) != 0 else []
    for j in range(DIV_DEG + 1):
        eqs += sp.Poly(homog_part(L, j), x, Z).coeffs() if homog_part(L, j) != 0 else []
    M = sp.Matrix([[sp.diff(e, c) for c in coeffs] for e in eqs])
    ns = M.nullspace()
    return len(coeffs), len(eqs), M.rank(), ns, coeffs


def euclid_jet(b_tilt):
    """Jet of (1 + b Z)/R through degree DEG (a = 1 translation, b tilt)."""
    return series_trunc((1 + b_tilt * Z) / (1 + x), DEG)


if __name__ == "__main__":
    for h in range(1, 7):
        n, m, rk, ns, coeffs = kernel(h)
        print(f"h = {h}: unknowns {n}, equations {m}, rank {rk}, kernel dimension {len(ns)}")
        if ns:
            # compare with the Euclidean motions: jets of 1/R and Z/R
            basis = []
            for v in ns:
                Fk = sum(vi * ci for vi, ci in zip(v, coeffs))
                basis.append(sp.expand(sum(
                    vi * sp.Symbol('t') for vi in [0])) if False else None)
            sols = []
            for v in ns:
                sub = dict(zip(coeffs, v))
                Fv = 0
                for j in range(DEG + 1):
                    for a in range(j + 1):
                        Fv += sub[sp.Symbol(f"c_{j}_{a}")] * x**a * Z**(j - a)
                sols.append(sp.expand(Fv))
            # top degree DEG is only partly seen; compare through degree DEG - 1 and report the top part separately
            tr = series_trunc(1 / (1 + x), DEG)
            rot = series_trunc(Z / (1 + x), DEG)
            span = sp.Matrix([[sp.Poly(s, x, Z).coeff_monomial(x**a * Z**(j - a))
                               for j in range(DEG + 1) for a in range(j + 1)] for s in sols])
            eu = sp.Matrix([[sp.Poly(s, x, Z).coeff_monomial(x**a * Z**(j - a))
                             for j in range(DEG + 1) for a in range(j + 1)] for s in (tr, rot)])
            both = span.col_join(eu)
            print(f"   rank(kernel) = {span.rank()}, rank(kernel + Euclidean jets) = {both.rank()}")
            for s in sols:
                print("   ", s)
