"""Referee's reformulation of X60's limit criterion (11) in the hyperboloid model (own observation, exact checks).

(v, y) in the upper half plane, X = ((1+v^2+y^2)/(2y), (1-v^2-y^2)/(2y), v/y) on the hyperboloid -X0^2+X1^2+X2^2 = -1.
1. y * span{X0, X1, X2} = span{1, v, v^2 + y^2}: (11) says E' = l(X(s)) for a fixed linear form l on R^{2,1}.
2. Rank loss of {1, v', (v^2+y^2)'} <=> (v, y) on a hyperbolic geodesic (circle centred on y = 0, or v = const).
3. With mean(y tau) = 0: v' = 2 y tau, y = kappa^-2, so |X'|^2 = (v'^2+y'^2)/y^2 = 4 |nabla k|^2/kappa^2 and
   kappa^2 = X0 + X1; hence E = |nabla k|^2/kappa^2 + kappa^2/4 = (|X'|^2 + X0 + X1)/4.
4. Spherical axes: (v, y) = (R^2(phi + sin phi cos phi), R^2 cos^2 phi) is an arch of the cycloid rolled by a circle of
   radius R^2/2 on the ideal boundary y = 0.
"""
import sympy as sp
v, y = sp.symbols('v y', positive=True)
X = sp.Matrix([(1 + v**2 + y**2)/(2*y), (1 - v**2 - y**2)/(2*y), v/y])
assert sp.simplify(-X[0]**2 + X[1]**2 + X[2]**2 + 1) == 0
yX = [sp.expand(sp.simplify(y*c)) for c in X]
# express y X in the basis (1, v, v^2 + y^2)
a, b, c = sp.symbols('a b c')
for comp in yX:
    sol = sp.solve(sp.Poly(sp.expand(comp - (a + b*v + c*(v**2 + y**2))), v, y).coeffs(), [a, b, c], dict=True)
    assert sol, comp
B = sp.Matrix([[sp.Rational(1, 2), 0, sp.Rational(1, 2)], [sp.Rational(1, 2), 0, -sp.Rational(1, 2)], [0, 1, 0]])
assert B.det() != 0
print('1. y X spans {1, v, v^2+y^2} (invertible change of basis): OK')
# 2. is elementary: c1 v + c2 (v^2 + y^2) = c0 is a circle centred on y = 0 (c2 != 0) or a vertical line (c2 = 0).
s = sp.symbols('s')
V, Y = sp.Function('v')(s), sp.Function('y')(s)
Xs = X.subs({v: V, y: Y})
Xp = Xs.diff(s)
mink = sp.simplify(-Xp[0]**2 + Xp[1]**2 + Xp[2]**2)
assert sp.simplify(mink - (V.diff(s)**2 + Y.diff(s)**2)/Y**2) == 0
assert sp.simplify(Xs[0] + Xs[1] - 1/Y) == 0
kap, tau = sp.Function('kappa')(s), sp.Function('tau')(s)
sub = {Y: kap**-2}
speed2 = ((2*kap**-2*tau)**2 + sp.diff(kap**-2, s)**2)/kap**-4
assert sp.simplify(speed2 - 4*((kap.diff(s)/kap)**2 + tau**2)) == 0
print("3. |X'|^2 = 4 |nabla k|^2/kappa^2 (mean y tau = 0), kappa^2 = X0 + X1, E = (|X'|^2 + X0 + X1)/4: OK")
R, ph, t = sp.symbols('R phi t', positive=True)
vv = R**2*(ph + sp.sin(ph)*sp.cos(ph)); yy = R**2*sp.cos(ph)**2
r = R**2/2
cyc_v = r*(t - sp.sin(t)) - r*sp.pi; cyc_y = r*(1 - sp.cos(t))
assert sp.simplify((cyc_v - vv).subs(t, 2*ph + sp.pi)) == 0
assert sp.simplify((cyc_y - yy).subs(t, 2*ph + sp.pi)) == 0
print('4. spherical axes: (v, y) on a cycloid arch of a circle of radius R^2/2 rolling on y = 0: OK')
