"""Exact check (sympy over Q) of the identity behind the surface-free test, for an arbitrary polynomial field B:
    F = |B|^2, G = B.grad F, H = B.grad G, K = B.grad H,  T(a,b,c) = det(grad a, grad b, grad c)
    T(F,G,K) = B.grad T(F,G,H) + (div B) T(F,G,H)          (from L_B(dF^dG^dH) = dF^dG^dK)
So for div B = 0 the 'next determinant' is the B-derivative of the first one and adds nothing.
Also checks: T(F,H,K) = B.grad T(F,G,K) + (div B) T(F,G,K) - T(F,G,B.grad K)."""
import random, sympy as sp
x, y, z = X = sp.symbols('x y z')
random.seed(1)
def rpoly(d):
    return sum(sp.Rational(random.randint(-3, 3), random.randint(1, 3)) * x**i * y**j * z**k
               for i in range(d + 1) for j in range(d + 1 - i) for k in range(d + 1 - i - j))
grad = lambda f: [sp.diff(f, v) for v in X]
dot = lambda a, b: sp.expand(sum(p * q for p, q in zip(a, b)))
def T(a, b, c):
    return sp.expand(sp.Matrix([grad(a), grad(b), grad(c)]).det())
for label, B in [("general (div B != 0)", [rpoly(1) + x*y, rpoly(1) + z**2, rpoly(1) + x*z]),
                 ("div-free", None)]:
    if B is None:                        # divergence-free: B = curl A
        A = [rpoly(2), rpoly(2), rpoly(2)]
        B = [sp.diff(A[2], y) - sp.diff(A[1], z), sp.diff(A[0], z) - sp.diff(A[2], x), sp.diff(A[1], x) - sp.diff(A[0], y)]
    divB = sp.expand(sum(sp.diff(b, v) for b, v in zip(B, X)))
    Bd = lambda f: dot(B, grad(f))
    F = dot(B, B); G = Bd(F); H = Bd(G); K = Bd(H); K2 = Bd(K)
    THf, TKf = T(F, G, H), T(F, G, K)
    r1 = sp.expand(TKf - Bd(THf) - divB * THf)
    r2 = sp.expand(T(F, H, K) - Bd(TKf) - divB * TKf + T(F, G, K2))
    print(label, ": div B =", "0" if divB == 0 else "nonzero", "| identity 1 residual:", r1, "| identity 2 residual:", r2,
          "| T(F,G,H) nonzero:", THf != 0)
