"""Referee of X65: the lane's claim on M126's complex potential at R0 = 1 (result.md, 'A pointwise signature test').
chi = phi + i (z^3/3 - (R^2 - 1) z / 2) on Euclidean R^3 (Cartesian, complex bilinear dot product).
On the circle R = 1, z = 0: F = 1, G = 0, the transverse Hessian (radial, vertical) has zero diagonal and off-diagonal
-i, its bilinear square norm is -2, |grad F|^2 = 4, Delta F = 0, and the left side of (10) is -4."""
import sympy as sp
X, Y, Z = sp.symbols("x y z", real=True)
R2 = X**2 + Y**2
chi = sp.atan2(Y, X) + sp.I * (Z**3 / 3 - (R2 - 1) * Z / 2)
V = [X, Y, Z]
B = [sp.diff(chi, v) for v in V]
assert sp.simplify(sum(sp.diff(B[i], V[i]) for i in range(3))) == 0
F = sum(b * b for b in B)
G = sum(B[i] * sp.diff(F, V[i]) for i in range(3))
Hs = sp.Matrix(3, 3, lambda i, j: sp.diff(chi, V[i], V[j]))
pt = {X: 1, Y: 0, Z: 0}
Fv, Gv = sp.simplify(F.subs(pt)), sp.simplify(G.subs(pt))
Hp = sp.simplify(Hs.subs(pt))             # at (1,0,0): radial = x, toroidal = y, vertical = z
trans = Hp.extract([0, 2], [0, 2])
gradF = [sp.diff(F, v) for v in V]
gF2 = sp.simplify(sum(g * g for g in gradF).subs(pt))
lapF = sp.simplify(sum(sp.diff(F, v, 2) for v in V).subs(pt))
hess2 = sp.simplify(sum(Hp[i, j] ** 2 for i in range(3) for j in range(3)))
nu = [b.subs(pt) / sp.sqrt(Fv) for b in B]
t = sp.simplify(sum(nu[i] * Hp[i, j] * nu[j] for i in range(3) for j in range(3)))
Mo = trans + (t / 2) * sp.eye(2)          # trace-free part (trace of transverse block is -t)
lhs = sp.simplify(lapF / Fv - gF2 / Fv**2 + Gv**2 / (4 * Fv**3))
print("F =", Fv, " G =", Gv, " transverse Hessian =", trans.tolist(), " t =", t)
print("bilinear |M°|^2 =", sp.simplify(sum(e**2 for e in Mo)), " |grad F|^2 =", gF2, " Delta F =", lapF,
      " 2|Hess|^2 =", 2 * hess2, " LHS of (10) =", lhs)
ok = Fv == 1 and Gv == 0 and trans == sp.Matrix([[0, -sp.I], [-sp.I, 0]]) and gF2 == 4 and lapF == 0 and lhs == -4 \
    and sp.simplify(lapF - 2 * hess2) == 0
print("PASS" if ok else "FAIL")
