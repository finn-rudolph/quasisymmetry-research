"""O9.9, general case: every unidirectional background B0 = mu e_z that admits a separated first-order mode.

By O9.9(1) (case |grad mu|^2 not a function of mu) such a background is  mu = m(w)  with
     Laplace(w) = k^2 E(w)/m(w)^2,     E'(w) = m(w)^2,
for a function E, and the mode is  Pi = E(w):
     B1 = ( (m/k) w_x sin kz, (m/k) w_y sin kz, (m' tau/k^2 + E/m) cos kz ),   p1 = -(m m' tau/k^2) cos kz,   tau = |grad w|^2.
Jet calculus: symbols for w_x, w_y, w_xx, w_xy, w_xxx, w_xxy (y-derivatives of order >= 2 are eliminated with the
equation), for m and its derivatives at w, and for g = E/m (so g' = m - g m'/m).  k > 0 symbolic.
Checks:
 (1) first-order equations: div B1 = 0, J1 x B0 + J0 x B1 = grad p1, J1.B0 + J0.B1 = 0;
 (2) curl_2 < (J1 x B1)_perp >_z  =  Lambda * {w, tau},  and prints Lambda.
Run:  ../pyenv/bin/python -u -W ignore explore_no_parallel_current_allE.py
"""
import sympy as sp
z = sp.Symbol('z', real=True); k = sp.Symbol('k', positive=True)
w0, wx, wy, wxx, wxy, wxxx, wxxy, wxxxx, wxxxy = sp.symbols('w w_x w_y w_xx w_xy w_xxx w_xxy w_xxxx w_xxxy', real=True)
m0, m1, m2, m3, m4 = sp.symbols('m m1 m2 m3 m4', positive=True)
g0 = sp.Symbol('g', real=True)

G = k**2*g0/m0                      # Laplace(w) = k^2 E/m^2 = k^2 g/m
# total derivatives on jet variables; w_yy and higher y-derivatives are expressed through the equation
def Dgen(e, d):   # d = 'x' or 'y'
    wd = wx if d == 'x' else wy
    res = 0
    # functions of w
    for sym, der in ((m0, m1), (m1, m2), (m2, m3), (m3, m4), (g0, m0 - g0*m1/m0), (w0, 1)):
        res += sp.diff(e, sym)*der*wd
    table_x = {wx: wxx, wy: wxy, wxx: wxxx, wxy: wxxy, wxxx: wxxxx, wxxy: wxxxy}
    if d == 'x':
        for sym, der in table_x.items(): res += sp.diff(e, sym)*der
    else:
        wyy = G - wxx
        wxyy = Dgen(G, 'x') - wxxx           # D_x(w_yy)
        wxxyy = Dgen(Dgen(G, 'x'), 'x') - wxxxx
        table_y = {wx: wxy, wy: wyy, wxx: wxxy, wxy: wxyy, wxxx: wxxxy, wxxy: wxxyy}
        for sym, der in table_y.items(): res += sp.diff(e, sym)*der
    return res
Dx = lambda e: Dgen(e, 'x'); Dy = lambda e: Dgen(e, 'y'); Dz = lambda e: sp.diff(e, z)
V = lambda a, b, c: sp.Matrix([a, b, c])
curl = lambda F: V(Dy(F[2]) - Dz(F[1]), Dz(F[0]) - Dx(F[2]), Dx(F[1]) - Dy(F[0]))
div = lambda F: Dx(F[0]) + Dy(F[1]) + Dz(F[2])
grad = lambda f: V(Dx(f), Dy(f), Dz(f))
dot = lambda a, b: (a.T*b)[0]
zero = lambda e: sp.simplify(sp.expand(e)) == 0

tau = wx**2 + wy**2
B0 = V(0, 0, m0); p0 = -m0**2/2
B1 = V(m0/k*wx*sp.sin(k*z), m0/k*wy*sp.sin(k*z), (m1*tau/k**2 + g0)*sp.cos(k*z)); p1 = -(m0*m1*tau/k**2)*sp.cos(k*z)
J0, J1 = curl(B0), curl(B1)
ok = True
def rep(name, val):
    global ok
    ok &= bool(val); print(f"{name:86s} {bool(val)}")
rep("(0) background: J0 x B0 = grad p0, J0.B0 = 0", all(zero(c) for c in (J0.cross(B0) - grad(p0))) and zero(dot(J0, B0)))
rep("(1) div B1 = 0", zero(div(B1)))
rep("(1) J1 x B0 + J0 x B1 = grad p1", all(zero(c) for c in (J1.cross(B0) + J0.cross(B1) - grad(p1))))
rep("(1) J1.B0 + J0.B1 = 0", zero(dot(J1, B0) + dot(J0, B1)))
S = J1.cross(B1)
Lz = 2*sp.pi/k
S0 = [sp.simplify(sp.integrate(sp.expand(S[i]), (z, 0, Lz))/Lz) for i in range(2)]
c0 = sp.simplify(Dx(S0[1]) - Dy(S0[0]))
pb = sp.expand(wx*Dy(tau) - wy*Dx(tau))
Lam = sp.simplify(c0/pb)
free = Lam.free_symbols
rep("(2) curl_2 <(J1 x B1)_perp> = Lambda {w, tau} with Lambda a function of w alone", free <= {m0, m1, m2, m3, g0, k, w0})
print("    Lambda =", sp.factor(Lam))
print("    Lambda for E = w^3, k^2 = 3 (m = sqrt(3) w, g = w^2/sqrt(3)):",
      sp.simplify(Lam.subs({m1: sp.sqrt(3), m2: 0, m3: 0}).subs({m0: sp.sqrt(3)*w0, g0: w0**2/sp.sqrt(3), k: sp.sqrt(3)})))
print("\nALL CHECKS PASSED:", ok)
