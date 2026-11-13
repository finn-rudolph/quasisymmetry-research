"""Salat-Kaiser straight closed-line equilibria with CONSTANT eccentricity s and ARBITRARY twist alpha(z):
symbolic check that they satisfy the weak (symmetry-field / triple-product / Boozer) form of quasisymmetry,
with C and D constant along each closed field line but varying from line to line (functions of z, not of p).

    B = grad(chi) x e_z, chi = x^T S(z) x/2, S = k(cosh s + sinh s (cos 2a sigma_z + sin 2a sigma_x)), p = p0 - tr(S) chi

Checks (all symbolic identities):
  1. div B = 0, J x B = grad p
  2. triple product (grad p x grad B^2).grad(B.grad B^2) = 0
  3. u := (C B + grad p x B)/B^2 with C = -2 alpha'(z) (p0-p):  div u = 0,  u.grad B^2 = 0,  B x u = grad p
  4. J = -u - D B with D = 2 alpha'(z)   (so D is a function of the field-line label z)
Run: swarm/sw run C1 sk_weak_qs.py
"""
import sympy as sp

x, y, z, k, p0, sh = sp.symbols("x y z k p0 sh", real=True)   # sh = sinh(s), constant
ch = sp.sqrt(1 + sh**2)
al = sp.Function("alpha")(z)
sz, sx = sp.diag(1, -1), sp.Matrix([[0, 1], [1, 0]])
S = k * (ch * sp.eye(2) + sh * (sp.cos(2 * al) * sz + sp.sin(2 * al) * sx))
X = sp.Matrix([x, y])
chi = (X.T * S * X)[0] / 2
B = sp.Matrix([sp.diff(chi, y), -sp.diff(chi, x), 0])
V = (x, y, z)
grad = lambda f: sp.Matrix([sp.diff(f, v) for v in V])
div = lambda F: sum(sp.diff(F[i], v) for i, v in enumerate(V))
curl = lambda F: sp.Matrix([sp.diff(F[2], y) - sp.diff(F[1], z), sp.diff(F[0], z) - sp.diff(F[2], x),
                            sp.diff(F[1], x) - sp.diff(F[0], y)])
simp = lambda e: sp.simplify(sp.trigsimp(sp.expand(sp.together(e))))
J = curl(B)
p = p0 - S.trace() * chi
b2 = (B.T * B)[0]
print("1. div B =", simp(div(B)), "| JxB - grad p =", [simp(c) for c in (J.cross(B) - grad(p))])
BgB = (B.T * grad(b2))[0]
triple = (grad(p).cross(grad(b2)).T * grad(BgB))[0]
print("2. triple product =", simp(triple))
C = -2 * sp.diff(al, z) * (p0 - p)
D = 2 * sp.diff(al, z)
u = (C * B + grad(p).cross(B)) / b2
print("3. div u =", simp(div(u)), "| u.grad B^2 =", simp((u.T * grad(b2))[0]),
      "| B x u - grad p =", [simp(c) for c in (B.cross(u) - grad(p))])
print("4. J + u + D B =", [simp(c) for c in (J + u + D * B)])
print("   B.grad C =", simp((B.T * grad(C))[0]), "| C, D depend on z through alpha'(z): not flux functions unless alpha''=0")

# control: eccentricity varying with z must violate the triple product
shz = sp.Function("sh")(z)
S2 = S.subs(sh, shz)
chi2 = (X.T * S2 * X)[0] / 2
B2 = sp.Matrix([sp.diff(chi2, y), -sp.diff(chi2, x), 0])
p2 = p0 - S2.trace() * chi2
bb = (B2.T * B2)[0]
tr2 = (grad(p2).cross(grad(bb)).T * grad((B2.T * grad(bb))[0]))[0]
val = tr2.subs({shz: sp.Rational(1, 2) + z / 3, al: z**2}).doit().subs({x: sp.Rational(1, 3), y: sp.Rational(1, 5), z: sp.Rational(1, 7), k: 1, p0: 1})
print("control (s varies with z): triple product at a point =", sp.N(val, 8), "(nonzero expected)")
