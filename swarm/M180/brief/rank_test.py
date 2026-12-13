"""M180 brief, first test (a): the weak-QS rank invariant on Beltrami fields.

For a field B put F = |B|^2, F_{k+1} = B(F_k), N = grad F x grad F_1 and
T = det(grad F, grad F_1, grad F_2). A QS shell gives T = 0 on the shell (the QS
generator annihilates every d F_k). For a real-analytic B (vacuum, curl B = lambda B
with constant lambda) T is analytic, so T = 0 on the shell forces T = 0 on the whole
connected domain. This script checks that T is a nontrivial constraint in the Beltrami
class (curl B = B), exactly:

  1. ABC field with C = 0 (y-translation symmetry): T == 0 identically, N parallel to e_y.
  2. Full ABC field (no continuous symmetry): T != 0 at a rational point (exact value).
  3. First variation: symmetric base (C = 0) plus eps times the C-mode, d T/d eps at
     eps = 0 is not identically zero (so the constraint is already active at first
     order about a symmetric Beltrami field).

Exact arithmetic in sympy (trig at rational multiples of pi are evaluated exactly via
nsimplify-free substitution of sin/cos values). Exits 0 on success, 1 on a failed check.
"""
import sys
import sympy as sp

x, y, z, eps = sp.symbols("x y z eps", real=True)
X = (x, y, z)


def curl(V):
    return sp.Matrix([
        sp.diff(V[2], y) - sp.diff(V[1], z),
        sp.diff(V[0], z) - sp.diff(V[2], x),
        sp.diff(V[1], x) - sp.diff(V[0], y),
    ])


def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in X])


def abc(A, Bc, C):
    return sp.Matrix([
        A * sp.sin(z) + C * sp.cos(y),
        Bc * sp.sin(x) + A * sp.cos(z),
        C * sp.sin(y) + Bc * sp.cos(x),
    ])


def invariants(B):
    F = sp.expand((B.T * B)[0])
    F1 = sp.expand((B.T * grad(F))[0])
    F2 = sp.expand((B.T * grad(F1))[0])
    gF, g1, g2 = grad(F), grad(F1), grad(F2)
    T = sp.Matrix.hstack(gF, g1, g2).det()
    N = gF.cross(g1)
    return F, F1, F2, T, N


ok = True

# 1. symmetric ABC (C = 0)
B = abc(2, 3, 0)
assert sp.simplify(curl(B) - B) == sp.zeros(3, 1)
F, F1, F2, T, N = invariants(B)
Ts = sp.simplify(sp.expand_trig(T))
print("1. C=0: T simplified =", Ts)
print("   N components (x,z) simplified:", sp.simplify(N[0]), sp.simplify(N[2]))
ok &= (Ts == 0) and sp.simplify(N[0]) == 0 and sp.simplify(N[2]) == 0

# 2. full ABC at an exact point
B = abc(2, 3, 5)
assert sp.simplify(curl(B) - B) == sp.zeros(3, 1)
F, F1, F2, T, N = invariants(B)
pt = {x: sp.pi / 3, y: sp.pi / 4, z: sp.pi / 6}
Tv = sp.nsimplify(sp.simplify(T.subs(pt)))
print("2. full ABC (2,3,5): T(pi/3,pi/4,pi/6) =", Tv, "=", sp.N(Tv, 20))
ok &= (Tv != 0)

# 3. first variation about the symmetric base
B = abc(2, 3, 0) + eps * sp.Matrix([sp.cos(y), 0, sp.sin(y)])
assert sp.simplify(curl(B) - B) == sp.zeros(3, 1)
F, F1, F2, T, N = invariants(B)
dT = sp.diff(T, eps).subs(eps, 0)
dTv = sp.simplify(dT.subs(pt))
print("3. dT/deps at eps=0, same point =", dTv, "=", sp.N(dTv, 20))
ok &= (dTv != 0)

print("ALL CHECKS PASSED" if ok else "A CHECK FAILED")
sys.exit(0 if ok else 1)
