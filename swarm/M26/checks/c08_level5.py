"""M26 check c08: the first hidden condition of the zero-strain base case, by an independent jet computation.

On the second jet (a,h,k,r,t) = (1,1,1,1,-1) (zero strain at the point), with zero strain along the line imposed at
levels 3 and 4, the solvability of the level-5 equations of the witness system gives compatibility conditions on the
lower jets.  The lanes (M22 result.md Sec. 2, M24 result.md Sec. 3; X29's exporter) report that the projection to the
3-jet is ONE relation, linear in the Killing defect (alpha_y, alpha_z):
        (k3v0 - 3/2) k3v1 + (6 k3v0 + 3/2) k3v3 = 0,     k3v1 = -alpha_y/2,  k3v3 = alpha_z/2,
with k3v0 a third-jet coordinate such that W = -30 at k3v0 = 13/4 (X34).
This script derives the level-5 conditions from scratch (sympy, exact rationals) and compares:
it prints the condition(s) in terms of alpha_y, alpha_z and g = d_y G(0) (W = 2 k g = 2 g on this slice).
"""
import sys
import sympy as sp

x, y, z = X = sp.symbols('x y z', real=True)
ok_all = True


def report(name, good):
    global ok_all
    ok_all &= bool(good)
    print(('PASS' if good else 'FAIL'), name)


def monos(d, parity):
    return [(i, j, d - i - j) for i in range(d, -1, -1) for j in range(d - i, -1, -1) if (d - i) % 2 == parity]


def mono(m):
    return x**m[0] * y**m[1] * z**m[2]


def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in X])


def dd(v, f):
    return sum(v[i] * sp.diff(f, X[i]) for i in range(3))


def hpart(e, d):
    e = sp.expand(e)
    if e == 0:
        return sp.Integer(0)
    p = sp.Poly(e, x, y, z)
    return sp.Add(*[c * mono(m) for m, c in p.terms() if sum(m) == d])


def coeffs(e):
    e = sp.expand(e)
    return [] if e == 0 else list(sp.Poly(e, x, y, z).coeffs())


def trunc(e, d):
    e = sp.expand(e)
    if e == 0:
        return e
    p = sp.Poly(e, x, y, z)
    return sp.Add(*[c * mono(m) for m, c in p.terms() if sum(m) <= d])


L = 5
a, h, k, r, t = [sp.Integer(v) for v in (1, 1, 1, 1, -1)]
csym, usym = {}, {}
chi = sp.Integer(0)
for n in range(1, L + 1):
    for m in monos(n, 1):
        csym[(n, m)] = sp.Symbol('c%d_%d%d%d' % ((n,) + m))
        chi += csym[(n, m)] * mono(m)
u = [sp.Integer(0)] * 3
for dg in range(0, L):
    for comp in range(3):
        for m in monos(dg, 1 if comp == 0 else 0):
            usym[(comp, dg, m)] = sp.Symbol('u%d_%d_%d%d%d' % ((comp, dg) + m))
            u[comp] += usym[(comp, dg, m)] * mono(m)
u = sp.Matrix(u)
sub = {csym[(1, (0, 1, 0))]: 0, csym[(1, (0, 0, 1))]: 1, usym[(1, 0, (0, 0, 0))]: a, usym[(2, 0, (0, 0, 0))]: 1,
       csym[(2, (1, 1, 0))]: h, csym[(2, (1, 0, 1))]: k, usym[(0, 1, (0, 1, 0))]: r, usym[(1, 1, (1, 0, 0))]: t}
chi = chi.subs(sub)
u = u.subs(sub)


def level_unknowns(n):
    return [s for (lv, m), s in csym.items() if lv == n and s not in sub] + \
           [s for (c, dg, m), s in usym.items() if dg == n - 1 and s not in sub]


def level_equations(chi, u, n):
    B = grad(chi)
    eqs = coeffs(hpart(sum(sp.diff(chi, v, 2) for v in X), n - 2))
    eqs += coeffs(hpart(sum(sp.diff(u[i], X[i]) for i in range(3)), n - 2))
    for i in range(3):
        eqs += coeffs(hpart(dd(u, B[i]) - dd(B, u[i]), n - 2))
    eqs += coeffs(hpart(u.dot(B) - 1, n - 1))
    return eqs


def strain_line_coeff(u, j):
    """coefficient of x^j in (d_y u_x + d_x u_y)(x,0,0)"""
    e = (sp.diff(u[0], y) + sp.diff(u[1], x)).subs({y: 0, z: 0})
    return sp.expand(e).coeff(x, j)


sol = {}
free = {}
for n in (2, 3, 4):
    unk = level_unknowns(n)
    eqs = [sp.expand(e.subs(sol)) for e in level_equations(chi, u, n)]
    eqs = [e for e in eqs if e != 0]
    # zero strain along the line at this level: coefficient j = n - 2
    eqs.append(sp.expand(strain_line_coeff(u, n - 2).subs(sol)))
    so = sp.solve(eqs, unk, dict=True)
    assert len(so) == 1, (n, len(so))
    so = so[0]
    free[n] = [v for v in unk if v not in so]
    sol = {kk: sp.expand(v.subs(so)) for kk, v in sol.items()}
    sol.update(so)
    print('level %d: %d unknowns, %d free after the line condition: %s' % (n, len(unk), len(free[n]), free[n]))
report('free coordinates at levels 3, 4 with the line conditions: 3 and 4 (kernel dimensions 4, 5 minus one each)',
       len(free[3]) == 3 and len(free[4]) == 4)

# level 5: A y = b, compatibility = left kernel of A applied to b
unk5 = level_unknowns(5)
eqs5 = [sp.expand(e.subs(sol)) for e in level_equations(chi, u, 5)]
eqs5 = [e for e in eqs5 if e != 0]
A, bvec = sp.linear_eq_to_matrix(eqs5, unk5)
assert all(e.is_Rational for e in A), 'level-5 symbol must be constant on a numeric second jet'
NL = A.T.nullspace()
conds = []
for nvec in NL:
    c = sp.expand((nvec.T * bvec)[0])
    if c != 0:
        conds.append(c)
print('level 5: %d unknowns, %d equations, rank %d, left kernel %d, non-trivial compatibility conditions: %d'
      % (len(unk5), len(eqs5), A.rank(), len(NL), len(conds)))
allfree = free[3] + free[4]
# reduce the conditions to a basis (linear algebra over Q on their coefficient vectors)
polys = [sp.Poly(c, *allfree) for c in conds]
monos_all = sorted({m for p_ in polys for m in p_.monoms()})
Mx = sp.Matrix([[p_.coeff_monomial(m) for m in monos_all] for p_ in polys])
rk = Mx.rank()
print('rank of the compatibility conditions as polynomials: %d (X27: j(j+1) = 2 genuine conditions at stage 5)' % rk)
report('number of independent level-5 conditions is 2', rk == 2)
rows = Mx.rref()[0]
basis = [sum(rows[i, j] * sp.Mul(*[v**e for v, e in zip(allfree, monos_all[j])]) for j in range(len(monos_all))) for i in range(rk)]

# invariants
chiS = sp.expand(chi.subs(sol))
uS = sp.Matrix([sp.expand(c.subs(sol)) for c in u])
at0 = {x: 0, y: 0, z: 0}
alpha_y = sp.diff(uS[0], x, y).subs(at0)
alpha_z = sp.diff(uS[0], x, z).subs(at0)
B = grad(chiS)
F = trunc(B.dot(B), 2)
G = trunc(dd(B, F), 1)
g = sp.expand(sp.diff(G, y).subs(at0))
print('alpha_y =', alpha_y, ';  alpha_z =', alpha_z, ';  g =', g)
# eliminate the level-4 coordinates from the two conditions: find the combination free of level-4 coordinates
E = sp.groebner(basis, *(free[4] + free[3]), order='lex')
proj = [e for e in E.exprs if not any(e.has(v) for v in free[4])]
print('conditions on the 3-jet alone (elimination of the level-4 coordinates):', len(proj))
ay, az, gg = sp.symbols('alpha_y alpha_z g')
# express the level-3 free coordinates through (alpha_y, alpha_z, g)
inv_sol = sp.solve([alpha_y - ay, alpha_z - az, g - gg], free[3], dict=True)
report('the three free level-3 coordinates are (alpha_y, alpha_z, g) up to an invertible affine map', len(inv_sol) == 1)
for e in proj:
    ee = sp.factor(sp.expand(e.subs(inv_sol[0])))
    print('   3-jet condition:', ee)
# comparison with the lanes' relation: (k3v0 - 3/2) k3v1 + (6 k3v0 + 3/2) k3v3 = 0 with k3v1 = -alpha_y/2, k3v3 = alpha_z/2
# and W = 2 g = -30 at k3v0 = 13/4: if k3v0 = p + q g, the relation reads
#   -(p + q g - 3/2) alpha_y/2 + (6 (p + q g) + 3/2) alpha_z/2 = 0.
if len(proj) == 1:
    e = sp.expand(proj[0].subs(inv_sol[0]))
    P = sp.Poly(e, ay, az, gg)
    report('the 3-jet condition is linear in (alpha_y, alpha_z) and bilinear with g, without constant term',
           P.total_degree() == 2 and all(m[0] + m[1] == 1 for m in P.monoms()))
    cy0, cyg = P.coeff_monomial(ay), P.coeff_monomial(ay * gg)
    cz0, czg = P.coeff_monomial(az), P.coeff_monomial(az * gg)
    pp, qq = sp.symbols('p q')
    # proportionality of (cy0 + cyg g, cz0 + czg g) with (-(p + q g - 3/2), 6 (p + q g) + 3/2) for all g
    lam = sp.Symbol('lam')
    eqs = [cy0 + lam * (pp - sp.Rational(3, 2)), cyg + lam * qq, cz0 - lam * (6 * pp + sp.Rational(3, 2)), czg - lam * 6 * qq,
           pp + qq * (-15) - sp.Rational(13, 4)]
    fit = sp.solve(eqs, [pp, qq, lam], dict=True)
    print('   fit of k3v0 = p + q g to the lanes\' relation and to W(k3v0 = 13/4) = -30:', fit)
    report('the independent level-5 condition equals the lanes\' relation (a consistent affine map k3v0 = p + q g exists)',
           len(fit) == 1)
print('ALL OK' if ok_all else 'SOME CHECK FAILED')
sys.exit(0 if ok_all else 1)
