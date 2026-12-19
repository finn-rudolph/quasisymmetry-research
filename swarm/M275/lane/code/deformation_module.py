"""Formal solution count, at a point, of the linear system for 'data-preserving deformations' of a field B:

      (Q)   div Y = 0,   (L_Y g)(B, .) = 0                      [4 equations, 3 unknowns]
      (q)   (Q) and [Y, B] = 0                                  [7 equations, 3 unknowns]

in arbitrary coordinates (metric g_ab, volume density sqrt g, contravariant components B^a).
Killing fields of g solve (Q); a quasisymmetry field of B is an element of (q).

Method: Taylor coefficients of Y^a to total degree d at the base point, equations imposed to total
degree d-1, exact rational linear algebra with python-flint.  Printed: for m = 0,1,2 the dimension of the
space of m-jets of solutions of the truncated system (an upper bound, decreasing in d, for the dimension
of m-jets of formal power-series solutions).  If the m=1 number is 6 (the Killing fields), every C^d
solution of (Q) near the point is a Killing field (Lemma D in result.md).

Run:  ../pyenv/bin/python -u deformation_module.py [d ...]
"""
import sys, functools, itertools, random
import sympy as sp
from flint import fmpq, fmpq_mat

def _pmul(p, q, deg):
    out = {}
    for m1, c1 in p.items():
        s1 = sum(m1)
        for m2, c2 in q.items():
            if s1 + sum(m2) <= deg:
                key = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
                out[key] = out.get(key, fmpq(0)) + c1*c2
    return {k_: v for k_, v in out.items() if v != 0}

def _poly_dict(expr, hs, deg):
    poly = sp.Poly(sp.expand(expr), *hs)
    out = {}
    for mon, cf in poly.terms():
        if sum(mon) <= deg:
            cf = sp.nsimplify(cf)
            assert cf.is_Rational, ("non-rational Taylor coefficient", cf)
            out[mon] = fmpq(int(cf.p), int(cf.q))
    return out

def taylor_dict(expr, coords, base, deg):
    """Taylor polynomial (total degree <= deg) of expr at the base point, as {exponents: fmpq}.
    Rational functions are expanded by exact truncated power-series division; other expressions
    (exp, sin, cos of the coordinates) by sympy's series along rays."""
    if deg < 0:
        return {}
    hs = sp.symbols('h0:3')
    e = sp.sympify(expr).subs({c: b + h for c, b, h in zip(coords, base, hs)}, simultaneous=True)
    num, den = sp.fraction(sp.together(e))
    if num.is_polynomial(*hs) and den.is_polynomial(*hs):
        pn = _poly_dict(num, hs, deg)
        pd = sp.Poly(sp.expand(den), *hs)
        pdd = {mon: fmpq(int(sp.nsimplify(cf).p), int(sp.nsimplify(cf).q)) for mon, cf in pd.terms()}
        d0 = pdd.get((0, 0, 0), fmpq(0))
        assert d0 != 0, "denominator vanishes at the base point"
        # 1/den = (1/d0) * sum_n (-(den-d0)/d0)^n
        w = {mon: -cf/d0 for mon, cf in pdd.items() if mon != (0, 0, 0) and sum(mon) <= deg}
        inv = {(0, 0, 0): fmpq(1)}
        term = {(0, 0, 0): fmpq(1)}
        for n in range(deg):
            term = _pmul(term, w, deg)
            if not term:
                break
            for mon, cf in term.items():
                inv[mon] = inv.get(mon, fmpq(0)) + cf
        inv = {mon: cf/d0 for mon, cf in inv.items()}
        return _pmul(pn, inv, deg)
    t = sp.Symbol('t_')
    e = e.subs({h: t*h for h in hs}, simultaneous=True)
    ser = sp.series(e, t, 0, deg + 1).removeO()
    return _poly_dict(ser.subs(t, 1), hs, deg)

def monomials(deg):
    return [m for tot in range(deg + 1)
            for m in itertools.product(range(tot + 1), repeat=3) if sum(m) == tot]

def system_terms(g, sqrtg, B, coords, commute):
    """list of equations; each equation is a list of (coefficient expr, unknown index c, derivative index or None)."""
    eqs = []
    # divergence
    eqs.append([(sp.diff(sqrtg, coords[a]), a, None) for a in range(3)] + [(sqrtg, a, a) for a in range(3)])
    # (L_Y g)_{ab} B^b = Y^c d_c g_ab B^b + g_cb B^b d_a Y^c + g_ac B^b d_b Y^c
    for a in range(3):
        terms = []
        for c in range(3):
            terms.append((sum(sp.diff(g[a, b], coords[c])*B[b] for b in range(3)), c, None))
            terms.append((sum(g[c, b]*B[b] for b in range(3)), c, a))
            for b in range(3):
                terms.append((g[a, c]*B[b], c, b))
        eqs.append(terms)
    if commute:
        # [Y,B]^a = Y^c d_c B^a - B^c d_c Y^a
        for a in range(3):
            terms = [(sp.diff(B[a], coords[c]), c, None) for c in range(3)]
            terms += [(-B[c], a, c) for c in range(3)]
            eqs.append(terms)
    return eqs

def jet_dims(g, sqrtg, B, coords, base, d, commute=False, mmax=2):
    eqs = system_terms(g, sqrtg, B, coords, commute)
    mons = monomials(d); midx = {m: n for n, m in enumerate(mons)}; nm = len(mons)
    emons = monomials(d - 1); eidx = {m: n for n, m in enumerate(emons)}; ne = len(emons)
    ncol, nrow = 3*nm, len(eqs)*ne
    entries = {}
    cache = {}
    for e, terms in enumerate(eqs):
        for (cf, c, der) in terms:
            if cf == 0:
                continue
            if cf not in cache:
                cache[cf] = taylor_dict(cf, coords, base, d - 1)
            cp = cache[cf]
            for mon in mons:
                if der is None:
                    dm, fac = mon, fmpq(1)
                else:
                    if mon[der] == 0:
                        continue
                    dm = tuple(mon[i] - (1 if i == der else 0) for i in range(3)); fac = fmpq(mon[der])
                col = c*nm + midx[mon]
                for cm, cv in cp.items():
                    key = tuple(dm[i] + cm[i] for i in range(3))
                    if sum(key) > d - 1:
                        continue
                    rc = (e*ne + eidx[key], col)
                    entries[rc] = entries.get(rc, fmpq(0)) + cv*fac
    def nullity(extra_cols):
        A = fmpq_mat(nrow + len(extra_cols), ncol)
        for (r, c_), v in entries.items():
            A[r, c_] = v
        for n, c_ in enumerate(extra_cols):
            A[nrow + n, c_] = fmpq(1)
        return ncol - A.rank()
    n0 = nullity([])
    out = []
    for m in range(mmax + 1):
        cols = [blk*nm + n for blk in range(3) for n, mon in enumerate(mons) if sum(mon) <= m]
        out.append(n0 - nullity(cols))
    return n0, out

def cart_curl(F, X):
    x, y, z = X
    return [sp.diff(F[2], y) - sp.diff(F[1], z), sp.diff(F[0], z) - sp.diff(F[2], x), sp.diff(F[1], x) - sp.diff(F[0], y)]

def backgrounds(dmax=12):
    x, y, z = sp.symbols('x y z')
    X = (x, y, z); I3 = sp.eye(3); one = sp.Integer(1)
    out = []
    # 1. generic divergence-free polynomial field  B = curl A
    A = [x*y*z + x**2*z - 2*y**3 + z**2, x**3 - y*z**2 + 3*x*z + y**2, 2*x**2*y + y*z - z**3 + x]
    out.append(("generic polynomial div-free field (no equilibrium, no symmetry)", I3, one,
                cart_curl(A, X), X, (sp.Rational(1, 3), sp.Rational(-1, 2), sp.Rational(1, 5))))
    # 2. generic vacuum field: gradient of a harmonic polynomial
    Phi = x + 2*y - z + x*y + 3*y*z + (x**2 - z**2) + (x**3 - 3*x*y**2) + 2*(y**3 - 3*y*z**2) + x*y*z \
          + (x**4 - 6*x**2*z**2 + z**4)
    assert sp.simplify(sum(sp.diff(Phi, v, 2) for v in X)) == 0
    out.append(("generic vacuum field grad(harmonic polynomial) (no symmetry)", I3, one,
                [sp.diff(Phi, v) for v in X], X, (sp.Rational(1, 3), sp.Rational(-1, 2), sp.Rational(1, 5))))
    # 3. ABC Beltrami field (curl B = B), at the origin
    a, b, c = 1, sp.Rational(1, 2), sp.Rational(1, 3)
    out.append(("ABC Beltrami field, curl B = B (force-free, no continuous symmetry)", I3, one,
                [a*sp.sin(z) + c*sp.cos(y), b*sp.sin(x) + a*sp.cos(z), c*sp.sin(y) + b*sp.cos(x)], X, (0, 0, 0)))
    # 4. Solov'ev equilibrium with pressure, constant F (toroidal current from pressure only), Cartesian coordinates
    q = x**2 + y**2
    gphi = [-y/q, x/q, 0]
    base = (sp.Rational(6, 5), sp.Rational(1, 4), sp.Rational(1, 7))
    def solovev(psi, F):
        gp = [sp.diff(psi, v) for v in X]
        return [gp[1]*gphi[2] - gp[2]*gphi[1] + F*gphi[0], gp[2]*gphi[0] - gp[0]*gphi[2] + F*gphi[1],
                gp[0]*gphi[1] - gp[1]*gphi[0] + F*gphi[2]]
    psi_a = (q - 1)**2 + q*z**2
    out.append(("Solov'ev axisymmetric equilibrium, F = 3 (pressure, shear)", I3, one,
                solovev(psi_a, sp.Integer(3)), X, base))
    # 5. Solov'ev equilibrium with F F' = -1:  F = sqrt(4 - 2 (psi - psi0)), F = 2 at the base point.
    #    F is replaced by its Taylor polynomial of degree dmax+1 at the base point (exact rational coefficients,
    #    computed by truncated power-series arithmetic); this does not change the truncated system for d <= dmax.
    psi_b = (q - 1)**2 + q*z**2 + z**2/2
    hs = sp.symbols('h0:3')
    D = dmax + 1
    sdict = _poly_dict(sp.expand(psi_b.subs({v: b0 + h for v, b0, h in zip(X, base, hs)}, simultaneous=True)), hs, D)
    sdict.pop((0, 0, 0), None)                              # s = psi - psi0
    w = {m: -cf/2 for m, cf in sdict.items()}                # -s/2
    Fd = {(0, 0, 0): fmpq(2)}; term = {(0, 0, 0): fmpq(1)}; coef = fmpq(1)
    for n in range(1, D + 1):
        term = _pmul(term, w, D)
        coef = coef*(fmpq(1, 2) - (n - 1))/n                 # binomial(1/2, n)
        for m, cf in term.items():
            Fd[m] = Fd.get(m, fmpq(0)) + 2*coef*cf
    Fpoly = sum(sp.Rational(int(cf.p), int(cf.q))*(x - base[0])**m[0]*(y - base[1])**m[1]*(z - base[2])**m[2]
                for m, cf in Fd.items())
    out.append(("Solov'ev axisymmetric equilibrium, F F' = -1 (pressure, current, shear)", I3, one,
                solovev(psi_b, Fpoly), X, base))
    # 6. item 8 of the brief in coordinates (rho, phi, z), r = exp(rho)
    rho, ph, zz = sp.symbols('rho phi zeta')
    Aa, al, k, ell = 1, sp.Rational(3, 2), sp.Rational(2, 3), sp.Rational(1, 2)
    Lf = ph + k*rho + ell
    g8 = sp.diag(sp.exp(2*rho), sp.exp(2*rho), 1)
    out.append(("item 8 of the brief (force balance, non-Killing quasisymmetry u = -curl B)", g8, sp.exp(2*rho),
                [0, Aa*sp.exp(-rho), Aa*al*sp.exp(rho)*Lf], (rho, ph, zz), (0, 0, 0)))
    # 7. toroidal vacuum field e_phi / R  (the brief's Example)
    out.append(("toroidal vacuum field e_phi/R (the brief's Example)", I3, one, gphi, X, base))
    # 8. purely poloidal Solov'ev equilibrium (F = 0): B is orthogonal to the rotation field K = d/dphi
    out.append(("Solov'ev equilibrium with F = 0 (purely poloidal: B . K = 0 for the rotation K)", I3, one,
                solovev(psi_a, sp.Integer(0)), X, base))
    # 9. axisymmetric vacuum field grad(z^2 - R^2/2) = (-x, -y, 2z): also orthogonal to K = d/dphi
    out.append(("vacuum field (-x, -y, 2z) (poloidal: B . K = 0 for the rotation K)", I3, one,
                [-x, -y, 2*z], X, base))
    # 10. planar field B = (d_y A, -d_x A, 0), A = x^2 y + y^3/3 + x (no symmetry in the plane): B . e_z = 0
    Apl = x**2*y + y**3/3 + x - y**2
    out.append(("planar field (A_y, -A_x, 0), A = x^2 y + y^3/3 + x - y^2: B . K = 0 for K = e_z", I3, one,
                [sp.diff(Apl, y), -sp.diff(Apl, x), sp.Integer(0)], X, base))
    return out

if __name__ == '__main__':
    args = sys.argv[1:]
    only = None
    if '--only' in args:
        i = args.index('--only'); only = [int(v) for v in args[i + 1].split(',')]; del args[i:i + 2]
    alt = None
    if '--base' in args:      # alternative base point for the Cartesian backgrounds, e.g. --base 4/3,-2/5,3/7
        i = args.index('--base'); alt = tuple(sp.Rational(v) for v in args[i + 1].split(',')); del args[i:i + 2]
    dlist = [int(a) for a in args] or [5, 7, 9]
    for nb, (name, g, sg, B, coords, base) in enumerate(backgrounds(max(dlist)), start=1):
        if only and nb not in only:
            continue
        if alt is not None and nb in (1, 2, 4, 7, 8, 9, 10):
            base = alt
            name += f"   [base point {alt}]"
        print(f"\nBackground {nb}:", name, flush=True)
        for commute in (False, True):
            for d in dlist:
                n0, dims = jet_dims(g, sg, B, coords, base, d, commute=commute)
                print(f"  system ({'q' if commute else 'Q'})  d={d:2d}   dim of m-jets of truncated solutions, m=0,1,2: {dims}"
                      f"   (all truncated solutions: {n0})", flush=True)
