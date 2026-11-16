"""M26 check c01: the vector-calculus identities used in the proofs, for GENERIC smooth fields (sympy, exact).

Written independently of the lanes' scripts.  Conventions of the document:
  [u,B] = (u.grad)B - (B.grad)u,  S_u = sym(Du),  (Du)_ij = d_j u_i,  F = |B|^2,  G = B(F).
Every item prints PASS/FAIL; the script exits non-zero on a failure.
"""
import sys
import sympy as sp

x, y, z = X = sp.symbols('x y z', real=True)
ok_all = True


def report(name, expr_list):
    global ok_all
    good = all(sp.simplify(sp.expand(e)) == 0 for e in expr_list)
    ok_all &= good
    print(('PASS' if good else 'FAIL'), name)


def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in X])


def div(v):
    return sum(sp.diff(v[i], X[i]) for i in range(3))


def curl(v):
    return sp.Matrix([sp.diff(v[2], y) - sp.diff(v[1], z),
                      sp.diff(v[0], z) - sp.diff(v[2], x),
                      sp.diff(v[1], x) - sp.diff(v[0], y)])


def dd(v, f):          # v(f) = v.grad f
    return sum(v[i] * sp.diff(f, X[i]) for i in range(3))


def ddv(v, w):         # (v.grad) w
    return sp.Matrix([dd(v, w[i]) for i in range(3)])


def br(u, B):          # [u,B]
    return ddv(u, B) - ddv(B, u)


def Dmat(v):           # (Dv)_ij = d_j v_i
    return sp.Matrix(3, 3, lambda i, j: sp.diff(v[i], X[j]))


def strain(v):
    D = Dmat(v)
    return (D + D.T) / 2


chi = sp.Function('chi')(x, y, z)
u = sp.Matrix([sp.Function('u%d' % i)(x, y, z) for i in range(3)])
Bg = grad(chi)                                    # curl-free field
Bgen = sp.Matrix([sp.Function('B%d' % i)(x, y, z) for i in range(3)])   # arbitrary field
f = sp.Function('f')(x, y, z)

# (a) u(F) = B.grad(u.B) + B.[u,B] for curl-free B (no harmonicity, no equation on u)
F = Bg.dot(Bg)
report('N0  u(F) = B(u.B) + B.[u,B]   (curl-free B)',
       [dd(u, F) - dd(Bg, u.dot(Bg)) - Bg.dot(br(u, Bg))])

# (b) I1: [v,B] = grad(v.B) - 2 S_v B for curl-free B
report('I1  [v,B] = grad(v.B) - 2 S_v B   (curl-free B)',
       list(br(u, Bg) - grad(u.dot(Bg)) + 2 * strain(u) * Bg))

# (c) I3: div[v,B] = v(div B) - B(div v)   (any v, B)
report('I3  div[v,B] = v(div B) - B(div v)   (any fields)',
       [div(br(u, Bgen)) - dd(u, div(Bgen)) + dd(Bgen, div(u))])

# (d) I2: v(F) = 2 S_v(B,B) + 2 B.[v,B]   (any v, B)
Fg = Bgen.dot(Bgen)
report('I2  v(F) = 2 S_v(B,B) + 2 B.[v,B]   (any fields)',
       [dd(u, Fg) - 2 * (Bgen.T * strain(u) * Bgen)[0] - 2 * Bgen.dot(br(u, Bgen))])

# (e) Lemma 0G (general B, J = curl B)
J = curl(Bgen)
fw = u.dot(Bgen)
S = strain(u)
report('0G-1  [w,B] = grad(w.B) + J x w - 2 S B',
       list(br(u, Bgen) - grad(fw) - J.cross(u) + 2 * S * Bgen))
report('0G-2  w(F) = 2 B(w.B) - 2 w.(J x B) - 2 S(B,B)',
       [dd(u, Fg) - 2 * dd(Bgen, fw) + 2 * u.dot(J.cross(Bgen)) + 2 * (Bgen.T * S * Bgen)[0]])
report('0G-3  Lap(w.B) = J.curl w - w.curl J + w(div B) - B(div w) + 2 div(S B)',
       [div(grad(fw)) - J.dot(curl(u)) + u.dot(curl(J)) - dd(u, div(Bgen)) + dd(Bgen, div(u)) - 2 * div(S * Bgen)])

# (f) rescaling a witness by a function
report('N15a  [f u, B] = f [u,B] - B(f) u', list(br(f * u, Bgen) - f * br(u, Bgen) + dd(Bgen, f) * u))
report('N15b  div(f u) = f div u + u(f)', [div(f * u) - f * div(u) - dd(u, f)])

# (g) curl(B x u) = B div u - u div B + (u.grad)B - (B.grad)u
report('curl(B x u) = B div u - u div B + [u,B]',
       list(curl(Bgen.cross(u)) - Bgen * div(u) + u * div(Bgen) - br(u, Bgen)))

# (h) algebra used in the chi-only reduction (N13)
a1, a2, a3, b1, b2, b3, c1, c2, c3, d1, d2, d3 = sp.symbols('a1:4 b1:4 c1:4 d1:4')
n = sp.Matrix([a1, a2, a3]); uu = sp.Matrix([b1, b2, b3]); BB = sp.Matrix([c1, c2, c3]); gF = sp.Matrix([d1, d2, d3])
report('BAC-CAB  (u.B) n - (n.B) u = B x (n x u)', list(uu.dot(BB) * n - n.dot(BB) * uu - BB.cross(n.cross(uu))))
gG = n
report('(gF x gG) x u = gG (gF.u) - gF (gG.u)', list(gF.cross(gG).cross(uu) - gG * gF.dot(uu) + gF * gG.dot(uu)))
report('T u = (u.gF)(gG x gH) + (u.gG)(gH x gF) + (u.gH)(gF x gG)',
       list(gF.dot(gG.cross(BB)) * uu - uu.dot(gF) * gG.cross(BB) - uu.dot(gG) * BB.cross(gF) - uu.dot(BB) * gF.cross(gG)))

# (i) u(B(f)) - B(u(f)) = [u,B](f)
report('u(B(f)) - B(u(f)) = [u,B].grad f', [dd(u, dd(Bgen, f)) - dd(Bgen, dd(u, f)) - br(u, Bgen).dot(grad(f))])

# (j) div(grad f x grad g) = 0
g = sp.Function('g')(x, y, z)
report('div(grad f x grad g) = 0', [div(grad(f).cross(grad(g)))])

# (k) second derivatives of v from the first derivatives of its strain
exprs = []
for i in range(3):
    for j in range(3):
        for k in range(3):
            exprs.append(sp.diff(u[k], X[i], X[j]) - sp.diff(S[j, k], X[i]) - sp.diff(S[i, k], X[j]) + sp.diff(S[i, j], X[k]))
report('d_i d_j v_k = d_i S_jk + d_j S_ik - d_k S_ij', exprs)

# (l) vacuum: (B.grad)B = grad F / 2, and grad(u(F)) = (Du)^T grad F + Hess(F) u
report('(B.grad)B = grad(F)/2   (curl-free B)', list(ddv(Bg, Bg) - grad(F) / 2))
report('grad(u(F)) = (Du)^T grad F + Hess(F) u', list(grad(dd(u, F)) - Dmat(u).T * grad(F) - sp.hessian(F, X) * u))

# (m) Killing fields: S = 0, div = 0, and they lie in V(B) for every B
a = sp.Matrix(sp.symbols('ka1:4')); om = sp.Matrix(sp.symbols('ko1:4'))
K = a + om.cross(sp.Matrix(X))
report('Killing field a + omega x q: strain 0', list(strain(K)))

# (n) W, T, D with u := n/W : pointwise algebra of M25 Lemma 1 (b):  u.B = 1, u.gF = u.gG = 0
nn = gF.cross(gG)   # gG = (a1,a2,a3) plays grad G, BB plays B
Wv = BB.dot(nn)
report('n/W . B = 1, n.gF = n.gG = 0  (n = gF x gG, W = B.n)',
       [sp.simplify(nn.dot(BB) / Wv - 1), nn.dot(gF), nn.dot(gG)])

print('ALL OK' if ok_all else 'SOME CHECK FAILED')
sys.exit(0 if ok_all else 1)
