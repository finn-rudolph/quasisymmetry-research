"""M291: first-order symmetry residual of vacuum fields near the circular zero-transform field (exact, sympy).

Field B = grad(phi + delta*chi), chi harmonic, about the circle R=1, Z=0 of grad(phi) (cylindrical R, phi, Z).
To first order in delta (QA target N=0, iota = O(delta^2) so K = B.grad/b^2 + O(delta^2)):
      K(1/b) = delta * R * (R chi_R - chi_phiphi) + O(delta^2)            (derivation in result.md)
Mode chi = c(x,y) e^{i n phi}, x = R-1, y = Z.  Residual g = (1+x)((1+x) c_x + n^2 c) must vanish through
degree d (Taylor in x, y) for the symmetry to hold through degree d at first order; harmonicity
(1+x)^2 (c_xx + c_yy) + (1+x) c_x - n^2 c = 0 holds exactly.
For each n and d = 0..4: dimension of the solution space of the jets that the residual through degree d sees, and
which low-degree (<= 2) coefficients survive.  Low-degree content (axis displacement, quadrupole) is what the
on-axis transform at O(delta^2) needs (result.md, "w0 -> 0").
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/circle.py > swarm/M291/circle.txt"""
import sympy as sp

x, y = sp.symbols("x y")
DMAX = 4          # residual degree through which symmetry is imposed
J = DMAX + 4      # jet order of chi kept (harmonicity imposed through degree J-2)


def coeffs_of(expr, deg):
    """Dict {(i,j): coeff} of the homogeneous part of degree deg of a polynomial in x, y."""
    p = sp.Poly(sp.expand(expr), x, y)
    out = {}
    for (i, j), c in p.terms():
        if i + j == deg:
            out[(i, j)] = c
    return out


for n in range(0, 7):
    a = {(i, j): sp.Symbol(f"a_{i}_{j}") for d in range(J + 1) for i in range(d + 1) for j in [d - i]}
    c = sum(v * x**i * y**j for (i, j), v in a.items())
    harm = sp.expand((1 + x)**2 * (sp.diff(c, x, 2) + sp.diff(c, y, 2)) + (1 + x) * sp.diff(c, x) - n**2 * c)
    g = sp.expand((1 + x) * ((1 + x) * sp.diff(c, x) + n**2 * c))
    eqs_h = []
    for d in range(J - 1):
        eqs_h += list(coeffs_of(harm, d).values())
    print(f"## n = {n}")
    for dres in range(-1, DMAX + 1):
        eqs = list(eqs_h)
        for d in range(dres + 1):
            eqs += list(coeffs_of(g, d).values())
        unknowns = list(a.values())
        M = sp.Matrix([[sp.diff(e, u) for u in unknowns] for e in eqs])
        ns = M.nullspace()
        low = [(i, j) for (i, j) in a if i + j <= 2]
        lowidx = [unknowns.index(a[k]) for k in low]
        Lmat = sp.Matrix([[v[ii] for ii in lowidx] for v in ns]) if ns else sp.zeros(0, len(low))
        rank_low = Lmat.rank() if ns else 0
        span = Lmat.rref()[0] if ns else None
        desc = "residual not imposed" if dres < 0 else f"residual = O(rho^{dres+1})"
        print(f"   {desc:24s} kernel dim (jets <= {J}) {len(ns):3d}; low-degree (<=2) content dim {rank_low} "
              f"of {len(low)}")
        if ns and dres >= 0:
            rows = [list(span.row(i)) for i in range(span.rows) if any(t != 0 for t in span.row(i))]
            names = [f"x^{i}y^{j}" for (i, j) in low]
            for r in rows:
                terms = [f"{sp.nsimplify(t)}*{nm}" for t, nm in zip(r, names) if t != 0]
                print("        free low combination:", " + ".join(terms))
