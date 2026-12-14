"""Lane M210: exact check of the Taylor recurrences stated in QS/Proofs/MagneticTimeCore.lean.

X_n = D a_n with a_n = b_n / n!, b_1 = B, b_{n+1} = (D b_n) B.  Checked identities at a rational
point, exactly (sympy):

  (R1) n >= 1:  tr X_n = - sum_{0<i<n} s2(X_i, X_{n-i})
                         - sum_{0<i<n} sum_{0<j<n-i} mixed(X_i, X_j, X_{n-i-j})
       s2(X, Y) = (tr X tr Y - tr(XY)) / 2,  mixed(X, Y, Z) = det(rows X[0], Y[1], Z[2]).
  (R2) n >= 2:  n (X_n - X_n^T) = - sum_{0<i<n} (n-i) (X_i^T X_{n-i} - X_{n-i}^T X_i).

Fields: an ABC field (curl B = B, scalar MHD with constant pressure; both identities must hold), and
a divergence-free field that is not an equilibrium (R1 must hold, R2 must fail at some n).
"""
import sys
import sympy as sp

x, y, z = sp.symbols('x y z', real=True)
V = [x, y, z]


def jac(v):
    return sp.Matrix(3, 3, lambda a, b: sp.diff(v[a], V[b]))


def coeffs(B, N):
    b = [None, sp.Matrix(B)]
    for n in range(1, N):
        b.append(jac(b[n]) * sp.Matrix(B))
    X = [None] + [jac(b[n]) / sp.factorial(n) for n in range(1, N + 1)]
    return X


def s2(X, Y):
    return ((X.trace() * Y.trace()) - (X * Y).trace()) / 2


def mixed(X, Y, Z):
    return sp.Matrix([list(X.row(0)), list(Y.row(1)), list(Z.row(2))]).det()


def check(B, N, pt, name, expect_r2):
    X = coeffs(B, N)
    Xp = [None] + [M.subs(pt) for M in X[1:]]
    ok1, ok2 = True, True
    for n in range(1, N + 1):
        rhs = 0
        for i in range(1, n):
            rhs -= s2(Xp[i], Xp[n - i])
            for j in range(1, n - i):
                rhs -= mixed(Xp[i], Xp[j], Xp[n - i - j])
        r1 = sp.nsimplify(sp.simplify(Xp[n].trace() - rhs))
        ok1 &= (r1 == 0)
        if n >= 2:
            lhs = n * (Xp[n] - Xp[n].T)
            rhs2 = sp.zeros(3, 3)
            for i in range(1, n):
                rhs2 -= (n - i) * (Xp[i].T * Xp[n - i] - Xp[n - i].T * Xp[i])
            d = sp.simplify(lhs - rhs2)
            r2 = all(sp.nsimplify(e) == 0 for e in d)
            ok2 &= r2
            print(f"{name}: n={n} R1 residual {r1}, R2 zero: {r2}")
        else:
            print(f"{name}: n={n} R1 residual {r1}")
    good = ok1 and (ok2 == expect_r2)
    print(f"{name}: R1 all zero {ok1}; R2 all zero {ok2} (expected {expect_r2}) -> {'ok' if good else 'FAIL'}")
    return good


A, Bc, C = sp.Rational(1), sp.Rational(2), sp.Rational(3)
# ABC field with polynomial stand-ins would not be Beltrami; use trig and evaluate exactly at 0-ish point
ABC = [A * sp.sin(z) + C * sp.cos(y), Bc * sp.sin(x) + A * sp.cos(z), C * sp.sin(y) + Bc * sp.cos(x)]
pt = {x: sp.pi / 3, y: sp.pi / 4, z: sp.pi / 6}
# divergence-free, not an equilibrium: B = (y z, x^2, x y) has div 0
NONEQ = [y * z + x * x * y, x * x - x * y * y, x * y]
assert sp.simplify(sum(sp.diff(NONEQ[a], V[a]) for a in range(3))) == 0
assert sp.simplify(sum(sp.diff(ABC[a], V[a]) for a in range(3))) == 0
pt2 = {x: sp.Rational(1, 2), y: sp.Rational(-1, 3), z: sp.Rational(2, 5)}
# helical equilibrium with varying pressure: B = (-y(1+q), x(1+q), q), q = x^2 + y^2
q = x * x + y * y
HEL = [-y * (1 + q), x * (1 + q), q]
assert sp.simplify(sum(sp.diff(HEL[a], V[a]) for a in range(3))) == 0
J = jac(sp.Matrix(HEL))
curl = sp.Matrix([J[2, 1] - J[1, 2], J[0, 2] - J[2, 0], J[1, 0] - J[0, 1]])
force = curl.cross(sp.Matrix(HEL))
fJ = jac(force)
assert all(sp.simplify(fJ[a, b] - fJ[b, a]) == 0 for a in range(3) for b in range(3)), "not a gradient"
assert sp.simplify(force.norm()) != 0, "pressure must vary"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
g1 = check(ABC, N, pt, "ABC", True)
g2 = check(NONEQ, N, pt2, "non-equilibrium", False)
g3 = check(HEL, N, pt2, "helical, varying pressure", True)
print("RESULT", "ok" if (g1 and g2 and g3) else "FAIL")
sys.exit(0 if (g1 and g2 and g3) else 1)
