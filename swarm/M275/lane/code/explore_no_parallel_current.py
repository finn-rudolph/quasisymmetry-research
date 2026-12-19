"""Exploration for O9.8 (equilibria without parallel current): perturbation theory about B0 = w(x,y) e_z.

Background: B0 = w e_z, p0 = -w^2/2 is an equilibrium with J0.B0 = 0 for every w(x,y).
Here w = e^x + e^y (so Laplace(w) = w, and |grad w|^2 is not a function of w: no symmetry in the plane).
First order (hand derivation):  k = sqrt(3),
    B1 = ( k w w_x sin kz,  k w w_y sin kz,  (w^2 + |grad w|^2) cos kz ),   p1 = -w |grad w|^2 cos kz.
The script
 (A) checks that (B0 + eps B1, p0 + eps p1) satisfies div B = 0, curl B x B = grad p, curl B . B = 0 to first order;
 (B) sets up the second-order equations with B2 = (bx sin 2kz, by sin 2kz, g0 + gc cos 2kz), p2 = q0 + qc cos 2kz
     and reports whether they are solvable:
       (B0) z-average: curl_2 of the averaged force <(J1 x B1)_perp> must vanish;
       (B2) harmonic 2k: transport equation for Pi = qc + w gc from J.B = 0, then the remaining equation.
Run:  ../pyenv/bin/python -u -W ignore explore_no_parallel_current.py
"""
import sympy as sp
x, y, z, eps = sp.symbols('x y z epsilon', real=True)
X, Y, s, d = sp.symbols('X Y s d', positive=True)
k = sp.sqrt(3)

def toXY(e):   # rewrite exp(x), exp(y) as X, Y
    return sp.expand(sp.simplify(e).rewrite(sp.exp)).subs({sp.exp(x): X, sp.exp(y): Y})

w = sp.exp(x) + sp.exp(y)
tau = sp.diff(w, x)**2 + sp.diff(w, y)**2
V = lambda a, b, c: sp.Matrix([a, b, c])
def curl(F): return V(sp.diff(F[2], y) - sp.diff(F[1], z), sp.diff(F[0], z) - sp.diff(F[2], x), sp.diff(F[1], x) - sp.diff(F[0], y))
def div(F): return sp.diff(F[0], x) + sp.diff(F[1], y) + sp.diff(F[2], z)
def grad(f): return V(sp.diff(f, x), sp.diff(f, y), sp.diff(f, z))
dot = lambda a, b: (a.T*b)[0]

B0 = V(0, 0, w); p0 = -w**2/2
B1 = V(k*w*sp.diff(w, x)*sp.sin(k*z), k*w*sp.diff(w, y)*sp.sin(k*z), (w**2 + tau)*sp.cos(k*z)); p1 = -w*tau*sp.cos(k*z)
J0, J1 = curl(B0), curl(B1)
zero = lambda e: sp.simplify(sp.expand(e)) == 0
print("(A) order 0: force balance", all(zero(c) for c in (J0.cross(B0) - grad(p0))), " J0.B0 = 0", zero(dot(J0, B0)))
print("(A) order 1: div B1 = 0", zero(div(B1)))
print("(A) order 1: J1 x B0 + J0 x B1 = grad p1", all(zero(c) for c in (J1.cross(B0) + J0.cross(B1) - grad(p1))))
print("(A) order 1: J1.B0 + J0.B1 = 0", zero(dot(J1, B0) + dot(J0, B1)))

# ---- second order
m = 2*k
S = (J1.cross(B1)).applyfunc(sp.expand); Q = sp.expand(dot(J1, B1))
def harm(e, kind):   # Fourier coefficient in z over one period of cos(kz): kinds '0', 'c', 's' for 1, cos(2kz), sin(2kz)
    L = 2*sp.pi/k
    if kind == '0': return sp.simplify(sp.integrate(e, (z, 0, L))/L)
    f = sp.cos(m*z) if kind == 'c' else sp.sin(m*z)
    return sp.simplify(2*sp.integrate(sp.expand(e*f), (z, 0, L))/L)
S0 = [harm(S[i], '0') for i in range(3)]
Sc = [harm(S[i], 'c') for i in range(3)]
Ss = [harm(S[i], 's') for i in range(3)]
Qs = harm(Q, 's'); Q0 = harm(Q, '0'); Qc = harm(Q, 'c')
print("\n(B) harmonics of the sources present:")
print("    S_perp: 0-part", [toXY(e) for e in S0[:2]])
print("    S_perp: cos-part", [toXY(e) for e in Sc[:2]], " sin-part zero:", all(zero(e) for e in Ss[:2]))
print("    S_z: sin-part", toXY(Ss[2]), " 0- and cos-part zero:", zero(S0[2]) and zero(Sc[2]))
print("    Q = J1.B1: sin-part", toXY(Qs), " 0- and cos-part zero:", zero(Q0) and zero(Qc))

# (B0) averaged force must be a gradient in (x,y)
c0 = sp.simplify(sp.diff(S0[1], x) - sp.diff(S0[0], y))
print("\n(B0) curl_2 <(J1 x B1)_perp> =", toXY(c0), " -> solvable:", zero(c0))

# (B2) harmonic 2k.  beta = (grad Pi - Sc_perp)/(w m),  qc = -(grad w . beta + Ss_z)/m,  gc = div beta / m,
#      transport:  w curl_2 beta + w_y beta_x - w_x beta_y + Qs = 0,   closure:  Pi = qc + w gc.
Pi = sp.Function('Pi')(x, y)
beta = [(sp.diff(Pi, x) - Sc[0])/(w*m), (sp.diff(Pi, y) - Sc[1])/(w*m)]
transport = sp.simplify(w*(sp.diff(beta[1], x) - sp.diff(beta[0], y)) + sp.diff(w, y)*beta[0] - sp.diff(w, x)*beta[1] + Qs)
# transport is linear in grad Pi:  a (w_y Pi_x - w_x Pi_y) + T = 0
T = sp.simplify(transport.subs({sp.diff(Pi, x): 0, sp.diff(Pi, y): 0}).doit())
print("\n(B2) transport equation:  (2/(m w)) (w_y Pi_x - w_x Pi_y) + T = 0  with T =", sp.factor(toXY(T)))
# in X, Y: w_y Pi_x - w_x Pi_y = X Y (Pi_X - Pi_Y) = 2 X Y dPi/dd  (s = X + Y, d = X - Y)
rhs = sp.factor((-(m*(X + Y))/(2*X*Y)*toXY(T)/2).subs({X: (s + d)/2, Y: (s - d)/2}))   # = dPi/dd at fixed s
print("     dPi/dd (fixed s) =", rhs)
Pi_part = sp.integrate(sp.apart(rhs, d), d)
print("     particular solution Pi_part(s,d) =", sp.simplify(Pi_part))
F = sp.Function('F')(s)
Pi_sd = Pi_part + F
# back to x, y to evaluate the closure equation
back = {s: sp.exp(x) + sp.exp(y), d: sp.exp(x) - sp.exp(y)}
Fx = sp.Function('F')
Pi_xy = Pi_part.subs(back) + Fx(w)
beta = [(sp.diff(Pi_xy, x) - Sc[0])/(w*m), (sp.diff(Pi_xy, y) - Sc[1])/(w*m)]
qc = -(sp.diff(w, x)*beta[0] + sp.diff(w, y)*beta[1] + Ss[2])/m
gc = (sp.diff(beta[0], x) + sp.diff(beta[1], y))/m
closure = sp.simplify((Pi_xy - qc - w*gc).doit())
u_ = sp.Symbol('u_', positive=True)
closure_XY = sp.simplify(closure.rewrite(sp.exp).subs({sp.exp(x): X, sp.exp(y): Y}))
closure_sd = sp.simplify(closure_XY.subs({X: (s + d)/2, Y: (s - d)/2}))
print("\n(B2) closure equation residual in (s,d), with unknown F(s):")
print("    ", sp.collect(sp.expand(closure_sd), [F, sp.Derivative(F, s), sp.Derivative(F, (s, 2))]))
