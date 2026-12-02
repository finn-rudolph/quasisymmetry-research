#!/usr/bin/env python3
"""Second referee of M132 (level-5 check of P*): unit test of the tube formulas used by frenet_engine.py.

Frenet tube coordinates (s, y1, y2) around a circular helix with curvature kap and torsion tau:
    X(s, y1, y2) = c(s) + y1 N(s) + y2 B(s),  T' = kap N,  N' = -kap T + tau B,  B' = -tau N.
The engine uses, with h = 1 - kap*y1 and D = d/ds + tau*(y2 d/dy1 - y1 d/dy2):
    grad f . grad k = Df Dk / h^2 + f_y1 k_y1 + f_y2 k_y2
    h * Lap f       = D(Df / h) + d/dy1(h f_y1) + d/dy2(h f_y2)
    det(grad f1, grad f2, grad f3) = det of the frame components (Df/h, f_y1, f_y2), frame (T, N, B) right-handed.
Here these are compared with the formulas computed from the pulled-back Euclidean metric of the explicit helix
(sympy, exact), for test functions that depend on s, y1, y2. Prints PASS/FAIL per identity.
"""
import sympy as sp

s, y1, y2 = sp.symbols('s y1 y2', real=True)
R, P = sp.Rational(3, 2), sp.Rational(2, 5)          # helix radius and pitch/(2 pi)
c2 = R**2 + P**2
kap, tau = R / c2, P / c2
c = sp.sqrt(c2)
phi = s / c
curve = sp.Matrix([R * sp.cos(phi), R * sp.sin(phi), P * phi])
T = curve.diff(s)
N = T.diff(s) / kap
N = sp.simplify(N)
Bn = T.cross(N)
assert sp.simplify(T.dot(T) - 1) == 0 and sp.simplify(N.dot(N) - 1) == 0
assert sp.simplify(N.diff(s) - (-kap * T + tau * Bn)) == sp.zeros(3, 1)
assert sp.simplify(Bn.diff(s) + tau * N) == sp.zeros(3, 1)

X = curve + y1 * N + y2 * Bn
J = X.jacobian([s, y1, y2])
g = sp.simplify(J.T * J)
ginv = sp.simplify(g.inv())
sqrtg = sp.simplify(sp.sqrt(g.det()))
h = 1 - kap * y1
print('metric det:', sp.factor(g.det()), '  expected h^2 =', sp.expand(h**2))

coords = [s, y1, y2]


def grad_dot(f, k):
    return sum(ginv[i, j] * sp.diff(f, coords[i]) * sp.diff(k, coords[j]) for i in range(3) for j in range(3))


def lap(f):
    return sum(sp.diff(sqrtg * ginv[i, j] * sp.diff(f, coords[j]), coords[i]) for i in range(3) for j in range(3)) / sqrtg


def grad_vec(f):  # Euclidean gradient as a Cartesian vector
    comps = [sum(ginv[i, j] * sp.diff(f, coords[j]) for j in range(3)) for i in range(3)]
    return sum((comps[i] * J[:, i] for i in range(3)), sp.zeros(3, 1))


def Dop(f):
    return sp.diff(f, s) + tau * (y2 * sp.diff(f, y1) - y1 * sp.diff(f, y2))


def grad_dot_engine(f, k):
    return Dop(f) * Dop(k) / h**2 + sp.diff(f, y1) * sp.diff(k, y1) + sp.diff(f, y2) * sp.diff(k, y2)


def hlap_engine(f):
    return Dop(Dop(f) / h) + sp.diff(h * sp.diff(f, y1), y1) + sp.diff(h * sp.diff(f, y2), y2)


def frame(f):
    return [Dop(f) / h, sp.diff(f, y1), sp.diff(f, y2)]


f1 = s + sp.sin(s) * y1**2 + s**2 * y1 * y2 + y2**3 / 7
f2 = sp.cos(2 * s) * y1 + y2**2 * s + y1**2 * y2
f3 = y1 * y2 + s * y2 + sp.exp(s / 3) * y1**3

pt = {s: sp.Rational(3, 10), y1: sp.Rational(1, 7), y2: sp.Rational(-2, 9)}
ok = True


def report(name, expr):
    global ok
    v = sp.N(expr.subs(pt), 40)
    good = abs(v) < sp.Float('1e-30')
    ok &= bool(good)
    print(f'{name:45s} residual {sp.N(v, 5)}  {"PASS" if good else "FAIL"}')


report('grad f1 . grad f2', grad_dot(f1, f2) - grad_dot_engine(f1, f2))
report('grad f3 . grad f3', grad_dot(f3, f3) - grad_dot_engine(f3, f3))
report('h Lap f1', h * lap(f1) - hlap_engine(f1))
report('h Lap f2', h * lap(f2) - hlap_engine(f2))
gv = [grad_vec(f) for f in (f1, f2, f3)]
det_cart = sp.Matrix.hstack(*gv).det()
det_eng = sp.Matrix([frame(f1), frame(f2), frame(f3)]).det()
report('det(grad f1, grad f2, grad f3)', det_cart - det_eng)
# frame components equal the Cartesian gradient projected on (T, N, B)
for name, f in (('f1', f1), ('f3', f3)):
    gvec = grad_vec(f)
    comp = [gvec.dot(T), gvec.dot(N), gvec.dot(Bn)]
    for lab, a, b in zip('TNB', comp, frame(f)):
        report(f'frame component {lab} of grad {name}', a - b)
print('ALL PASS' if ok else 'SOME FAILED')
