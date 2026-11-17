"""Worked example for the guide (swarm/M29/guide.tex, Section "Jets"): low-order jets of the vacuum witness system

    E:   Laplace(chi) = 0,   div u = 0,   [u, grad chi] = 0,   u . grad chi = 1        (B = grad chi).

A "jet" is a pair of polynomials (chi, u) at the origin.  The homogeneous parts chi_n (degree n) and u_(n-1)
(degree n - 1) have LEVEL n.  The equations of level n are the parts of degree n - 2 of the first three equations
and the part of degree n - 1 of the last one; they are LINEAR in the unknowns of level n, with a matrix A_n that
depends only on (B(0), u(0)) and a right-hand side b_n that is a polynomial in the lower levels.  So:

    kernel of A_n     = the new free parameters of level n,
    cokernel of A_n   = the compatibility conditions that b_n (i.e. the lower levels) must satisfy.

Part 0: the two identities behind the compatibility conditions (Section 4.2 of the guide).
Part A: general jets, levels 2-4: the counts (kernel n + 5, cokernel (n-2)^2, of which C(n-2,2) are not identities),
        and the first genuine condition (level 4) in closed form: Laplace(u . grad |B|^2)(0) = 0.
Part B: jets invariant under the half-turn about the x-axis (stellarator symmetry, base point on the line):
        the second jet (a,h,k,r,t), W = 2 k g at third order, the counts of levels 2-5, and the two genuine
        conditions of level 5 in closed form.
        Then the kernel dimensions of the invariant tower for levels 2-10 at a = 1 and at the axis-type point a = 0
        (they agree: these are the unknowns of the finite statement (AX)).
Part C: two exact fields: a Solov'ev tokamak in the one-system form (u, C, D explicit) and a helicoid vacuum field
        with a witness that is NOT a Killing field (W = 0 there).
Part D: an explicit COMPLEX solution of E whose witness is not a Killing field: its strain is non-zero but nilpotent
        (isotropic), which is impossible for real fields.

Run (from the repository root):  .venv/bin/python swarm/M29/worked_example.py     (sympy only; about a minute)
                            or:  swarm/sw run M29 swarm/M29/worked_example.py
"""
import itertools
import sympy as sp

x, y, z = X = sp.symbols('x y z', real=True)
grad = lambda f: sp.Matrix([sp.diff(f, v) for v in X])
div = lambda v: sum(sp.diff(v[i], X[i]) for i in range(3))
lap = lambda f: sum(sp.diff(f, v, 2) for v in X)
along = lambda v, f: sum(v[i] * sp.diff(f, X[i]) for i in range(3))            # v . grad f
bracket = lambda u, B: sp.Matrix([along(u, B[i]) - along(B, u[i]) for i in range(3)])


def monomials(d, parity=None):
    """monomials of degree d; parity = 0 / 1 keeps those of even / odd degree in (y, z)"""
    return [x**i * y**j * z**(d - i - j) for i in range(d, -1, -1) for j in range(d - i, -1, -1)
            if parity is None or (d - i) % 2 == parity]


def part(e, d):
    """homogeneous part of degree d of a polynomial in x, y, z, as a list of coefficients"""
    p = sp.Poly(sp.expand(e), x, y, z)
    return [c for m, c in p.terms() if sum(m) == d]


def level_system(chi, u, n, invariant):
    """the equations of level n for the jet (chi, u), as a list of expressions"""
    B = grad(chi)
    eqs = part(lap(chi), n - 2) + part(div(u), n - 2) + part(u.dot(B) - 1, n - 1)
    for c in bracket(u, B):
        eqs += part(c, n - 2)
    return [e for e in eqs if e != 0] if invariant else eqs


def tower(top, invariant, level1, numeric=None):
    """Solve the levels 2..top-1 with symbolic kernel coordinates; return the jet, the kernel coordinates and,
    for every level, (unknowns, equations, rank, kernel, cokernel) and the compatibility conditions."""
    chi, u = level1
    table, kernel_coords, conditions = [], {}, {}
    for n in range(2, top + 1):
        pc = 1 if invariant else None                                   # chi is odd under (y,z) -> (-y,-z)
        pu = [1, 0, 0] if invariant else [None] * 3                     # u_x odd, u_y and u_z even
        cs = [sp.Symbol('c%d_%d' % (n, i)) for i, _ in enumerate(monomials(n, pc))]
        chi_n = sum(c * m for c, m in zip(cs, monomials(n, pc)))
        us, u_n = [], []
        for comp in range(3):
            s = [sp.Symbol('u%d_%d_%d' % (n, comp, i)) for i, _ in enumerate(monomials(n - 1, pu[comp]))]
            us += s
            u_n.append(sum(c * m for c, m in zip(s, monomials(n - 1, pu[comp]))))
        unknowns = cs + us
        eqs = level_system(chi + chi_n, u + sp.Matrix(u_n), n, invariant)
        A, b = sp.linear_eq_to_matrix(eqs, unknowns)                    # A w = b
        assert not A.free_symbols - (numeric or set()), 'A_n depends on level 1 only'
        rank = A.rank()
        left = A.T.nullspace()                                          # cokernel
        conditions[n] = [sp.factor(sp.expand((v.T * b)[0])) for v in left]
        table.append((n, len(unknowns), len(eqs), rank, len(unknowns) - rank, len(eqs) - rank))
        if n == top:
            break
        # general solution of level n: particular solution + kernel coordinates k<n>v<j>
        sol, params = A.gauss_jordan_solve(b)
        ks = [sp.Symbol('k%dv%d' % (n, j)) for j in range(len(params))]
        sol = sol.subs(dict(zip(params, ks)))
        kernel_coords[n] = ks
        repl = dict(zip(unknowns, sol))
        chi, u = sp.expand(chi + chi_n.subs(repl)), sp.expand(u + sp.Matrix(u_n).subs(repl))
    return chi, u, kernel_coords, table, conditions


def show(table):
    print('   level  unknowns  equations  rank  kernel  cokernel')
    for row in table:
        print('   %5d  %8d  %9d  %4d  %6d  %8d' % row)


def span_dim(polys, gens):
    """dimension of the linear span of some polynomials in the variables gens"""
    polys = [sp.Poly(p, *gens) for p in polys if p != 0]
    mons = sorted({m for p in polys for m in p.monoms()})
    return sp.Matrix([[p.coeff_monomial(m) for m in mons] for p in polys]).rank() if polys else 0


# ------------------------------------------------------------------------------------------------------------
print('PART 0. Two identities (harmonic chi, arbitrary polynomial u)')
chi = sp.expand(sp.re(sp.expand((x + sp.I * y)**4)) + 3 * sp.im(sp.expand((y + sp.I * z)**3))
                - 2 * sp.re(sp.expand((x + sp.I * z)**5)) + x * y * z + z + 2 * x * z - y * z)
u = sp.Matrix([x**2 * z - 3 * y + x * y * z, 2 * x - y**2 * z + z**3, 1 + x * y - 5 * z**2 * x + y**3])
assert sp.expand(lap(chi)) == 0
B = grad(chi)
F = B.dot(B)
h = sp.hessian(chi, X)
S = (u.jacobian(X) + u.jacobian(X).T) / 2
key = along(u, F) - along(B, u.dot(B)) - B.dot(bracket(u, B))
assert sp.expand(key) == 0
print('   u.grad F = B.grad(u.B) + B.[u,B]                                       (curl B = 0):  OK')
contract = lambda P, Q: sum(P[i, j] * Q[i, j] for i in range(3) for j in range(3))
rhs = (2 * div(S * grad(F)) + 4 * contract(h, S.applyfunc(lambda e: along(B, e)))
       + 4 * contract(h, bracket(u, B).jacobian(X)) - grad(F).dot(grad(div(u))))
assert sp.expand(lap(along(u, F)) - rhs) == 0
print('   Laplace(u.grad F) = 2 div(S grad F) + 4 Hess(chi):(B.grad)S + 4 Hess(chi):grad[u,B] - grad F.grad(div u):  OK')


def lie_sym(v, T):
    """Lie derivative of a symmetric 2-tensor T along v: (v.grad)T_ij + T_kj d_i v_k + T_ik d_j v_k"""
    Dv = v.jacobian(X)                                                  # Dv[k, i] = d_i v_k
    return T.applyfunc(lambda e: along(v, e)) + Dv.T * T + T * Dv


Dbr = bracket(u, B).jacobian(X)
transport = lie_sym(u, h) - lie_sym(B, S) - (Dbr + Dbr.T) / 2
assert transport.applyfunc(sp.expand) == sp.zeros(3, 3)
print('   L_u Hess(chi) = L_B S + sym grad[u,B]   (so L_B S = L_u Hess(chi) on solutions):  OK')
A_skew = (u.jacobian(X) - u.jacobian(X).T) / 2
alt = (S.applyfunc(lambda e: along(B, e)) - h.applyfunc(lambda e: along(u, e)) - (h * A_skew - A_skew * h)
       - (lie_sym(B, S) - lie_sym(u, h)))
assert alt.applyfunc(sp.expand) == sp.zeros(3, 3)
print('   equivalently (B.grad)S - (u.grad)Hess(chi) - [Hess(chi), A_u] = L_B S - L_u Hess(chi):  OK')

# ------------------------------------------------------------------------------------------------------------
print('\nPART A. General jets at a point; normal form B(0) = e_z, u(0) = (a, 0, 1) with a = 2/3')
a0 = sp.Rational(2, 3)
chi, u, kc, table, cond = tower(4, False, (z, sp.Matrix([a0, 0, 1])))
show(table)
for n, unk, eq, rank, ker, coker in table:
    assert ker == n + 5 and coker == (n - 2)**2
print('   kernel = n + 5 and cokernel = (n-2)^2 at n = 2, 3, 4: OK')
coords = kc[2] + kc[3]
genuine = [c for c in cond[4] if c != 0]
print('   level 4: %d cokernel vectors, their conditions span a space of dimension %d'
      % (len(cond[4]), span_dim(genuine, coords)))
F = sum(c**2 for c in grad(chi))                                        # |B|^2 of the stage-3 jet
closed_form = sp.expand(lap(along(u, F)).subs({x: 0, y: 0, z: 0}))
ratio = sp.cancel(genuine[0] / closed_form)
assert span_dim(genuine, coords) == 1 and ratio.is_Rational and ratio != 0
print('   the one genuine condition is a constant multiple of Laplace(u . grad |B|^2)(0) of the stage-3 jet: OK')
print('   (a polynomial with %d terms in the %d kernel coordinates of levels 2 and 3)'
      % (len(sp.Poly(closed_form, *coords).terms()), len(coords)))

# ------------------------------------------------------------------------------------------------------------
print('\nPART B. Jets invariant under (x,y,z) -> (x,-y,-z); B(0) = e_z, u(0) = (0, a, 1), a symbolic')
a = sp.Symbol('a')
chi, u, kc, table, cond = tower(3, True, (z, sp.Matrix([0, a, 1])), numeric={a})
show(table[:1])
print('   level 2: the 4 kernel coordinates are the second jet (h, k, r, t); solving by hand gives')
h, k, r, t = sp.symbols('h k r t')
chi2 = z + h * x * y + k * x * z
u1 = sp.Matrix([r * y + (a * h + k) * z, a + t * x, 1 - (a * h + k) * x])
assert all(e == 0 for e in level_system(chi2, u1, 2, True))
print('     Hess chi(0) = [[0,h,k],[h,0,0],[k,0,0]],  Du(0) = [[0,r,ah+k],[t,0,0],[-ah-k,0,0]]:  level 2 holds')
strain = (u1.jacobian(X) + u1.jacobian(X).T) / 2
assert strain.subs({x: 0, y: 0, z: 0}) == sp.Matrix([[0, (r + t) / 2, 0], [(r + t) / 2, 0, 0], [0, 0, 0]])
print('     strain of u at 0: the single entry S_xy = (r + t)/2 =: s')

# level 3 on top of the hand-made second jet, everything symbolic
cs = sp.symbols('c0:6')                                                 # x^2 y, x^2 z, y^3, y^2 z, y z^2, z^3
assert len(cs) == len(monomials(3, 1))
chi3 = chi2 + sum(c * m for c, m in zip(cs, monomials(3, 1)))
us = sp.symbols('w0:10')
mx, me = monomials(2, 1), monomials(2, 0)
u2 = u1 + sp.Matrix([us[0] * mx[0] + us[1] * mx[1], sum(c * m for c, m in zip(us[2:6], me)),
                     sum(c * m for c, m in zip(us[6:10], me))])
sol3 = sp.solve(level_system(chi3, u2, 3, True), list(cs) + list(us), dict=True)[0]
free3 = [v for v in list(cs) + list(us) if v not in sol3]
chi3, u2 = chi3.subs(sol3), u2.subs(sol3)
B = grad(chi3)
Fs = B.dot(B)
G = along(B, Fs)
W = (grad(Fs).cross(grad(G))).dot(B)
at0 = {x: 0, y: 0, z: 0}
g = sp.diff(G, y).subs(at0)
print('   level 3: 16 unknowns, 13 equations, %d free (%s)' % (len(free3), ', '.join(map(str, free3))))
assert sp.expand(W.subs(at0) - 2 * k * g) == 0
assert sp.expand(sp.diff(G, z).subs(at0) + a * g) == 0 and sp.diff(G, x).subs(at0) == 0
assert sp.expand(grad(Fs).subs(at0) - sp.Matrix([2 * k, 0, 0])) == sp.zeros(3, 1)
print('     grad F(0) = 2k e_x,  grad G(0) = g (e_y - a e_z),  W(0) = 2 k g:  OK')
chixxz = sp.diff(chi3, x, x, z).subs(at0)
assert sp.expand(2 * a * chixxz - (2 * a * (h**2 + 2 * k**2) + 2 * k * (r - h) + (1 + a**2) * g)) == 0
print('     2a chi_xxz = 2a(h^2 + 2k^2) + 2k(r - h) + (1 + a^2) g:  OK   (at a = 0:  g = 2k(h - r))')

print('   counts of the invariant tower at the second jet (a,h,k,r,t) = (1,1,1,2,-1):')
chi, u, kc, table, cond = tower(5, True, (z, sp.Matrix([0, 1, 1])))
show(table)
assert [row[4] for row in table] == [n // 2 + 3 for n in range(2, 6)]
coords = kc[2] + kc[3] + kc[4]
second_jet = dict(zip(kc[2], sp.solve([sp.diff(chi, x, y).subs(at0) - 1, sp.diff(chi, x, z).subs(at0) - 1,
                                       sp.diff(u[0], y).subs(at0) - 2, sp.diff(u[1], x).subs(at0) + 1], kc[2],
                                      dict=True)[0].values()))
genuine = [sp.expand(c.subs(second_jet)) for c in cond[5]]
genuine = [c for c in genuine if c != 0]
lower = kc[3] + kc[4]
chi, u = chi.subs(second_jet), u.subs(second_jet)
F = sum(c**2 for c in grad(chi))
Phi = lap(along(u, F))                                                  # odd under the half-turn
closed = [sp.expand(sp.diff(Phi, v).subs(at0)) for v in (y, z)]
assert all(c == 0 for c in cond[3] + cond[4])
print('   levels 3, 4: every cokernel vector gives an identity (no condition).')
print('   level 5: %d cokernel vectors; their conditions span a space of dimension %d'
      % (len(cond[5]), span_dim(genuine, lower)))
assert span_dim(genuine, lower) == 2 and span_dim(genuine + closed, lower) == 2 and span_dim(closed, lower) == 2
print('   it is spanned by d_y and d_z of Laplace(u . grad |B|^2) at 0, computed from the stage-4 jet: OK')
for name, c in zip(('d_y', 'd_z'), closed):
    p = sp.Poly(c, *lower)
    print('     %s: %d terms, total degree %d, degree %d in the level-4 coordinates'
          % (name, len(p.terms()), p.total_degree(), sp.Poly(c, *kc[4]).total_degree()))


def invariant_kernel(n, a_val):
    """dim ker A_n for invariant jets at B(0) = e_z, u(0) = (0, a, 1): A_n depends only on these values, so it is
    the matrix of the level-n equations on top of the trivial lower levels chi = z, u = u(0)"""
    cs = [sp.Symbol('c_%d' % i) for i in range(len(monomials(n, 1)))]
    chi_n = sum(c * m for c, m in zip(cs, monomials(n, 1)))
    unk, u_n = list(cs), []
    for comp, par in enumerate((1, 0, 0)):
        s = [sp.Symbol('w%d_%d' % (comp, i)) for i in range(len(monomials(n - 1, par)))]
        unk += s
        u_n.append(sum(c * m for c, m in zip(s, monomials(n - 1, par))))
    eqs = level_system(z + chi_n, sp.Matrix([0, a_val, 1]) + sp.Matrix(u_n), n, True)
    A, b = sp.linear_eq_to_matrix(eqs, unk)
    assert b == sp.zeros(len(eqs), 1)
    return len(unk) - A.rank()


kers = {a_val: [invariant_kernel(n, a_val) for n in range(2, 11)] for a_val in (1, 0)}
print('   kernel dimensions of the invariant tower, levels 2..10:')
print('     a = 1 (generic point of the line):        ', kers[1])
print('     a = 0 (axis-type point, u(0) || B(0)):     ', kers[0])
assert kers[1] == kers[0] == [n // 2 + 3 for n in range(2, 11)]
print('   identical, = floor(n/2) + 3: at stage 10 there are %d kernel coordinates of levels 3..10'
      % sum(kers[0][1:]))
print('   (at a = 0 the level-3 relation above fixes g = 2k(h - r) and leaves chi_xxz free instead)')

# ------------------------------------------------------------------------------------------------------------
print('\nPART C. Two exact fields')
R, ph, Z, c = sp.symbols('R phi Z c', positive=True)


def curl_cyl(v):                                                        # components (R, phi, Z), axisymmetric
    return sp.Matrix([-sp.diff(v[1], Z), sp.diff(v[0], Z) - sp.diff(v[2], R), sp.diff(R * v[1], R) / R])


psi = (R**2 - 1)**2 + c * R**2 * Z**2
Bs = sp.Matrix([2 * c * R * Z, 1 / R, -4 * (R**2 - 1) - 2 * c * Z**2])     # Solov'ev: B = (K x grad psi + K)/R^2
p = -(8 + 2 * c) * psi
gp = sp.Matrix([sp.diff(p, R), 0, sp.diff(p, Z)])
C, D = -(8 + 2 * c), 0
us_ = (C * Bs + gp.cross(Bs)) / Bs.dot(Bs)
assert sp.simplify(us_ - sp.Matrix([0, C * R, 0])) == sp.zeros(3, 1)
assert sp.simplify(curl_cyl(Bs) + us_ + D * Bs) == sp.zeros(3, 1)
assert sp.simplify(sp.diff(R * Bs[0], R) / R + sp.diff(Bs[2], Z)) == 0 and sp.simplify(Bs.dot(gp)) == 0
print('   Solov\'ev: psi = (R^2-1)^2 + c R^2 Z^2, p = -(8+2c) psi, B = (2cRZ, 1/R, -4(R^2-1) - 2cZ^2):')
print('     curl B = -u - D B with u = (C B + grad p x B)/|B|^2 = C R e_phi, C = -(8 + 2c), D = 0:  OK')

al = sp.Function('alpha')(R)
d_, c_ = sp.symbols('c_phi c_Z', nonzero=True)
Bh = sp.Matrix([0, d_ / R, c_])                                           # helicoid field grad(c_phi phi + c_Z Z)
uh = sp.Matrix([0, R * al, (1 - al * d_) / c_])                           # u = alpha d_phi + beta d_Z, alpha c_phi + beta c_Z = 1
assert sp.simplify(curl_cyl(Bh)) == sp.zeros(3, 1) and sp.simplify(uh.dot(Bh) - 1) == 0
# div u = 0 and [u, B] = 0 hold because nothing depends on (phi, Z) and u, B have no R-component;
# check the bracket in Cartesian components at phi = 0:  [u,B] = (u.grad)B - (B.grad)u
xx, yy, zz = sp.symbols('xx yy zz', real=True)
rr = sp.sqrt(xx**2 + yy**2)
cart = lambda v: sp.Matrix([-yy / rr * v[1], xx / rr * v[1], v[2]]).subs(R, rr)
Bc, uc = cart(Bh), cart(uh)
Y = (xx, yy, zz)
brk = sp.Matrix([sum(uc[j] * sp.diff(Bc[i], Y[j]) - Bc[j] * sp.diff(uc[i], Y[j]) for j in range(3)) for i in range(3)])
assert sp.simplify(brk.doit()) == sp.zeros(3, 1)
assert sp.simplify(sum(sp.diff(uc[i], Y[i]) for i in range(3)).doit()) == 0
S = ((uc.jacobian(Y) + uc.jacobian(Y).T) / 2).doit()
Fh = Bc.dot(Bc)
Gh = sum(Bc[i] * sp.diff(Fh, Y[i]) for i in range(3))
assert sp.simplify(Gh) == 0
norm2 = sp.simplify(((S * S).trace() / 2).subs({yy: 0, xx: R}))             # = S_{R phi}^2 + S_{R Z}^2
assert sp.simplify(norm2 - sp.diff(al, R)**2 * (R**2 * c_**2 + d_**2) / (4 * c_**2)) == 0
print('   helicoid field B = (c_phi/R) e_phi + c_Z e_Z, u = alpha(R) R e_phi + beta(R) e_Z, alpha c_phi + beta c_Z = 1:')
print('     E holds for every function alpha;  G = B . grad|B|^2 = 0, so W = 0;')
print('     |strain of u|^2 = alpha\'(R)^2 (R^2 c_Z^2 + c_phi^2)/(4 c_Z^2): u is Killing iff alpha is constant')

# ------------------------------------------------------------------------------------------------------------
print('\nPART D. A complex solution of E with a non-Killing witness (isotropic vector v = (1, i, 0))')
zeta = x + sp.I * y                                                     # v . grad(zeta) = 1 + i*i = 0
f_hol, c_hol = zeta**3, zeta**2                                         # any two polynomials in zeta would do
chi_c = z + f_hol
v_iso = sp.Matrix([1, sp.I, 0])
u_c = sp.Matrix([0, 0, 1]) + c_hol * v_iso
B_c = grad(chi_c)
assert sp.expand(lap(chi_c)) == 0 and sp.expand(div(u_c)) == 0
assert bracket(u_c, B_c).applyfunc(sp.expand) == sp.zeros(3, 1) and sp.expand(u_c.dot(B_c) - 1) == 0
print('   chi = z + zeta^3, u = e_z + zeta^2 (1, i, 0), zeta = x + i y:  Laplace chi = 0, div u = 0, [u, B] = 0, u.B = 1')
S_c = ((u_c.jacobian(X) + u_c.jacobian(X).T) / 2).applyfunc(sp.expand)
assert S_c == (2 * zeta * v_iso * v_iso.T).applyfunc(sp.expand) and (S_c * B_c).applyfunc(sp.expand) == sp.zeros(3, 1)
assert (S_c * S_c).applyfunc(sp.expand) == sp.zeros(3, 3)
print('   strain S = 2 zeta v v^T != 0 with S B = 0, tr S = 0 and S^2 = 0: all eigenvalues 0, yet u is not Killing')
F_c = sp.expand(B_c.dot(B_c))                                           # complex bilinear "|B|^2"
h_c = sp.hessian(chi_c, X)
assert F_c == 1 and sum(h_c[i, j]**2 for i in range(3) for j in range(3)).expand() == 0
print('   B.B = 1 although Hess chi = 6 zeta v v^T != 0: Bochner\'s Laplace F = 2 |Hess chi|^2 is no positivity over C')
print('\nALL OK')
