"""Lane M210: exact check of the generic formal lemmas in QS/Lib/MagneticTimeFormal.lean.

Recursion (IsLieSeries): X_0 = I, (k+1) X_{k+1} = L X_k + X_k X_1 with L f = (B . grad) f, for an
ARBITRARY smooth field B and an ARBITRARY matrix field X_1 (polynomials here).

  formal_det: if tr X_1 = 0 then R1 holds for all n >= 1.
  formal_skew: if L Om + Om X_1 + X_1^T Om = 0 (Om = X_1 - X_1^T) then R2 holds for n >= 2.
     Controls: X_1 = DB for an ABC field (hypothesis holds) and a random X_1 (hypothesis fails;
     R2 must fail).
"""
import sys
import sympy as sp

x, y, z = sp.symbols('x y z', real=True)
V = [x, y, z]


def L(B, f):
    return sum(B[c] * sp.diff(f, V[c]) for c in range(3))


def series(B, X1, N):
    X = [sp.eye(3), X1]
    for k in range(1, N):
        Xk = X[k]
        nxt = sp.Matrix(3, 3, lambda a, b: L(B, Xk[a, b])) + Xk * X1
        X.append(sp.expand(nxt / (k + 1)))
    return X


def s2(X, Y):
    return ((X.trace() * Y.trace()) - (X * Y).trace()) / 2


def mixed(X, Y, Z):
    return sp.Matrix([list(X.row(0)), list(Y.row(1)), list(Z.row(2))]).det()


def r1(X, n, pt):
    Xp = [M.subs(pt) for M in X]
    rhs = 0
    for i in range(1, n):
        rhs -= s2(Xp[i], Xp[n - i])
        for j in range(1, n - i):
            rhs -= mixed(Xp[i], Xp[j], Xp[n - i - j])
    return sp.simplify(Xp[n].trace() - rhs)


def r2(X, n, pt):
    Xp = [M.subs(pt) for M in X]
    lhs = n * (Xp[n] - Xp[n].T)
    rhs = sp.zeros(3, 3)
    for i in range(1, n):
        rhs -= (n - i) * (Xp[i].T * Xp[n - i] - Xp[n - i].T * Xp[i])
    return all(sp.simplify(e) == 0 for e in (lhs - rhs))


N = int(sys.argv[1]) if len(sys.argv) > 1 else 4
pt = {x: sp.Rational(1, 3), y: sp.Rational(-1, 2), z: sp.Rational(2, 7)}
ok = True
# formal_det with arbitrary B and arbitrary traceless X_1
B = [x * y + z, z * z - x, x + y * y * z]
X1 = sp.Matrix([[x, y * z, 1], [z, y - z * x, x * x], [y, 1 + x, z * x - x - y]])
assert sp.simplify(X1.trace()) == 0
X = series(B, X1, N)
for n in range(1, N + 1):
    res = r1(X, n, pt)
    print(f"formal_det arbitrary B, traceless X1: n={n} residual {res}")
    ok &= (res == 0)
# control: trace not zero -> R1 fails at n=1
X1b = X1 + sp.eye(3) * x
Xb = series(B, X1b, 2)
res = r1(Xb, 1, pt)
print(f"control tr X1 != 0: n=1 residual {res} (must be nonzero)")
ok &= (res != 0)
# formal_skew with X1 = DB for an ABC field
ABC = [sp.sin(z) + 3 * sp.cos(y), 2 * sp.sin(x) + sp.cos(z), 3 * sp.sin(y) + 2 * sp.cos(x)]
J = sp.Matrix(3, 3, lambda a, b: sp.diff(ABC[a], V[b]))
Xs = series(ABC, J, N)
pt2 = {x: sp.pi / 3, y: sp.pi / 4, z: sp.pi / 6}
for n in range(2, N + 1):
    res = r2(Xs, n, pt2)
    print(f"formal_skew ABC: n={n} R2 holds {res}")
    ok &= res
# control: arbitrary X1 -> R2 fails
Xr = series(B, X1, 3)
res = r2(Xr, 2, pt)
print(f"control arbitrary X1: n=2 R2 holds {res} (must be False)")
ok &= (not res)
print("RESULT", "ok" if ok else "FAIL")
sys.exit(0 if ok else 1)
