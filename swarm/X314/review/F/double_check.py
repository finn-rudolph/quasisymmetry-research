"""Referee F: independent check of the identities in swarm/X314/double.md.

h(R,z) solves L_n h = h_RR + h_zz + h_R/R - p h/R^2 = 0, p = n^2, k = p-1.
All identities are reduced modulo the PDE (h_zz eliminated with all its derivatives).
"""
import sys
import sympy as sp

R, z = sp.symbols("R z", positive=True)
n = sp.symbols("n", positive=True)
a = sp.symbols("a")
p = n**2
k = p - 1
h = sp.Function("h")(R, z)
HZZ = -h.diff(R, 2) - h.diff(R)/R + p*h/R**2


def red(expr):
    for _ in range(12):
        rep = {}
        for d in expr.atoms(sp.Derivative):
            if d.expr != h:
                continue
            cnt = dict(d.variable_count)
            jz, iR = cnt.get(z, 0), cnt.get(R, 0)
            if jz >= 2:
                new = HZZ
                for _ in range(jz - 2):
                    new = new.diff(z)
                for _ in range(iR):
                    new = new.diff(R)
                rep[d] = new
        if not rep:
            return expr
        expr = expr.xreplace(rep)
    raise RuntimeError("reduction did not terminate")


def zero(expr, label):
    val = sp.simplify(sp.together(sp.expand(red(expr))))
    if val != 0:
        print("FAIL", label, val)
        sys.exit(3)
    print("ok  ", label)


def lap(f):
    return f.diff(R, 2) + f.diff(z, 2)


def L(f, m):
    return lap(f) + f.diff(R)/R - m**2*f/R**2


def div(X):
    return X[0].diff(R) + X[1].diff(z)


grad = lambda f: (f.diff(R), f.diff(z))
dot = lambda X, Y: X[0]*Y[0] + X[1]*Y[1]

W = R*h.diff(R) + p*h
u = R*h
H = R**2*(h.diff(R)**2 + h.diff(z)**2)
j = R*h.diff(R)
detu = u.diff(R, 2)*u.diff(z, 2) - u.diff(R, z)**2

zero(lap(u) - W/R, "Delta u = W/R")
zero(L(H + p*h**2, 2*n) + 4*detu, "L_2n(H+p h^2) = -4 det Hess u")
# boundary identity on W = 0: substitute h_R = -p h/R pointwise, all other jets free
P2 = lambda f: R*f.diff(R) + 4*p*f
diff_b = P2(H + p*h**2) - 2*(p + 1)*H - 2*R**2*dot(grad(h), grad(W))
diff_b = red(diff_b)
hR = sp.Symbol("hR")
diff_b = diff_b.subs(h.diff(R), hR)  # only first-order R derivative replaced (higher ones are distinct atoms)
val = sp.simplify(diff_b.subs(hR, -p*h/R))
print("ok  " if val == 0 else "FAIL", "P_2(H+p h^2) = 2(p+1)H + 2R^2 grad h . grad W on W=0", "" if val == 0 else val)
if val != 0:
    sys.exit(3)
zero(lap(W) - (W.diff(R)/R + ((p - 2)*W - 2*k*j)/R**2), "Delta W formula")
zero(u.diff(R) - (W - k*h), "u_R = W - k h")
X = (W*(2*k*h.diff(R) - W.diff(R) + W/R), W*(2*k*h.diff(z) - W.diff(z)))
zero(detu - (div(X) - k*(k*dot(grad(h), grad(h)) + p*h*W/R**2)), "det Hess u divergence form")
# weighted identity (2): R^a det + R^(a-2)[...] = div(Y), Y = R^a W X/W... vanishing on W=0
Xv = (2*k*h.diff(R) - W.diff(R) + W/R, 2*k*h.diff(z) - W.diff(z))
Y = (R**a*W*Xv[0] + a/2*R**(a - 1)*W**2, R**a*W*Xv[1])
form = k**2*(R*h.diff(z))**2 + k**2*j**2 + k*(2*a - 1)*j*W + (k + a*(a + 1)/2)*W**2
zero(R**a*detu + R**(a - 2)*form - div(Y), "weighted integral identity (2), flux vanishes with W")
# a = 1+2n identity
a1 = 1 + 2*n
lhs = div((R**a1*W*(W.diff(R) - W/R), R**a1*W*W.diff(z)))
rhs = R**a1*((W.diff(R) + n*W/R)**2 + W.diff(z)**2) - 2*R**(a1 - 2)*W*(k*j + (n + 1)*W)
zero(lhs - rhs, "a=1+2n divergence identity")
# decomposition of the form at a = 1+2n
fa = form.subs(a, a1)
dec = k**2*(R*h.diff(z))**2 + (k*j + (n + 1)*W)**2 + (2*n - 1)*W*(k*j + (n + 1)*W)
zero(fa - dec, "form(a=1+2n) = squares + (2n-1) W(kj+(n+1)W)")
# positivity at a = 0 for n >= 2: matrix in (j, W)
kk = sp.symbols("kk", positive=True)
M = sp.Matrix([[kk**2, -kk/2], [-kk/2, kk]])
print("det of a=0 form in (j,W):", sp.factor(M.det()), "(positive for k>=3)")
# L_2n(R^2n) = 0 and self-adjoint form
zero(L(R**(2*n), 2*n), "L_2n R^2n = 0")
q = sp.Function("q")(R, z)
zero(R*L(q, 2*n) - (div((R*q.diff(R), R*q.diff(z))) - 4*p*q/R), "R L_2n q = div(R grad q) - 4p q/R")
print("All double.md identities verified.")
