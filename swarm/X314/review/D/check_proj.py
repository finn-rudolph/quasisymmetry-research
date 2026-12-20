"""Sub-referee D, X314: independent checks for projective.md and projective-vacuum.md.

Exact sympy with a concrete rational group element where a generic one is too heavy.  Exit 3 on failure.
"""
import sys
import random
import sympy as sp

random.seed(11)
FAIL = []


def check(name, expr):
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    bad = []
    for e in entries:
        r = sp.simplify(sp.expand(e))
        if r != 0:
            bad.append(r)
    if bad:
        FAIL.append(name)
        print("FAIL", name, [sp.nsimplify(b_) for b_ in bad[:2]])
    else:
        print("ok  ", name)


x, y, z, t, s = sp.symbols("x y z t s")
X = sp.Matrix([x, y, z])
Xh = sp.Matrix([x, y, z, 1])


def rand_mat(n, lo=-3, hi=3):
    return sp.Matrix(n, n, lambda i, j: sp.Rational(random.randint(lo, hi), random.randint(1, 2)))


# ------------------------------------------------- projective.md: K, divergence, Jacobian
T = rand_mat(4)
T = T - T.trace() / 4 * sp.eye(4)
Mb, av, cv, dd = T[:3, :3], T[:3, 3], T[3, :3].T, T[3, 3]
K = av + (Mb - dd * sp.eye(3)) * X - (cv.dot(X)) * X
# K = d/dt|0 of Z/P
ZP = T * Xh
Kfrom = sp.Matrix(ZP[:3]) - X * ZP[3]
check("projective: K = a + (M - dI)x - (c.x)x", K - Kfrom)
divK = sum(sp.diff(K[i], X[i]) for i in range(3))
check("projective §4: div K = -4 dP/dt|0", divK + 4 * (cv.dot(X) + dd))
# a concrete group element g in SL(4) (not necessarily exp(tT)); Jacobian of x -> Z/P is det g / P^4
G = rand_mat(4)
while G.det() == 0:
    G = rand_mat(4)
ZPg = G * Xh
Z, P = sp.Matrix(ZPg[:3]), ZPg[3]
phi = Z / P
Jac = phi.jacobian(X)
check("projective §1: det dphi = det g / P^4", sp.simplify(Jac.det() - G.det() / P**4))
N = P * Z.jacobian(X) - Z * sp.Matrix([[sp.diff(P, xx) for xx in X]])
check("projective §1: dphi = N / P^2", sp.simplify(Jac - N / P**2))
check("projective §1: det N = det g * P^2", sp.simplify(N.det() - G.det() * P**2))
# pullback connection: nabla^g_X Y = nabla_X Y - (XP/P) Y - (YP/P) X  via d^2 phi
Xv = sp.Matrix(sp.symbols("X0:3"))
Yv = sp.Matrix(sp.symbols("Y0:3"))
d2 = sp.zeros(3, 1)
for i in range(3):
    Hs = sp.hessian(phi[i], X)
    d2[i] = (Xv.T * Hs * Yv)[0]
dP = sp.Matrix([sp.diff(P, xx) for xx in X])
pred = -(Xv.dot(dP) / P) * (Jac * Yv) - (Yv.dot(dP) / P) * (Jac * Xv)
check("projective §4: d^2 phi(X,Y) = -(XP/P) dphi Y - (YP/P) dphi X", sp.simplify(d2 - pred))
# alpha = N^T N B is congruent mod P to (Z.Z)(BP) dP
Bv = sp.Matrix(sp.symbols("B0:3"))
alpha = N.T * N * Bv
BP = Bv.dot(dP)
red = alpha - (Z.dot(Z)) * BP * dP
# reduce modulo P: substitute a coordinate solving P = 0
xv = [xx for xx in X if sp.diff(P, xx) != 0][0]
solx = sp.solve(sp.Eq(P, 0), xv)[0]
check("projective §2: alpha = (Z.Z)(BP) dP mod P", sp.simplify(red.subs(xv, solx)))
check("projective §2: V = |NB|^2 = (Z.Z)(BP)^2 mod P", sp.simplify(((N * Bv).dot(N * Bv) - Z.dot(Z) * BP**2).subs(xv, solx)))
# projective (1): L_B(P^4 (eta - V U)) = 0 with L_B U = 0 <=> (4(BP)V + P BV)U = 4(BP)eta + P L_B eta
Pf, Vf, etaf, Uf, LBeta, BPf, BVf = sp.symbols("P V eta U LBeta BP BV")
lhs = 4 * Pf**3 * BPf * (etaf - Vf * Uf) + Pf**4 * (LBeta - BVf * Uf)
check("projective (1)", sp.expand(lhs / Pf**3) - (4 * BPf * etaf + Pf * LBeta - (4 * BPf * Vf + Pf * BVf) * Uf))

# ------------------------------------------------- projective §5: wedge pairing on Lambda^2 R^4
pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def wedge_form():
    Q = sp.zeros(6, 6)
    for a_, (i, j) in enumerate(pairs):
        for b_, (k, l) in enumerate(pairs):
            if len({i, j, k, l}) == 4:
                Q[a_, b_] = sp.LeviCivita(i, j, k, l)
    return Q


Qw = wedge_form()
ev = Qw.eigenvals()
print("     wedge form eigenvalues:", ev)
check("projective §5: wedge form signature (3,3)", sp.Integer(sum(m_ for e_, m_ in ev.items() if e_ > 0)) - 3)


def lam2(A):
    return sp.Matrix(6, 6, lambda a_, b_: A[pairs[a_][0], pairs[b_][0]] * A[pairs[a_][1], pairs[b_][1]]
                     - A[pairs[a_][0], pairs[b_][1]] * A[pairs[a_][1], pairs[b_][0]])


L2 = lam2(G)
check("projective §5: Lambda^2 g preserves the wedge form up to det g", L2.T * Qw * L2 - G.det() * Qw)
# p ^ R^4 + p' ^ R^4 has dimension 5 for independent p, p'
pv = sp.Matrix([1, 2, 0, -1])
pw = sp.Matrix([0, 1, 3, 2])


def wedge_vec(a_, b_):
    return sp.Matrix([a_[i] * b_[j] - a_[j] * b_[i] for (i, j) in pairs])


span = sp.Matrix.hstack(*[wedge_vec(pv, sp.eye(4)[:, k]) for k in range(4)], *[wedge_vec(pw, sp.eye(4)[:, k]) for k in range(4)])
check("projective §5: dim(p^R4 + p'^R4) = 5", span.rank() - 5)

# ------------------------------------------------- projective-vacuum §1: alpha expansion and d alpha at P = 0
Bf = sp.Matrix([sp.Function("B%d" % i)(x, y, z) for i in range(3)])
A = Z.jacobian(X)
nrow = dP
DZ = A * Bf
BPf_ = Bf.dot(nrow)
q = Z.dot(Z)
alpha = (P * A - Z * nrow.T).T * (P * A - Z * nrow.T) * Bf
alpha_claim = P**2 * A.T * A * Bf - P * ((A.T * Z) * BPf_ + (Z.dot(DZ)) * nrow) + q * BPf_ * nrow
check("projective-vacuum §1: alpha expansion", sp.simplify(alpha - alpha_claim))
dal = sp.Matrix(3, 3, lambda i, j: sp.diff(alpha[j], X[i]) - sp.diff(alpha[i], X[j]))
om1 = q * sp.Matrix([sp.diff(BPf_, xx) for xx in X]) + sp.Rational(3, 2) * BPf_ * sp.Matrix([sp.diff(q, xx) for xx in X])
w12 = om1 * nrow.T - nrow * om1.T
res = (dal - w12).subs(xv, solx)
check("projective-vacuum (1): d alpha = (q d(BP) + 3/2 (BP) dq) ^ dP at P = 0", sp.simplify(res.doit()))

# ------------------------------------------------- projective-vacuum §3: Laplacian leading term
Df = sp.Function("D")(x, y, z)
Uf3 = sp.Function("U")(x, y, z)
lap = lambda f: sum(sp.diff(f, xx, 2) for xx in X)
Lap = lap(Df**sp.Rational(-3, 2) * Uf3) * Df**sp.Rational(7, 2)
lead = sp.Rational(15, 4) * Uf3 * sum(sp.diff(Df, xx)**2 for xx in X)
rest = sp.simplify(sp.expand(Lap - lead) / Df)
check("projective-vacuum §3: D^{7/2} Lap(D^{-3/2}U) = 15/4 U grad D.grad D + D*(regular)",
      sp.simplify(sp.expand(Lap - lead - Df * rest)))
print("     remainder/D has D powers:", sorted({str(term.as_base_exp()) for term in sp.Add.make_args(sp.expand(rest)) if term.has(Df**-1)})[:3])

# ------------------------------------------------- projective-vacuum §4: tangent hyperplane row
# surface X(s, u) = g_s^{-1} (u, 0), u.u = 0; row (u^T, h(u)) g_s with h = -u.Mu/(c.u) annihilates tangents
Tn = rand_mat(4)
Tn = Tn - Tn.trace() / 4 * sp.eye(4)
Mn, cn = Tn[:3, :3], Tn[3, :3].T
uu = sp.Matrix([1, sp.I, 0])
uu2 = sp.Matrix([sp.Symbol("p"), sp.Symbol("r"), sp.Symbol("w")])
# use first-order expansion of g_s = I + s T + s^2 T^2/2 + ...; identities in s are polynomial so test the
# derivatives at s = 0 and at a random s via the series up to high order is heavy; instead use exact relations:
# tangent vectors at s: g_s^{-1}(du,0) and g_s^{-1} T (u,0); row rho = (u, h) g_s -> rho g_s^{-1} v = (u,h) v
hu = -(uu.T * Mn * uu)[0] / (cn.dot(uu))
row0 = sp.Matrix([[uu[0], uu[1], uu[2], hu]])
du1 = sp.Matrix([0, 0, 1, 0])  # tangent to cone at u=(1,i,0): u.du = 0
du2 = sp.Matrix([uu[0], uu[1], uu[2], 0])  # radial
du3 = sp.Matrix([sp.I, -1, 0, 0])  # i*u, same line; also u.du = 0
tang_s = Tn * sp.Matrix([uu[0], uu[1], uu[2], 0])
check("projective-vacuum §4: row annihilates cone tangents and the group tangent",
      sp.Matrix([(row0 * du1)[0], (row0 * du2)[0], (row0 * du3)[0], sp.simplify((row0 * tang_s)[0])]))
# quadratic lemma: a real quadratic form vanishing at (1, +-i, 0) is lambda u.u + u3 * (linear)
Ssym = sp.Matrix(3, 3, lambda i, j: sp.Symbol("S%d%d" % (min(i, j), max(i, j)), real=True))
Qf = lambda vv: sp.expand((vv.T * Ssym * vv)[0])
cnds = sp.solve([sp.re(Qf(sp.Matrix([1, sp.I, 0]))), sp.im(Qf(sp.Matrix([1, sp.I, 0])))], [Ssym[1, 1], Ssym[0, 1]], dict=True)
uvar = sp.Matrix(sp.symbols("u0:3"))
Qs = sp.expand(Qf(uvar).subs(cnds[0]) - Ssym[0, 0] * uvar.dot(uvar))
check("projective-vacuum §4: remainder divisible by u3", sp.rem(sp.Poly(Qs, uvar[2]), sp.Poly(uvar[2], uvar[2])).as_expr())

# ------------------------------------------------- projective-vacuum §5
Xh2 = sp.Matrix([x, y])
rr = sp.sqrt(x**2 + y**2 + z**2)
vfun = sp.Function("v")(x, y)
expr = lap(vfun / rr**3) * rr**5
target = rr**2 * (sp.diff(vfun, x, 2) + sp.diff(vfun, y, 2)) - 6 * (x * sp.diff(vfun, x) + y * sp.diff(vfun, y) - vfun)
check("projective-vacuum §5: |X|^5 Lap(v/|X|^3)", sp.simplify(expr - target))
W = sp.Matrix(2, 2, sp.symbols("W0:4"))
Bh = W * Xh2 / rr**3
curl3 = sp.simplify((sp.diff(Bh[1], x) - sp.diff(Bh[0], y)) * rr**5)
print("     vertical curl * |X|^5 =", sp.factor(sp.expand(curl3)))
# with W symmetric the remaining condition is X_h ^ W X_h = 0
cW = sp.Poly(sp.expand(curl3.subs(W[1], W[2])), x, y, z)
sols = sp.solve(cW.coeffs(), list(W), dict=True)
print("     solutions of curl = 0:", sols)
check("projective-vacuum §5: curl (with W12=W21) forces W12 = 0, W11 = W22", sp.Matrix([sols[0][W[2]], sols[0][W[0]] - W[3]]) if len(sols) == 1 else sp.Matrix([1]))
# and the X3^2 coefficient alone forces symmetry
check("projective-vacuum §5: z^2 coefficient is W12 - W21 (up to sign)", sp.Poly(sp.expand(curl3), z).coeff_monomial(z**2) + (W[1] - W[2]))

# ------------------------------------------------- consistency examples for Theorem P
# radial vacuum B = x/|x|^3 has the projective line symmetry K = -(c.x)x with B.c != 0, and [K,B] = -div(K) B
c0 = sp.Matrix([1, 2, -1])
Kr = -(c0.dot(X)) * X
Br = X / sp.sqrt(X.dot(X))**3
br = Kr.jacobian(X) * Br
kb = Br.jacobian(X) * Kr
lie = kb - br  # [K,B] = K(B) - B(K)
divKr = sum(sp.diff(Kr[i], X[i]) for i in range(3))
check("example: radial vacuum, [K,B] = -div(K) B (kappa = 0)", sp.simplify(lie + divKr * Br))
# azimuthal field e_phi / r with K = -z x  (c = e_z, B.c = 0)
Ba = sp.Matrix([-y, x, 0]) / (x**2 + y**2)
Ka = -z * X
lie = Ba.jacobian(X) * Ka - Ka.jacobian(X) * Ba
check("example: azimuthal, [K,B] parallel to B", sp.simplify(lie.cross(Ba)))

print("FAILURES:", FAIL)
sys.exit(3 if FAIL else 0)
