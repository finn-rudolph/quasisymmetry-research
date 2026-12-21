"""Internal exact algebra checks for finite_time.md. Run from the repository root.

SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/check_finite.py
"""
import sys
import sympy as sp


def check(label, expr):
    if isinstance(expr, sp.MatrixBase):
        terms = list(expr)
    else:
        terms = [expr]
    for term in terms:
        if sp.cancel(sp.expand(term)) != 0:
            print("FAIL", label, sp.factor(term))
            sys.exit(3)
    print("PASS", label)


u, c, d, e, f, h, q, m = sp.symbols("u c d e f h q m")
I = sp.I


def dt(a):
    return I * u * a.diff(u)


def bracket(U, V):
    return dt(U).dot(V) - U.dot(dt(V))


X = sp.Matrix([
    (c+d) * (u+1/u) / 2,
    (c-d) * (u-1/u) / (2*I),
    e * (u**2+1/u**2) / 2 + f * (u**2-1/u**2) / (2*I)
])
T = dt(X)
A = sp.Matrix([-X[1], X[0], 0])
# Write c'/c=h/2+m and d'/d=h/2-m BEFORE imposing r0'=0.
Y = ((h/2+m)*c*X.diff(c) + (h/2-m)*d*X.diff(d)
     + h*e*X.diff(e) + h*f*X.diff(f))
R = c*c*(h/2+m) + d*d*(h/2-m)
check("angular momentum", T.dot(A)-(c*c-d*d))
check("surface force", bracket(T, A))
check("normal force including derivative of mean squared radius",
      bracket(T, Y) + 2*R + 4*h*(e*e+f*f))
check("transverse curl coefficient is time independent", dt(bracket(A, Y)))
check("volume, constant term and oscillating part",
      Y.dot(T.cross(A)) + 2*c*d*h*f + R*T[2])
check("acceleration", dt(T) + sp.diag(1,1,4)*X)
V = Y-q*A
detG = T.dot(T)*V.dot(V)-T.dot(V)**2
polynomial = sp.Poly(sp.expand(u**6 * detG), u)
if polynomial.degree() != 12:
    print("FAIL degree", polynomial.degree())
    sys.exit(3)
check("upper Gram determinant coefficient",
      polynomial.nth(12)-c*d*(e-I*f)**2*(m-I*q)**2)
check("lower Gram determinant coefficient",
      polynomial.nth(0)-c*d*(e+I*f)**2*(m+I*q)**2)

# Derive the compatibility identity directly for a generic embedding.
s, a, t = sp.symbols("s a t")
X = sp.Matrix([sp.Function(name)(s, a, t) for name in "xyz"])
Y, T, A = [X.diff(v) for v in (s, t, a)]


def b(U, V):
    return U.diff(t).dot(V) - U.dot(V.diff(t))


check("differentiated force equations",
      b(T, Y).diff(a)-b(T, A).diff(s)-b(A, Y).diff(t))
check("surface angular derivative", T.dot(T).diff(a) - T.dot(A).diff(t) + b(T, A))
v = sp.Matrix([sp.Function(name)(t) for name in ("v1", "v2", "v3")])
r = sp.Symbol("r")
check("principal volume", (Y+r*q*v).dot(T.cross(A+r*v)).diff(r).subs(r, 0)
      - v.dot(T.cross(q*A-Y)))
check("principal transverse curl", b(A+r*v, Y+r*q*v).diff(r).subs(r, 0)
      + b(Y-q*A, v))

k, j = (sp.Function(name)(t) for name in ("k", "j"))
V = Y-q*A
y = k*T + j*V + h*A
check("Gram row T", b(T, y)-j*b(T, V)-h*b(T, A)
      + k.diff(t)*T.dot(T)+j.diff(t)*T.dot(V))
check("Gram row V", b(V, y)+k*b(T, V)-h*b(V, A)
      + k.diff(t)*V.dot(T)+j.diff(t)*V.dot(V))
print("All finite-time algebra checks passed.")
