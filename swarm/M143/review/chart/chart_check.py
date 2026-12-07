"""Brief writer's check (M139/X80): the statement's intrinsic definitions against the vacuum bundle chart.

Exact (sympy, general functions). Checks, for the chart (chi, F, G) of the R16 strategy Sec. 2.1 / X65's (9):
  inverse metric with first row (F, G, h(F,G)), det = w(F,G)^2, the two remaining entries A, C free (functions of
  chi, F, G), E solved from the determinant;
  B := grad chi has components (F, G, h); |B|^2 = F; B(F) = G; B(G) = h; g(u, B) = 1 for u = d/dchi; [u, B] = 0;
  div u = 0; div B = 0 <=> d_F(G/w) + d_G(h/w) = 0; W := mu(grad F, grad G, B) = w for mu = dchi^dF^dG / w;
  mu(B, u, .) = (h dF - G dG)/w (= d psi), closed iff div B = 0; Hessian of psi at the core (G = h = 0):
  (1/w) diag(h_F, -1) (needs h_G = 0 there, which closedness gives); torus metric in (chi, tau) with
  d_tau = G d_F + h d_G: lam dchi^2 + 2(1 - F lam) dchi dtau + F(F lam - 1) dtau^2, area density sqrt(F lam - 1).
Second chart (chi, tau, psi) on a shell: inverse metric [[F,1,0],[1,(lam+b^2)/(F lam-1),b],[0,b,F lam-1]],
  F = F(tau, psi), lam, b free: det 1, g_chichi = lam, all vacuum-witness identities, positivity <=> F > 0, F lam > 1.
Prints PASS per item; exit status 1 on any failure.
"""
import sys
import sympy as sp

ok = True
def check(name, expr):
    global ok
    e = sp.simplify(sp.together(sp.expand(expr)))
    res = (e == 0)
    ok &= res
    print(("PASS " if res else "FAIL ") + name + ("" if res else f"   residual: {e}"))

chi, F, G = sp.symbols('chi F G', real=True)
X = [chi, F, G]
h = sp.Function('h')(F, G)
w = sp.Function('w')(F, G)
A = sp.Function('A')(chi, F, G)
C = sp.Function('C')(chi, F, G)
E = (w**2 + F*C**2 - 2*G*C*h + A*h**2)/(F*A - G**2)
Gi = sp.Matrix([[F, G, h], [G, A, C], [h, C, E]])
check('det g^-1 = w^2', Gi.det() - w**2)
g = sp.simplify(Gi.inv())
lam = g[0, 0]
sqrtg = 1/w                       # orientation chosen with w > 0 locally; mu = sqrt(g) dchi^dF^dG
B = Gi[:, 0]                      # grad chi = g^-1 dchi
u = sp.Matrix([1, 0, 0])
dot = lambda a, b: sp.simplify((a.T*g*b)[0, 0])
check('|B|^2 = F', dot(B, B) - F)
check('g(u,B) = 1', dot(u, B) - 1)
vf = lambda V, f: sum(V[i]*sp.diff(f, X[i]) for i in range(3))
check('B(F) = G', vf(B, F) - G)
check('B(G) = h', vf(B, G) - h)
lie = sp.Matrix([vf(u, B[i]) - vf(B, u[i]) for i in range(3)])
check('[u,B] = 0 (component 0)', lie[0]); check('[u,B] = 0 (1)', lie[1]); check('[u,B] = 0 (2)', lie[2])
div = lambda V: sum(sp.diff(sqrtg*V[i], X[i]) for i in range(3))/sqrtg
check('div u = 0', div(u))
check('div B = w (d_F(G/w) + d_G(h/w))', div(B) - w*(sp.diff(G/w, F) + sp.diff(h/w, G)))
gradF = Gi[:, 1]; gradG = Gi[:, 2]
mu3 = lambda a, b, c: sqrtg*sp.Matrix.hstack(a, b, c).det()
check('W = mu(grad F, grad G, B) = w', mu3(gradF, gradG, B) - w)
e = [sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0]), sp.Matrix([0, 0, 1])]
alpha = [mu3(B, u, e[k]) for k in range(3)]     # mu(B, u, .) in the coframe dchi, dF, dG
check('mu(B,u,.)_chi = 0', alpha[0])
check('mu(B,u,.)_F = h/w', alpha[1] - h/w)
check('mu(B,u,.)_G = -G/w', alpha[2] + G/w)
check('d(mu(B,u,.)) = 0 <=> div B = 0', (sp.diff(alpha[2], F) - sp.diff(alpha[1], G)) + div(B)/w)
# Hessian of psi at the core point (F, G) = (1, 0) with h(1,0) = 0, h_G(1,0) = 0
hF, wv = sp.symbols('h_F w0')
psiF, psiG = h/w, -G/w
H = sp.Matrix([[sp.diff(psiF, F), sp.diff(psiF, G)], [sp.diff(psiG, F), sp.diff(psiG, G)]])
core = {sp.Derivative(h, F): hF, sp.Derivative(h, G): 0, h: 0}
H0 = H.subs(core).subs({w: wv}).subs({G: 0})
H0 = H0.applyfunc(lambda t: sp.simplify(t.subs({sp.Subs: 0})))
H0 = sp.Matrix(2, 2, lambda i, j: sp.simplify(H0[i, j]))
print('Hessian of psi at the core in (F,G):', H0.tolist())
check('Hess psi = diag(h_F, -1)/w0 at the core', (H0 - sp.diag(hF, -1)/wv).norm()**2)
# torus metric
tau_v = sp.Matrix([0, G, h])
check('g(d_chi,d_chi) = lam', dot(u, u) - lam)
check('g(d_chi,d_tau) = 1 - F lam', dot(u, tau_v) - (1 - F*lam))
check('g(d_tau,d_tau) = F(F lam - 1)', dot(tau_v, tau_v) - F*(F*lam - 1))
I2 = sp.Matrix([[dot(u, u), dot(u, tau_v)], [dot(u, tau_v), dot(tau_v, tau_v)]])
check('area density^2 = F lam - 1', I2.det() - (F*lam - 1))
check('u(|u|^2) = d_chi lam', vf(u, dot(u, u)) - sp.diff(lam, chi))

# ---- second chart (chi, tau, psi) on a shell
t, p = sp.symbols('tau psi', real=True)
Y = [chi, t, p]
Ff = sp.Function('F')(t, p)
L = sp.Function('lam')(chi, t, p)
b = sp.Function('b')(chi, t, p)
Gi2 = sp.Matrix([[Ff, 1, 0], [1, (L + b**2)/(Ff*L - 1), b], [0, b, Ff*L - 1]])
check('chart 2: det g^-1 = 1', Gi2.det() - 1)
g2 = sp.simplify(Gi2.inv())
check('chart 2: g_chichi = lam', g2[0, 0] - L)
B2 = Gi2[:, 0]
dot2 = lambda a, c: sp.simplify((a.T*g2*c)[0, 0])
vf2 = lambda V, f: sum(V[i]*sp.diff(f, Y[i]) for i in range(3))
check('chart 2: |B|^2 = F', dot2(B2, B2) - Ff)
check('chart 2: g(u,B) = 1', dot2(u, B2) - 1)
check('chart 2: div B = 0 (sqrt g = 1)', sum(sp.diff(B2[i], Y[i]) for i in range(3)))
check('chart 2: B(psi) = 0', vf2(B2, p))
check('chart 2: |grad psi|^2 = F lam - 1', Gi2[2, 2] - (Ff*L - 1))
a2 = [sp.Matrix.hstack(B2, u, e[k]).det() for k in range(3)]
check('chart 2: mu(B,u,.) = -dpsi (mu = dchi^dtau^dpsi)', (sp.Matrix(a2) - sp.Matrix([0, 0, -1])).norm()**2)
m2 = Gi2[:2, :2].det()
check('chart 2: 2x2 leading minor = (F b^2 + 1)/(F lam - 1)', m2 - (Ff*b**2 + 1)/(Ff*L - 1))
print('ALL PASS' if ok else 'SOME CHECK FAILED')
sys.exit(0 if ok else 1)
