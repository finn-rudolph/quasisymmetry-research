"""Referee check of X81 sectors.md 'Isodynamic symmetry sectors' on a screw pinch (K = d_z):
B = Bt(r) e_theta + Bz(r) e_z, p' from force balance; v = f(r) e_z + g(r) B. Own Cartesian strain:
check div v = 0 and that (sym Dv) B = 0 is exactly F g' + (p+F)' g + Bz f' = 0 (F = |B|^2)."""
import sympy as sp
x, y, z = sp.symbols('x y z', real=True)
r = sp.Function('r')  # placeholder not used
rho = sp.sqrt(x**2 + y**2)
s = sp.symbols('s', positive=True)
Bt, Bz, f, g = [sp.Function(n) for n in ('Bt', 'Bz', 'f', 'g')]
# use polynomial-free trick: functions of rho via composition with a dummy symbol
def F_(fun): return fun(rho)
eth = sp.Matrix([-y/rho, x/rho, 0]); ez = sp.Matrix([0, 0, 1])
B = F_(Bt)*eth + F_(Bz)*ez
v = F_(f)*ez + F_(g)*B
X = [x, y, z]
Dv = sp.Matrix(3, 3, lambda i, j: sp.diff(v[i], X[j]))
S = (Dv + Dv.T)/2
SB = S*B
div = Dv.trace()
# evaluate on the ray y = 0, x = s > 0 (axisymmetry: enough)
def on_ray(e):
    e = e.subs(y, 0).doit()
    e = e.subs(x, s)
    return sp.simplify(e)
vals = [on_ray(e) for e in list(SB) + [div]]
Fv = Bt(s)**2 + Bz(s)**2
pp = -(Bz(s)*sp.diff(Bz(s), s) + Bt(s)*sp.diff(s*Bt(s), s)/s)
lane = Fv*sp.diff(g(s), s) + (pp + sp.diff(Fv, s))*g(s) + Bz(s)*sp.diff(f(s), s)
print('SB_x / lane =', sp.simplify(vals[0]/lane), '  SB_y =', vals[1], '  SB_z =', vals[2], '  div =', vals[3])
