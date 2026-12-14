"""M187 first test: characteristic structure of the closed-line bulk equations.

X144 (transverse.md (1), (3)) and X148 (pressure.md (1), (3)) write a closed-line
equilibrium as an immersion X(y,t) of disk x circle with V = X_t (a constant
multiple of the action-time velocity) and the disk data

    mu  = log det(V, X_1, X_2) - log h,     b_i = (V . X_i)/h,     h = V . V,

up to constant factors.  The bulk equations say that mu and b do not depend on
t (Q mu = 0, Q b = 0); X148 adds pressure terms of order zero after the
absorption in X148/review/audit.md section 1, not re-derived here.

Checks, all in exact arithmetic (sympy, symbolic generic first jet):

 1. The principal symbol S(xi, n) of the first-order map X -> (mu, b1, b2) at
    an arbitrary first jet (V, X_1, X_2) has
        det S = C * n * |K|^2,
    with K the physical covector equal to xi_1 dy_1 + xi_2 dy_2 + n dt,
    |K|^2 = (xi, n) G^{-1} (xi, n)^T, G the Gram matrix of (X_1, X_2, X_t), and
    C a nonzero function of the jet alone.  So the only real characteristic
    covectors are n = K(V) = 0, i.e. those annihilating the field direction,
    with multiplicity one, and away from them the symbol is elliptic.
 2. Kernel at n = 0: one dimension, spanned by a tangential displacement
    (a disk relabeling direction); V-component zero.
 3. In the variables of X144 (7): eta, v with dot X = v V + W_i eta_i,
    the symbol matrix [[zeta^T, -k n], [n g, zeta]] has
        det = -n det g (zeta^T g^{-1} zeta + k n^2),   zeta = xi - k n b,
    and the substitution v = T w (hat v = i n hat w) leaves the scalar factor
    zeta^T g^{-1} zeta + k n^2, the symbol of -D.g^{-1}D - k T^2.
 4. Mean (n = 0) block of the gauge of X144 (4) at the seed:
    (Pi eta, Pi v) -> (Pi[R(-t) dot U], Pi dot Z) has determinant exactly 1,
    with no derivatives: the gauge is algebraic in y.

Prints PASS lines; exits 1 on any failure.  No floating point.
"""
import sys
import sympy as s

ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


def vec(prefix):
    return s.Matrix(s.symbols(prefix + "1:4", real=True))


# ---------------------------------------------------------------- check 1, 2
V, X1, X2 = vec("v"), vec("p"), vec("q")
xi1, xi2, n = s.symbols("xi1 xi2 n", real=True)
Xd = s.Matrix(s.symbols("w1:4"))          # amplitude of the displacement


def det3(a, b, c):
    return s.Matrix.hstack(a, b, c).det()


h = V.dot(V)
D0 = det3(V, X1, X2)
# Principal parts (common factor i dropped): dV -> n Xd, dX_j -> xi_j Xd.
dmu = (det3(n * Xd, X1, X2) + det3(V, xi1 * Xd, X2) + det3(V, X1, xi2 * Xd)) / D0 \
    - 2 * V.dot(n * Xd) / h
db = []
for Xi, xii in ((X1, xi1), (X2, xi2)):
    db.append((n * Xd.dot(Xi) + xii * V.dot(Xd)) / h
              - V.dot(Xi) * 2 * V.dot(n * Xd) / h**2)
rows = [dmu] + db
S = s.Matrix([[s.diff(r, w) for w in Xd] for r in rows])
detS = s.factor(s.together(S.det()))

G = s.Matrix([[X1.dot(X1), X1.dot(X2), X1.dot(V)],
              [X2.dot(X1), X2.dot(X2), X2.dot(V)],
              [V.dot(X1), V.dot(X2), V.dot(V)]])
Kc = s.Matrix([xi1, xi2, n])
K2 = s.together((Kc.T * G.adjugate() * Kc)[0] / G.det())
ratio = s.factor(s.together(detS / (n * K2)))
check("det S / (n |K|^2) is free of xi1, xi2, n",
      all(s.simplify(s.diff(ratio, z)) == 0 for z in (xi1, xi2, n)))
print("   C =", ratio)
# C should be a nonzero multiple of a power of det(V,X1,X2) and h.
Cnum = s.factor(ratio * h**2 / D0)
check("C * h^2 / det(V,X1,X2) is a nonzero constant", Cnum.is_number and Cnum != 0)
print("   C * h^2 / det(V,X1,X2) =", Cnum)

S0 = S.subs(n, 0)
ker = S0.nullspace()
check("kernel at n = 0 is one-dimensional", len(ker) == 1)
kv = s.simplify(ker[0])
check("kernel at n = 0 has zero component along V", s.simplify(kv.dot(V)) == 0)
# Express the kernel vector in the frame (X1, X2): it should be xi2 X1 - xi1 X2
# up to a multiple, plus a multiple of V that we just showed is absent after
# projecting with the volume form.
cand = xi2 * X1 - xi1 * X2
proj = s.simplify(S0 * cand)
print("   S(n=0) applied to xi2 X1 - xi1 X2 (projected relabeling):", list(proj))

# ---------------------------------------------------------------- check 3
k = s.symbols("kappa", positive=True)
g11, g12, g22, b1, b2 = s.symbols("g11 g12 g22 b1 b2", real=True)
g = s.Matrix([[g11, g12], [g12, g22]])
zeta = s.Matrix([xi1 - k * n * b1, xi2 - k * n * b2])
M = s.Matrix([[zeta[0], zeta[1], -k * n],
              [n * g11, n * g12, zeta[0]],
              [n * g12, n * g22, zeta[1]]])
target = -n * g.det() * ((zeta.T * g.inv() * zeta)[0] + k * n**2)
check("X144 (7) symbol: det = -n det g (zeta^T g^-1 zeta + kappa n^2)",
      s.simplify(M.det() - target) == 0)
# v = T w: column for v multiplied by n (the i's cancel with the row factors)
Mw = M.copy()
Mw[:, 2] = Mw[:, 2] * n
reduced = s.simplify(Mw.det() / (-n**2 * g.det()))
check("after v = T w the scalar factor is zeta^T g^-1 zeta + kappa n^2",
      s.simplify(reduced - ((zeta.T * g.inv() * zeta)[0] + k * n**2)) == 0)

# ---------------------------------------------------------------- check 4
y1, y2 = s.symbols("y1 y2", real=True)
J = s.Matrix([[0, -1], [1, 0]])
Jy = J * s.Matrix([y1, y2])
# Mean block at the seed U0 = R(t) y, Z0 = 0, b = J y, D0 = R(t) J y, l = 1 + O(eps):
#   Pi[R(-t) dot U] = Pi eta + kappa J y (Pi v - J y . Pi eta)
#   Pi dot Z        = Pi v - J y . Pi eta   (+ order-zero couplings to Q parts)
A = s.eye(2) - k * Jy * Jy.T
B = k * Jy
Cr = -Jy.T
blk = s.Matrix(s.BlockMatrix([[A, B], [Cr, s.Matrix([[1]])]]))
check("seed gauge mean block has determinant 1", s.simplify(blk.det() - 1) == 0)

print("ALL PASS" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
