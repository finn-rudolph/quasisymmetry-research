"""M26 check c05: an independent invariant jet computation (sympy, exact, symbolic second jet) for the vacuum witness
system  E: Lap chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1  at a point of the symmetry line l (x-axis),
chi odd and u anti-invariant under sigma(x,y,z) = (x,-y,-z).

Levels as in the document: chi_n and u_(n-1) have level n; stage L = all equations of level <= L
(Lap chi, div u, [u,B] through degree L-2; u.B - 1 through degree L-1).

Checks (stage 2..4, all second-jet parameters symbolic):
 1. normal form of the second jet;
 2. at stage 3: grad G(0) = g (e_y - a e_z), g = 4hk + 2 chi_yzz, grad F = 2k e_x, W = 2kg, B(G)_0... ;
 3. the stage-3 relation  chi_xxz = h^2 + 2k^2 + k(r-h)/a + (1+a^2) g / (2a)   (a != 0)
    [equivalently r = h - ka - a(2h^2 - k')/k - (1+a^2) g/(2k) with k' = chi_xxz + h^2 - k^2: M25 Lemma 3 (c), M24 Lemma Phi];
 4. a = 0: g = 2k(h - r)  (X29 Lemma A);  transverse Hessian of psi at a = 0: diag(t - h, h - r) for grad psi = u x B;
 5. line functions to first order: b'/b = k, a' = t - h + ka, hence (E0): 4ks = 2(ka)' + 4kh - 4(k^2+h^2)a - (1+a^2)g;
 6. number of free coordinates at levels 3, 4 (symbol kernels floor(n/2)+3) and absence of compatibility conditions there;
 7. the quadratic part of u at zero strain along the line (Prop. 2): alpha_y = -u0''.e_y etc.
"""
import sys
import itertools
import sympy as sp

x, y, z = X = sp.symbols('x y z', real=True)
ok_all = True


def report(name, good):
    global ok_all
    ok_all &= bool(good)
    print(('PASS' if good else 'FAIL'), name)


def zero(e):
    return sp.simplify(sp.together(e)) == 0


def monos(d, parity):
    """monomials x^i y^j z^k of degree d with (j+k) % 2 == parity"""
    out = []
    for i in range(d, -1, -1):
        for j in range(d - i, -1, -1):
            k = d - i - j
            if (j + k) % 2 == parity:
                out.append((i, j, k))
    return out


def mono(m):
    return x**m[0] * y**m[1] * z**m[2]


def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in X])


def dd(v, f):
    return sum(v[i] * sp.diff(f, X[i]) for i in range(3))


def br(u, B):
    return sp.Matrix([dd(u, B[i]) - dd(B, u[i]) for i in range(3)])


def hpart(e, d):
    """homogeneous part of degree d of a polynomial in x,y,z"""
    p = sp.Poly(sp.expand(e), x, y, z)
    return sum(c * mono(m) for m, c in p.terms() if sum(m) == d)


def coeffs(e):
    e = sp.expand(e)
    if e == 0:
        return []
    return [c for c in sp.Poly(e, x, y, z).coeffs()]


L = 4
a, h, k, r, t = sp.symbols('a h k r t', real=True)
# unknown coefficients
csym = {}      # chi: level n, monomial -> symbol
usym = {}      # u component c, degree d, monomial -> symbol
chi = 0
for n in range(1, L + 1):
    for m in monos(n, 1):
        s = sp.Symbol('c%d_%d%d%d' % ((n,) + m))
        csym[(n, m)] = s
        chi += s * mono(m)
u = [0, 0, 0]
for dg in range(0, L):
    for comp in range(3):
        par = 1 if comp == 0 else 0
        for m in monos(dg, par):
            s = sp.Symbol('u%d_%d_%d%d%d' % ((comp, dg) + m))
            usym[(comp, dg, m)] = s
            u[comp] += s * mono(m)
u = sp.Matrix(u)

# normalisation of the first jet: B0 = e_z, u0 = (0, a, 1)
sub = {csym[(1, (0, 1, 0))]: 0, csym[(1, (0, 0, 1))]: 1, usym[(1, 0, (0, 0, 0))]: a, usym[(2, 0, (0, 0, 0))]: 1}
chi = chi.subs(sub)
u = u.subs(sub)


def level_unknowns(n):
    return [s for (lv, m), s in csym.items() if lv == n] + [s for (c, dg, m), s in usym.items() if dg == n - 1]


def level_equations(chi, u, n):
    B = grad(chi)
    eqs = []
    eqs += coeffs(hpart(sp.diff(chi, x, 2) + sp.diff(chi, y, 2) + sp.diff(chi, z, 2), n - 2))
    eqs += coeffs(hpart(sum(sp.diff(u[i], X[i]) for i in range(3)), n - 2))
    bk = br(u, B)
    for i in range(3):
        eqs += coeffs(hpart(bk[i], n - 2))
    eqs += coeffs(hpart(u.dot(B) - 1, n - 1))
    return eqs


import os, pickle
CACHE = os.environ.get('M26_CACHE', '')
cached = None
if CACHE and os.path.exists(CACHE):
    with open(CACHE, 'rb') as fh:
        cached = pickle.load(fh)
sol_all = {}
free = {}
for n in ([] if cached else range(2, L + 1)):
    unk = level_unknowns(n)
    eqs = [sp.expand(e.subs(sol_all)) for e in level_equations(chi, u, n)]
    eqs = [e for e in eqs if e != 0]
    A, bvec = sp.linear_eq_to_matrix(eqs, unk)
    # level 2: name the free second-jet parameters as in the document
    if n == 2:
        fix = {csym[(2, (1, 1, 0))]: h, csym[(2, (1, 0, 1))]: k, usym[(0, 1, (0, 1, 0))]: r, usym[(1, 1, (1, 0, 0))]: t}
        eqs = [e.subs(fix) for e in eqs]
        unk2 = [s for s in unk if s not in fix]
        sol = sp.solve(eqs, unk2, dict=True)
        assert len(sol) == 1
        sol = dict(sol[0]); sol.update(fix)
        free[n] = [s for s in unk2 if s not in sol]
    else:
        sol = sp.solve(eqs, unk, dict=True)
        assert len(sol) == 1, (n, len(sol))
        sol = sol[0]
        free[n] = [s for s in unk if s not in sol]
        # consistency (no compatibility condition at this level): substitute back
        resid = [sp.simplify(e.subs(sol)) for e in eqs]
        report('level %d: linear system consistent for all (a,h,k,r,t) and lower data (rank %d of %d unknowns, %d free)'
               % (n, A.rank(), len(unk), len(free[n])), all(rr == 0 for rr in resid))
    sol_all = {kk: sp.simplify(v.subs(sol)) for kk, v in sol_all.items()}
    sol_all.update(sol)

if cached:
    sol_all, free = cached
    print('(solution of levels 2..%d read from cache)' % L)
elif CACHE:
    with open(CACHE, 'wb') as fh:
        pickle.dump((sol_all, free), fh)


def trunc(e, d):
    """drop the terms of degree > d in (x,y,z)"""
    e = sp.expand(e)
    if e == 0:
        return e
    p = sp.Poly(e, x, y, z)
    return sum(c * mono(m) for m, c in p.terms() if sum(m) <= d)


chiS = sp.expand(chi.subs(sol_all))
uS = sp.Matrix([sp.expand(c.subs(sol_all)) for c in u])
B = grad(chiS)

# 1. normal form
H2 = sp.hessian(chiS, X).subs({x: 0, y: 0, z: 0})
U2 = uS.jacobian(X).subs({x: 0, y: 0, z: 0})
report('1. Hess chi(0) = [[0,h,k],[h,0,0],[k,0,0]]', H2 == sp.Matrix([[0, h, k], [h, 0, 0], [k, 0, 0]]))
report('1. Du(0) = [[0,r,ah+k],[t,0,0],[-ah-k,0,0]]',
       sp.simplify(U2 - sp.Matrix([[0, r, a * h + k], [t, 0, 0], [-a * h - k, 0, 0]])) == sp.zeros(3, 3))
report('1. free parameters at level 2: none besides (h,k,r,t)', len(free[2]) == 0)
report('6. free coordinates at levels 3, 4: %d, %d (= floor(n/2)+3 = 4, 5)' % (len(free[3]), len(free[4])),
       len(free[3]) == 4 and len(free[4]) == 5)

# 2. F, G at the point (needs the 3-jet of chi)
F = trunc(B.dot(B), 3)            # exact through degree 3 (uses chi through degree 4)
G = trunc(dd(B, F), 2)            # exact through degree 2
at0 = {x: 0, y: 0, z: 0}
gF = sp.simplify(grad(F).subs(at0))
gG = sp.simplify(grad(G).subs(at0))
g = gG[1]
report('2. grad F(0) = 2k e_x, G(0) = 0', list(gF) == [2 * k, 0, 0] and sp.simplify(G.subs(at0)) == 0)
report('2. grad G(0) = g (e_y - a e_z)', zero(gG[0]) and zero(gG[2] + a * g))
chi_yzz = sp.diff(chiS, y, z, z).subs(at0)
chi_xxz = sp.diff(chiS, x, x, z).subs(at0)
chi_xxy = sp.diff(chiS, x, x, y).subs(at0)
report('2. g = 4hk + 2 chi_yzz', zero(g - 4 * h * k - 2 * chi_yzz))
W = sp.Matrix.hstack(grad(F).subs(at0), grad(G).subs(at0), B.subs(at0)).det()
report('2. W(0) = det(grad F, grad G, B) = 2 k g', zero(W - 2 * k * g))
Hh = dd(B.subs(at0), trunc(G, 1)).subs(at0)
report('2. H(0) = B(G)(0) = -a g', zero(Hh + a * g))

# 3. stage-3 relation (multiply through by a to avoid dividing)
rel = 2 * a * chi_xxz - (2 * a * (h**2 + 2 * k**2) + 2 * k * (r - h) + (1 + a**2) * g)
report('3. 2a chi_xxz = 2a(h^2+2k^2) + 2k(r-h) + (1+a^2) g', zero(rel))
kprime = chi_xxz + h**2 - k**2          # k' = (b'/b)' at the point, see check 5
rel2 = 2 * k * r - (2 * k * h - 2 * k**2 * a - 2 * a * (2 * h**2 - kprime) - (1 + a**2) * g)
report('3. r = h - ka - a(2h^2 - k\')/k - (1+a^2) g/(2k)   (M25 Lemma 3 (c)), k\' = chi_xxz + h^2 - k^2', zero(rel2))
Phi = a * h**2 - k * (r - h)
report('3. Lemma Phi: with g = 0, a (chi_xxz - 2(h^2+k^2)) = -Phi',
       zero((a * (chi_xxz - 2 * (h**2 + k**2)) + Phi - (1 + a**2) * g / 2)))

# 4. the axis-type point a = 0
# the solution above divides by a; the stratum a = 0 is solved separately (levels 2, 3)
sol0 = {}
chi0 = chi.subs(a, 0)
u0v = u.subs(a, 0)
for n in (2, 3):
    unk = level_unknowns(n)
    eqs = [sp.expand(e.subs(sol0)) for e in level_equations(chi0, u0v, n)]
    eqs = [e for e in eqs if e != 0]
    if n == 2:
        fix = {csym[(2, (1, 1, 0))]: h, csym[(2, (1, 0, 1))]: k, usym[(0, 1, (0, 1, 0))]: r, usym[(1, 1, (1, 0, 0))]: t}
        eqs = [e.subs(fix) for e in eqs]
        so = dict(sp.solve(eqs, [v for v in unk if v not in fix], dict=True)[0]); so.update(fix)
    else:
        so = sp.solve(eqs, unk, dict=True)
        assert len(so) == 1
        so = so[0]
        nfree0 = len([v for v in unk if v not in so])
    sol0 = {kk: sp.simplify(v.subs(so)) for kk, v in sol0.items()}
    sol0.update(so)
chiA = sp.expand(chi0.subs(sol0))
BA = grad(chiA)
FA = trunc(BA.dot(BA), 2)
GA = trunc(dd(BA, FA), 1)
gA = sp.simplify(sp.diff(GA, y).subs(at0))
report('4. a = 0 (solved separately; %d free level-3 coordinates): g = 2k(h - r), W = 4k^2(h - r)   (X29 Lemma A)' % nfree0,
       zero(gA - 2 * k * (h - r)) and zero(sp.diff(GA, z).subs(at0)) and zero(sp.diff(GA, x).subs(at0)))
psi_grad = sp.Matrix([trunc(c, 1) for c in B.cross(uS)])        # grad psi = B x u (the document's convention)
Hpsi = psi_grad.jacobian(X).subs(at0)
report('4. a = 0: grad psi(0) = 0 and Hess psi(0) = diag(h - t, r - h, 0)   (grad psi = B x u)',
       all(zero(e.subs(a, 0)) for e in psi_grad.subs(at0)) and
       sp.simplify(Hpsi.subs(a, 0) - sp.diag(h - t, r - h, 0)) == sp.zeros(3, 3))
report('4. general a: grad psi(0) = B0 x u0 = -a e_x', list(sp.simplify(psi_grad.subs(at0))) == [-a, 0, 0])
report('4. Hess psi(0) is symmetric (curl(B x u) = 0 at first order)', sp.simplify(Hpsi - Hpsi.T) == sp.zeros(3, 3))

# 5. line functions to first order in x
B0 = B.subs({y: 0, z: 0})
u0 = uS.subs({y: 0, z: 0})
b = sp.sqrt(B0.dot(B0))
ser = lambda e, nmax=2: sp.series(e, x, 0, nmax).removeO()
kx = sp.simplify(ser(sp.diff(b, x) / b))
report('5. b\'/b at the point = k', zero(kx.subs(x, 0) - k))
report('5. k\' = chi_xxz + h^2 - k^2', zero(sp.diff(kx, x).subs(x, 0) - (chi_xxz + h**2 - k**2)))
epar = B0 / b
eperp = epar.cross(sp.Matrix([1, 0, 0]))                # document: e_perp = e_par x e_x ( = e_y at the point)
ax = sp.simplify(ser(b * u0.dot(eperp)))                # u0 = (e_par + a e_perp)/b
report('5. a(x) at the point = a, u0.e_par = 1/b', zero(ax.subs(x, 0) - a) and zero(ser(u0.dot(epar) * b - 1)))
aprime = sp.diff(ax, x).subs(x, 0)
report('5. a\' = t - h + ka', zero(aprime - (t - h + k * a)))
hx = sp.simplify(ser(sp.diff(B0, x).dot(eperp) / b, 1))
report('5. turning rate of B0: B0\' = b (k e_par + h e_perp)', zero(hx.subs(x, 0) - h))
s = (r + t) / 2
E0 = 4 * k * s - (2 * (kprime * a + k * aprime) + 4 * k * h - 4 * (k**2 + h**2) * a - (1 + a**2) * g)
report('5. (E0): 4ks = 2(ka)\' + 4kh - 4(k^2+h^2) a - (1+a^2) g', zero(E0))

# 7. zero strain along the line to first order and the quadratic part of u (Prop. 2)
Sxy = (sp.diff(uS[0], y) + sp.diff(uS[1], x)).subs({y: 0, z: 0}) / 2
report('7. strain on l at the point = (r+t)/2', zero(Sxy.subs(x, 0) - s))
u0pp = sp.diff(u0, x, 2).subs(x, 0)
cxy = sp.diff(uS[0], x, y).subs(at0)
cxz = sp.diff(uS[0], x, z).subs(at0)
# with zero strain at the point and to first order along the line: alpha_y = coefficient of xy in u_x = -u0''.e_y etc.
s1 = sp.simplify(sp.diff(Sxy, x).subs(x, 0))
piv = [v for v in free[3] if s1.has(v)]
solz = sp.solve([s, s1], [t, piv[0]], dict=True)[0]
report('7. zero strain on l to first order => coefficient of xy in u_x = -u0\'\'.e_y, of xz = -u0\'\'.e_z',
       zero((cxy + u0pp[1]).subs(solz)) and zero((cxz + u0pp[2]).subs(solz)))
report('7. in general: coefficient of xz in u_x + u0\'\'.e_z = -2 s h   (d/dx of S(e_x, e_par(x)) = 0)',
       zero(cxz + u0pp[2] + 2 * s * h))

print('free coordinates: level 3:', free[3], ' level 4:', free[4])
print('ALL OK' if ok_all else 'SOME CHECK FAILED')
sys.exit(0 if ok_all else 1)
