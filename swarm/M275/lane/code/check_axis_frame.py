"""Algebra of O6.3 (shape loop in the Frenet frame) and two examples.

Checks the algebraic steps only; the geometric premises (u = w t on the axis, h_u B = 0, div u = 0,
u.grad|B| = 0, grad|B| = B0 kappa n on the axis) are taken from the text.

Run:  ../pyenv/bin/python -u -W ignore check_axis_frame.py
"""
import sympy as sp

ok_all = True
def report(name, expr):
    global ok_all
    if isinstance(expr, (list, tuple, sp.Matrix)):
        val = all(sp.simplify(e) == 0 for e in expr)
    else:
        val = sp.simplify(expr) == 0
    ok_all = ok_all and bool(val)
    print(f"{name}: {bool(val)}", flush=True)

l = sp.symbols('l', real=True)
w, B0, D0, j = sp.symbols('w B0 D0 j', positive=True)
kap = sp.Function('kappa', positive=True)(l)
tau = sp.Function('tau', real=True)(l)
Th = sp.Function('Theta', real=True)(l)
a = tau + kap**2*sp.diff(Th, l)          # a - tau = kappa^2 Theta'

# Frenet components (t, n, b); derivative of a vector field along the curve
def Dl(c):
    ct, cn, cb = c
    return sp.Matrix([sp.diff(ct, l) - kap*cn,
                      sp.diff(cn, l) + kap*ct - tau*cb,
                      sp.diff(cb, l) + tau*cn])

A = w*sp.Matrix([[0, -kap, 0],
                 [kap, -sp.diff(kap, l)/kap, -tau],
                 [0, a, sp.diff(kap, l)/kap]])
t = sp.Matrix([1, 0, 0]); n = sp.Matrix([0, 1, 0]); b = sp.Matrix([0, 0, 1])

print("O6.3(1): the matrix A")
report(" A t = w d(t)/dl", A*t - w*Dl(t))
report(" (A + A^T) t = 0", (A + A.T)*t)
report(" trace A = 0", A.trace())
report(" kappa A^T n + w d(kappa n)/dl = 0", kap*A.T*n + w*Dl(kap*n))
h = A + A.T
report(" h = w [[0,0,0],[0,-2k'/k,a-tau],[0,a-tau,2k'/k]]",
       h - w*sp.Matrix([[0, 0, 0], [0, -2*sp.diff(kap, l)/kap, a - tau], [0, a - tau, 2*sp.diff(kap, l)/kap]]))

print("O6.3(2): the linearised flow is a shear in (xi, eta)")
vt, xi, eta0 = sp.symbols('v_t xi eta_0', real=True)
V = sp.Matrix([vt, xi/kap, kap*(eta0 + Th*xi)])
report(" w dV/dl = A V", w*Dl(V) - A*V)

print("O6.3(3): the shape loop")
z = Th + sp.I/kap**2
form = ((eta0 + sp.re(z)*xi)**2 + (sp.im(z)*xi)**2)/sp.im(z)
report(" v_n^2 + v_b^2 = |eta0 + z xi|^2 / Im z", V[1]**2 + V[2]**2 - form)
speed2 = (sp.diff(Th, l)**2 + sp.diff(1/kap**2, l)**2)*kap**4
report(" hyperbolic speed^2 = (a-tau)^2 + 4 k'^2/k^2", speed2 - ((a - tau)**2 + 4*sp.diff(kap, l)**2/kap**2))
hn = h[1:, 1:]
report(" |h|^2 = 2 w^2 speed^2", (hn[0, 0]**2 + 2*hn[0, 1]**2 + hn[1, 1]**2) - 2*w**2*speed2)

print("O6.3(4): invariant quadratic form and the Riccati equation")
al0, be0, ga0 = sp.symbols('alpha_0 beta_0 gamma_0', real=True)
vn, vb = sp.symbols('v_n v_b', real=True)
X = kap*vn; Y = vb/kap - Th*kap*vn
Hq = sp.expand(al0*X**2 + 2*be0*X*Y + ga0*Y**2)
Hnn = Hq.coeff(vn, 2); Hbb = Hq.coeff(vb, 2); Hnb = sp.Rational(1, 2)*Hq.coeff(vn, 1).coeff(vb, 1)
report(" H_nn", Hnn - kap**2*(al0 - 2*be0*Th + ga0*Th**2))
report(" H_bb", Hbb - ga0/kap**2)
Hm = sp.Matrix([[Hnn, Hnb], [Hnb, Hbb]])
# H evaluated on the transported vector is constant
report(" H(V(l)) is constant along the flow",
       sp.diff(Hq.subs({vn: V[1], vb: V[2]}, simultaneous=True), l))
E = sp.Matrix([[0, 1], [-1, 0]])            # x -> x cross t on the normal plane, basis (n, b)
rot = lambda M: M[1, 0] - M[0, 1]
report(" rot(E H) = -trace H", rot(E*Hm) + Hm.trace())
report(" rot(A_perp) = w (a + tau)", rot(A[1:, 1:]) - w*(a + tau))
# first formula  w(a+tau) = w j/B0 - D0 tr H / B0  solved for Theta'
Thp = sp.symbols('Thp')
eq = (w*(a + tau) - (w*j/B0 - D0*Hm.trace()/B0)).subs(sp.diff(Th, l), Thp)
sol = sp.solve(eq, Thp)[0]
claimed = -D0/(w*B0)*(ga0*Th**2 - 2*be0*Th + al0 + ga0/kap**4) + (j/B0 - 2*tau)/kap**2
report(" Riccati equation for Theta", sol - claimed)

print("Examples")
x, y, zc = sp.symbols('x y z', real=True)
om, v, R0 = sp.symbols('omega v R_0', positive=True)
def grad(u):  # A_ij = d_j u_i
    return sp.Matrix(3, 3, lambda i, k: sp.diff(u[i], (x, y, zc)[k]))
# screw motion along a helix through (R0, 0, 0)
u = sp.Matrix([-om*y, om*x, v])
Ag = grad(u).subs({x: R0, y: 0, zc: 0})
wh = sp.sqrt(om**2*R0**2 + v**2)
th = sp.Matrix([0, om*R0, v])/wh; nh = sp.Matrix([-1, 0, 0]); bh = th.cross(nh)
torsion_helix = (v/om)/(R0**2 + (v/om)**2)
report(" helix: a = b.A n / w = torsion", (bh.T*Ag*nh)[0]/wh - torsion_helix)
report(" helix: n.A b = -w tau", (nh.T*Ag*bh)[0] + wh*torsion_helix)
report(" helix: t.A n = -w kappa", (th.T*Ag*nh)[0] + wh*(om**2*R0/wh**2))
# non-Killing symmetry of the data of B = e_phi/R:  u = R e_phi + f(R) e_z,  f(R0) = 0
f = sp.Function('f')
R = sp.sqrt(x**2 + y**2)
u = sp.Matrix([-y, x, f(R)])
Ag = grad(u).subs({y: 0, zc: 0}).doit().subs(x, R0)
Ag = Ag.subs(sp.Abs(R0), R0)
fp = sp.symbols('fp')
# f'(R0) appears as a Subs object; replace every such object by the symbol fp
Ag = Ag.replace(lambda e: isinstance(e, sp.Subs), lambda e: fp).subs(sp.Derivative(f(R0), R0), fp)
tc = sp.Matrix([0, 1, 0]); nc = sp.Matrix([-1, 0, 0]); bc = sp.Matrix([0, 0, 1])
print("  grad u on the circle:", Ag.tolist())
report(" circle with f: b.A n = -f'(R0)  (a = -f'/R0, w = R0)", (bc.T*Ag*nc)[0] + fp)
report(" circle with f: n.A n = 0, n.A b = 0", [(nc.T*Ag*nc)[0], (nc.T*Ag*bc)[0]])
report(" circle with f: t.A n = -w kappa = -1, n.A t = 1", [(tc.T*Ag*nc)[0] + 1, (nc.T*Ag*tc)[0] - 1])
report(" circle with f: h(n,b) = -f'(R0)", ((Ag + Ag.T)[:, :]*bc).dot(nc) + fp)

print("ALL CHECKS PASSED:", ok_all)
