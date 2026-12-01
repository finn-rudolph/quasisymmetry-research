"""Common code: formal power series truncation of the system (Xi) at Gamma_0 = {x = z = 0}, x = R - 1.

Equations (derived in derive.py, equal to the lane's (Xi) up to the unit factors i n/R^3, -i n/R, i n/R^2, i n/R^2),
written with m := i n (n enters only through i n):
  E1 = R^3 (f_x P_x + f_z P_z) + 2 m R P + 2 A + m R (A f_x + Z f_z)
  E2 = A + R A_x + m R P + R Z_z
  E3 = R^2 (2 f_x A_x + f_z A_z + f_z Z_x) + m A + R^2 P_x
  E4 = R^2 (f_x Z_x + 2 f_z Z_z + f_x A_z) + m Z + R^2 P_z
Coefficient of x^i z^j in E1 involves unknowns of degree <= i+j; in E2, E3, E4 unknowns of degree <= i+j+1.
Truncation T_d: unknowns of degree <= d; equations E1 of degree <= d1 (d1 = d, or d-1 as in the lane) and E2..E4 of
degree <= d-1. Every formal solution's d-jet solves T_d (these equations contain no unknown of degree > d).
"""
import sympy as sp

x, z, m = sp.symbols('x z m')
al, be, ga, de = sp.symbols('alpha beta gamma delta')
R = 1 + x


def lap2(F):
    return sp.diff(F, x, 2) + sp.diff(F, z, 2)


def harmonic_f(D, a=al, b=be, c=ga, d=de, free_prefix='eps'):
    """axisymmetric harmonic f = O(3): (1+x) lap2 f + f_x = 0 degree by degree.  f3, f4 as in the lane;
    for k >= 5: a particular solution normalised by [x^k] = [x^(k-1) z] = 0, plus eps_k Re(x+iz)^k + epsp_k Im(x+iz)^k.
    Returns (f, list of free symbols of degree >= 5)."""
    fs = {3: a * (x**3 - 3 * x * z**2) + b * (3 * x**2 * z - z**3),
          4: (-sp.Rational(3, 2) * a * x**2 * z**2 - b * x * z**3 + sp.Rational(1, 2) * a * z**4
              + c * (x**4 - 6 * x**2 * z**2 + z**4) + d * (4 * x**3 * z - 4 * x * z**3))}
    free = []
    for k in range(5, D + 1):
        rhs = sp.expand(-(x * lap2(fs[k - 1]) + sp.diff(fs[k - 1], x)))
        cs = sp.symbols(f'_c{k}_0:{k + 1}')
        F = sum(cs[j] * x**(k - j) * z**j for j in range(2, k + 1))
        sol = sp.solve(sp.Poly(sp.expand(lap2(F) - rhs), x, z).coeffs(), cs[2:], dict=True)
        assert len(sol) == 1
        Fp = sp.expand(F.subs(sol[0]))
        assert not (Fp.free_symbols & set(cs)), 'particular solution not unique?'
        e1, e2 = sp.symbols(f'{free_prefix}{k} {free_prefix}p{k}')
        re_w = sum(sp.binomial(k, j) * (-1)**(j // 2) * x**(k - j) * z**j for j in range(0, k + 1, 2))
        im_w = sum(sp.binomial(k, j) * (-1)**((j - 1) // 2) * x**(k - j) * z**j for j in range(1, k + 1, 2))
        assert sp.expand(re_w + sp.I * im_w - (x + sp.I * z)**k) == 0
        fs[k] = sp.expand(Fp + e1 * re_w + e2 * im_w)
        free += [e1, e2]
    f = sp.expand(sum(fs.values()))
    # check: (1+x) lap2 f + f_x vanishes in degrees <= D-2
    res = sp.Poly(sp.expand(R * lap2(f) + sp.diff(f, x)), x, z)
    bad = [c for (i, j), c in res.terms() if i + j <= D - 2 and sp.expand(c) != 0]
    assert not bad, bad
    return f, free


def generic_poly(k, name):
    cs = sp.symbols(f'{name}_0:{k + 1}')
    return sum(cs[j] * x**(k - j) * z**j for j in range(k + 1)), list(cs)


def unknowns(d):
    U = {}
    for s in 'apw':
        for k in range(d + 1):
            for i in range(k + 1):
                U[(s, i, k - i)] = sp.Symbol(f'{s}_{i}_{k - i}')
    return U


def truncate(e, deg):
    p = sp.Poly(sp.expand(e), x, z)
    return {(i, j): c for (i, j), c in p.terms() if i + j <= deg}


def equations(d, f, d1=None, mval=m):
    """coefficient dicts of E1..E4 for the truncation T_d (E1 up to degree d1)."""
    if d1 is None:
        d1 = d
    U = unknowns(d)
    A = sum(U[('a', i, j)] * x**i * z**j for (s, i, j) in U if s == 'a')
    P = sum(U[('p', i, j)] * x**i * z**j for (s, i, j) in U if s == 'p')
    Z = sum(U[('w', i, j)] * x**i * z**j for (s, i, j) in U if s == 'w')
    # f only matters up to degree d1+1 (E1) / d (E2-E4); drop higher terms to keep the expansion small
    fp = sp.Poly(sp.expand(f), x, z)
    fcut = sum(c * x**i * z**j for (i, j), c in fp.terms() if i + j <= max(d1 + 1, d))
    fx, fz = sp.diff(fcut, x), sp.diff(fcut, z)
    D = sp.diff
    E1 = R**3 * (fx * D(P, x) + fz * D(P, z)) + 2 * mval * R * P + 2 * A + mval * R * (A * fx + Z * fz)
    E2 = A + R * D(A, x) + mval * R * P + R * D(Z, z)
    E3 = R**2 * (2 * fx * D(A, x) + fz * D(A, z) + fz * D(Z, x)) + mval * A + R**2 * D(P, x)
    E4 = R**2 * (fx * D(Z, x) + 2 * fz * D(Z, z) + fx * D(A, z)) + mval * Z + R**2 * D(P, z)
    return U, {'E1': truncate(E1, d1), 'E2': truncate(E2, d - 1), 'E3': truncate(E3, d - 1), 'E4': truncate(E4, d - 1)}


def schedule(d, d1=None):
    """(equation, monomial, pivot unknown or None) in the order used; pivots chosen by the degree structure:
    E3 deg k-1 -> p_{i+1,j}; E4 z^{k-1} -> p_{0,k}; E4 x^{k-1} -> w_{k-1,0} (k >= 2); other E4 deg k-1 -> constraint;
    E1 deg k -> a_{i,j}; E2 deg k-1 -> w_{i,j+1}."""
    if d1 is None:
        d1 = d
    S = []
    for k in range(d + 1):
        if k >= 1:
            for i in range(k):
                S.append(('E3', (i, k - 1 - i), ('p', i + 1, k - 1 - i)))
            S.append(('E4', (0, k - 1), ('p', 0, k)))
            for i in range(1, k):
                S.append(('E4', (i, k - 1 - i), ('w', k - 1, 0) if i == k - 1 else None))
        if k <= d1:
            for i in range(k + 1):
                S.append(('E1', (i, k - i), ('a', i, k - i)))
        if k >= 1:
            for i in range(k):
                S.append(('E2', (i, k - 1 - i), ('w', i, k - i)))
    return S


def is_unit(c, mval=m):
    c = sp.factor(c)
    if c == 0:
        return False
    if mval == m:
        return c.free_symbols <= {m} and sp.Poly(sp.numer(sp.together(c)), m).is_monomial
    return c.free_symbols == set() and c != 0


def eliminate(U, E, S, mval=m, verbose=False):
    sol = {}
    cons = []
    for (eq, mon, piv) in S:
        e = sp.expand(E[eq].get(mon, sp.Integer(0)).xreplace(sol))
        if piv is None:
            cons.append(((eq, mon), e))
            continue
        v = U[piv]
        c = sp.expand(e.coeff(v))
        assert is_unit(c, mval), (eq, mon, piv, sp.factor(c))
        rest = sp.expand(e - c * v)
        assert not rest.has(v)
        val = sp.expand(-rest / c)
        for k in list(sol):
            if sol[k].has(v):
                sol[k] = sp.expand(sol[k].xreplace({v: val}))
        sol[v] = val
        if verbose:
            print('solved', piv, 'from', eq, mon, 'pivot coeff', sp.factor(c))
    cons = [(lab, sp.expand(e.xreplace(sol))) for lab, e in cons]
    return sol, cons
