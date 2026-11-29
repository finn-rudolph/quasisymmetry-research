"""Referee's exact check of M119's s0 = 0 family (GEOMETRY.md, 'An exact family on the excluded plane').

For rational nu with q = sqrt(1 + nu^2) rational, builds chi of GEOMETRY.md in Cartesian coordinates, takes its
Taylor polynomial of degree L at 0 exactly (sympy, series in a scaling variable), checks harmonicity and
sigma-oddness of each homogeneous part, extracts the x-Cauchy data a_kj (coefficient of x^p y^j z^(n-j)), checks that
the higher x-powers follow from them, and writes them as JSON for direct_engine.py --values.
usage: python sfamily.py nu_num nu_den q_num q_den g L out.json
"""
import json, sys
import sympy as sp
nu = sp.Rational(int(sys.argv[1]), int(sys.argv[2])); q = sp.Rational(int(sys.argv[3]), int(sys.argv[4]))
assert q**2 == 1 + nu**2
g = sp.Rational(sys.argv[5]); L = int(sys.argv[6]); out = sys.argv[7]
h = g / 2 - nu
x, y, z, t = sp.symbols('x y z t')
R = 1 / q**2
a = sp.Matrix([0, nu, -1]) / q
e1 = sp.Matrix([-1, 0, 0])
e2 = a.cross(e1)
assert e2 == sp.Matrix([0, 1, nu]) / q
d = sp.Matrix([x, y, z]) - sp.Matrix([R, 0, 0])
Z = d.dot(a); X1 = d.dot(e1); X2 = d.dot(e2)
# Theta = atan(X2/X1) near 0 (X1 = R > 0 there); log(rho/R) = log(X1^2 + X2^2)/2 - log R
Theta = sp.atan(X2 / X1)
logr = sp.log((X1**2 + X2**2) / R**2) / 2
chi = (nu / q) * Z + Theta / q**3 - (g / (2 * q**3)) * logr * (Z - nu * Theta / q**2)
ser = sp.series(chi.subs({x: t * x, y: t * y, z: t * z}, simultaneous=True), t, 0, L + 1).removeO()
ser = sp.expand(ser)
parts = {k: sp.expand(ser.coeff(t, k)) for k in range(L + 1)}
assert parts[0] == 0
lap = lambda f: sp.diff(f, x, 2) + sp.diff(f, y, 2) + sp.diff(f, z, 2)
vals = {}
for k in range(1, L + 1):
    f = parts[k]
    assert sp.expand(lap(f)) == 0, ('not harmonic', k)
    assert sp.expand(f.subs({y: -y, z: -z}, simultaneous=True) + f) == 0, ('not sigma-odd', k)
    P = sp.Poly(f, x, y, z)
    p_ = 1 - k % 2; n = k - p_
    for j in range(n + 1):
        vals[f'a{k}k{j}'] = str(P.coeff_monomial(x**p_ * y**j * z**(n - j)))
print('h0 =', h, ' degree-1 part:', parts[1], ' degree-2 part:', parts[2])
json.dump(vals, open(out, 'w'), indent=0)
print('wrote', out, len(vals), 'Cauchy coordinates')
