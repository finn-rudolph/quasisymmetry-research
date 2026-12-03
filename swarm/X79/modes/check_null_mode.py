"""Frobenius obstructions for an invariant meridional null-polarized strain mode."""

import sympy as s


p, q, h = s.symbols("p q h")
A = -5 * p / 4 + p**2 * (p - q)
B = A.xreplace({p: q, q: p})
U = A.diff(p) * h + A.diff(q) * B + (h - A) / 2
V = U.xreplace({p: q, q: p})


def X(f):
    return s.expand(A * f.diff(p) + h * f.diff(q) + U * f.diff(h))


def Y(f):
    return s.expand(h * f.diff(p) + B * f.diff(q) + V * f.diff(h))


C = s.expand(X(V) - Y(U) - (V - U) / 2)
equations = [C]
origin = {p: 0, q: 0}
gcd = s.Integer(0)
for order in range(5):
    vals = list(dict.fromkeys(s.factor(f.subs(origin)) for f in equations))
    print(order, vals)
    for f in vals:
        gcd = s.gcd(gcd, f)
    if s.factor(gcd) == h:
        break
    equations = [v(f) for f in equations for v in (X, Y)]
print("gcd", s.factor(gcd))
