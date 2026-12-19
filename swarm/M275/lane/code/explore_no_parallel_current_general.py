"""O9.8 exploration, general background of the family  B0 = w(x,y) e_z,  Laplace(w) = w  (w otherwise arbitrary).

First order (k = sqrt 3):  B1 = (k w w_x sin kz, k w w_y sin kz, (w^2 + |grad w|^2) cos kz),  p1 = -w |grad w|^2 cos kz.
Checks, with w a symbolic function and w_yy eliminated by the equation Laplace(w) = w:
 (1) the first-order equations (div, force balance, J.B) hold;
 (2) the z-average of the second-order force (J1 x B1)_perp has
         curl_2 <(J1 x B1)_perp> = -(3/2) w {w, |grad w|^2},    {f,g} = f_x g_y - f_y g_x,
     so the second-order equations are solvable only if |grad w|^2 is a function of w.
Run:  ../pyenv/bin/python -u -W ignore explore_no_parallel_current_general.py     (every line must end in True)
"""
import sympy as sp
x, y, z = sp.symbols('x y z', real=True)
wf = sp.Function('w')(x, y)
k = sp.sqrt(3)
V = lambda a, b, c: sp.Matrix([a, b, c])
def curl(F): return V(sp.diff(F[2], y) - sp.diff(F[1], z), sp.diff(F[0], z) - sp.diff(F[2], x), sp.diff(F[1], x) - sp.diff(F[0], y))
def div(F): return sp.diff(F[0], x) + sp.diff(F[1], y) + sp.diff(F[2], z)
def grad(f): return V(sp.diff(f, x), sp.diff(f, y), sp.diff(f, z))
dot = lambda a, b: (a.T*b)[0]

def reduce(e):
    """eliminate y-derivatives of order >= 2 of w with w_yy = w - w_xx (and its derivatives), repeatedly"""
    e = sp.expand(e)
    for _ in range(6):
        reps = {}
        for dv in e.atoms(sp.Derivative):
            if dv.expr != wf: continue
            cnt = dict(dv.variable_count)
            ny, nx = cnt.get(y, 0), cnt.get(x, 0)
            if ny >= 2:
                base = wf - sp.diff(wf, x, 2)
                vs = [x]*nx + [y]*(ny - 2)
                reps[dv] = sp.diff(base, *vs) if vs else base
        if not reps: break
        e = sp.expand(e.subs(reps).doit())
    return e
zero = lambda e: sp.simplify(reduce(e)) == 0

tau = sp.diff(wf, x)**2 + sp.diff(wf, y)**2
B0 = V(0, 0, wf); p0 = -wf**2/2
B1 = V(k*wf*sp.diff(wf, x)*sp.sin(k*z), k*wf*sp.diff(wf, y)*sp.sin(k*z), (wf**2 + tau)*sp.cos(k*z)); p1 = -wf*tau*sp.cos(k*z)
J0, J1 = curl(B0), curl(B1)
ok = True
def rep(name, val):
    global ok
    ok &= bool(val); print(f"{name:86s} {bool(val)}")
rep("(1) div B1 = 0  [uses Laplace(w) = w]", zero(div(B1)))
rep("(1) J1 x B0 + J0 x B1 = grad p1", all(zero(c) for c in (J1.cross(B0) + J0.cross(B1) - grad(p1))))
rep("(1) J1.B0 + J0.B1 = 0", zero(dot(J1, B0) + dot(J0, B1)))
S = J1.cross(B1)
L = 2*sp.pi/k
S0 = [sp.integrate(sp.expand(S[i]), (z, 0, L))/L for i in range(2)]
c0 = sp.diff(S0[1], x) - sp.diff(S0[0], y)
pb = sp.diff(wf, x)*sp.diff(tau, y) - sp.diff(wf, y)*sp.diff(tau, x)
rep("(2) curl_2 <(J1 x B1)_perp> = -(3/2) w {w, |grad w|^2}", zero(c0 + sp.Rational(3, 2)*wf*pb))
print("\nALL CHECKS PASSED:", ok)
