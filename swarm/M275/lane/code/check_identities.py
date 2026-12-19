"""Symbolic checks of the local identities used in result.md.

Run:  ../pyenv/bin/python check_identities.py [T8] [T4] [TS0] [TS]      (no argument: all four fields)
Every line printed must end in True.  TS (symbolic c, F_0, square root) is slow; TS0 is its rational case.

Test fields
  T8 : item 8 of the brief (force balance, quasisymmetry field u = -curl B, u NOT Killing)
  T4 : B = e_phi/R (vacuum), u = f(R) e_z (quasisymmetry field with u.B = 0, NOT Killing)
  TS0: Solov'ev axisymmetric equilibrium s = (q-1)^2 + q z^2, F = 3, p = -10 s, u = rotation (Killing)
  TS : Solov'ev-type axisymmetric equilibrium with pressure, current and shear, u = rotation (Killing)
Conventions: B x u = grad psi, C = u.B, h = grad u + grad u^T, E = h u, P = p + |B|^2/2.
"""
import sys
import sympy as sp
from vc import *
SEL = sys.argv[1:]

def report(name, expr):
    ok = zero(expr)
    print(f"{name:72s} {ok}")
    return ok

def common_checks(tag, B, u, p, psi, Cfun, dC, dp, killing=False):
    """B,u vector fields; p pressure; psi with B x u = grad psi; Cfun = u.B; dC = dC/dpsi, dp = dp/dpsi."""
    allok = True
    J = curl(B)
    b2 = (B.T*B)[0]
    P = p + b2/2
    h = deform(u)
    E = h*u
    w = curl(u)
    u2 = (u.T*u)[0]
    A = jac(u)
    R = lambda n, e: report(f"[{tag}] {n}", e)
    allok &= R("div B = 0", div(B))
    allok &= R("force balance J x B = grad p", J.cross(B) - grad(p))
    allok &= R("div u = 0", div(u))
    allok &= R("[u,B] = 0", bracket(u, B))
    allok &= R("h B = 0  (L_u B^flat = 0)", h*B)
    allok &= R("u.grad|B|^2 = 0", (u.T*grad(b2))[0])
    allok &= R("B x u = grad psi", B.cross(u) - grad(psi))
    allok &= R("u.B = C", (u.T*B)[0] - Cfun)
    allok &= R("J = -C'(psi) B - p'(psi) u", J + dC*B + dp*u)
    allok &= R("[u,J] = 0", bracket(u, J))
    allok &= R("u x J = grad C  (i.e. dC = -i_u i_J Omega)", u.cross(J) - grad(Cfun))
    allok &= R("|u|^2 |B|^2 = C^2 + |grad psi|^2", u2*b2 - Cfun**2 - (grad(psi).T*grad(psi))[0])
    # Newtonian picture
    allok &= R("(B.grad)B = grad P", adv(B, B) - grad(P))
    allok &= R("Jacobi: (B.grad)^2 u = Hess(P) u", adv(B, adv(B, u)) - hess(P)*u)
    allok &= R("u.grad P = 0", (u.T*grad(P))[0])
    # Noether for the six Killing fields
    xv = sp.Matrix([x, y, z])
    for i in range(3):
        e = sp.Matrix([0, 0, 0]); e[i] = 1
        for xi, nm in ((e, f"e{i+1}"), (e.cross(xv), f"e{i+1} x X")):
            allok &= R(f"Noether: B.grad(B.xi) = xi.grad P, xi={nm}",
                       (B.T*grad((B.T*xi)[0]))[0] - (xi.T*grad(P))[0])
    # defect field
    allok &= R("E = (u.grad)u + grad|u|^2/2", E - adv(u, u) - grad(u2)/2)
    allok &= R("E = w x u + grad|u|^2", E - w.cross(u) - grad(u2))
    allok &= R("E.B = 0", (E.T*B)[0])
    allok &= R("E.u = u.grad|u|^2", (E.T*u)[0] - (u.T*grad(u2))[0])
    allok &= R("curl E = [u, curl u]", curl(E) - bracket(u, w))
    hh = sum(h[i, j]**2 for i in range(3) for j in range(3))
    allok &= R("div E = |h|^2/2 + u.Lap(u)", div(E) - hh/2 - (u.T*veclap(u))[0])
    allok &= R("|h|^2/2 - |curl u|^2 = 2 div E - Lap|u|^2", hh/2 - (w.T*w)[0] - 2*div(E) + lap(u2))
    allok &= R("h J = -p' E", h*J + dp*E)
    allok &= R("curl(h J) = [u, curl J]", curl(h*J) - bracket(u, curl(J)))
    allok &= R("curl(p' E) = [u, Lap B]", curl(dp*E) - bracket(u, veclap(B)))
    # invariants
    for f1, n1 in ((psi, 'psi'), (b2, '|B|^2')):
        for f2, n2 in ((psi, 'psi'), (b2, '|B|^2')):
            allok &= R(f"h(grad {n1}, grad {n2}) = -u(grad {n1}.grad {n2})",
                       (grad(f1).T*h*grad(f2))[0] + (u.T*grad((grad(f1).T*grad(f2))[0]))[0])
    allok &= R("[L_u, Lap] f = -div(h grad f), f = x^2 y + z^3",
               (u.T*grad(lap(x**2*y+z**3)))[0] - lap((u.T*grad(x**2*y+z**3))[0]) + div(h*grad(x**2*y+z**3)))
    # generalised Grad-Shafranov
    allok &= R("GGS: Lap psi + B.curl u + C C' + p'|u|^2 = 0", lap(psi) + (B.T*w)[0] + Cfun*dC + dp*u2)
    if killing:
        allok &= R("h = 0 (u Killing)", h)
    else:
        print(f"[{tag}] h != 0 (u is not Killing):".ljust(72), not zero(h))
    return allok

ok = True
# ---------------------------------------------------------------- T8: item 8 of the brief
A_, al, k, ell = sp.symbols('A alpha k ell', real=True, nonzero=True)
r = sp.sqrt(x**2 + y**2)
phi = sp.atan2(y, x)
L = phi + k*sp.log(r) + ell
ephi = sp.Matrix([-y/r, x/r, 0]); er = sp.Matrix([x/r, y/r, 0]); ez = sp.Matrix([0, 0, 1])
B = A_*ephi + A_*al*r*L*ez
p = A_**2*(al*z - sp.log(r) - sp.Rational(1, 2)*al**2*r**2*L**2)
u = -curl(B)
if not SEL or "T8" in SEL:
    ok &= common_checks("T8", B, u, p, p, A_**2*al*k, 0, 1, killing=False)

# ---------------------------------------------------------------- T4: B = e_phi/R, u = f(R) e_z
# concrete profile f(R) = R^3 + 2R
fr = r**3 + 2*r
B = ephi/r; u = fr*ez
psi4 = r**3/3 + 2*r
if not SEL or "T4" in SEL:
    ok &= common_checks("T4", B, u, sp.Integer(0), psi4, sp.Integer(0), 0, 0, killing=False)

# ---------------------------------------------------------------- TS0: Solov'ev equilibrium, F = 3 (rational)
q = x**2 + y**2
s0 = (q - 1)**2 + q*z**2                    # Delta^* s0 = 10 R^2
gphi = sp.Matrix([-y/q, x/q, 0])
if not SEL or "TS0" in SEL:
    B0 = grad(s0).cross(gphi) + 3*gphi
    ok &= common_checks("TS0", B0, sp.Matrix([-y, x, 0]), -10*s0, -s0, sp.Integer(3), 0, 10, killing=True)

# ---------------------------------------------------------------- TS: Solov'ev-type axisymmetric equilibrium
c, F0 = sp.symbols('c F_0', positive=True)
q = x**2 + y**2
s = (q - 1)**2 + q*z**2 + c*z**2/2          # poloidal flux function (Delta^* s = 10 R^2 + c)
gphi = sp.Matrix([-y/q, x/q, 0])            # grad(phi)
Fs = sp.sqrt(F0**2 - 2*c*s)                 # F(s),  F F' = -c
B = grad(s).cross(gphi) + Fs*gphi
u = sp.Matrix([-y, x, 0])                   # rotation about the z axis
p = -10*s
# B x u = grad psi_u : here psi_u = -s  (checked below), so d/dpsi = -d/ds
psiu = -s
C = Fs
dC = -sp.diff(Fs, s) if False else -(-c/Fs)   # dC/dpsi = -dC/ds = c/F
dp = 10                                       # dp/dpsi = -dp/ds = 10
if not SEL or "TS" in SEL:
    ok &= common_checks("TS", B, u, p, psiu, C, dC, dp, killing=True)

print("\nALL IDENTITY CHECKS PASSED:", ok)
