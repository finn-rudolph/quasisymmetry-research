"""Exact checks for the high-current support jet and the pressure defects.

Keep the departure W from the tuned pitch but perturb Z by f.  Quantities
linear in W have the factor c exp(i(n phi+k y)) suppressed.  The calculation
constructs the force residual directly, then checks the combinations that
occur when reducing the three pressure derivatives.
"""
import sys

import sympy as sp


r, n, k, m, mp, mpp, f, fp, fpp, eps = sp.symbols(
    "rho n k m mprime msecond f fprime fsecond epsilon", real=True)
I, vec = sp.I, sp.Matrix
e1, e2, e3 = sp.eye(3).columnspace()
rate = -2*mp/m+(2*(2*m-n)-m**3)/(m*r)
total = 0


def zero(q, tag):
    global total
    for e in list(q) if isinstance(q, sp.MatrixBase) else [q]:
        result = sp.cancel(e)
        if result != 0:
            print("FAIL", tag, sp.factor(result), flush=True)
            sys.exit(1)
        total += 1


def radial(q, mode=True):
    return (sp.diff(q, r)+mp*sp.diff(q, m)+mpp*sp.diff(q, mp)+fp*sp.diff(q, f)
            +fpp*sp.diff(q, fp)+(rate*q if mode else 0))


def grad(v, mode=True):
    phi = e3.cross(v)+(I*n*v if mode else sp.zeros(3, 1))
    axial = I*k*v if mode else sp.zeros(3, 1)
    return vec.hstack(v.applyfunc(lambda q: radial(q, mode)), phi/r, axial)


def gs(q):
    return vec([radial(q), I*n*q/r, I*k*q])


def clean(v):
    return v.applyfunc(sp.cancel)


# Current-carrying background with arbitrary change f of the axial field.
Z0 = (m-n)/(k*r**2)
Z = Z0+f
B, K = vec([0, 1/r, Z]), r*e2
M, C = grad(B, False), -e1/r**3
Q = 2*grad(C, False)*B
F = B.dot(B)
W = vec([I*m**2/(k*r), -(2*m-n)/(k*r), 1])
DW = grad(W)
V = clean(DW*B-M*W)
U = clean(W-K*B.dot(W))
u = U.dot(C)
R = clean(grad(V)*B+M*V+gs(u))
RU = clean(grad(U)*B-M*U-V+u*K)
strain = clean((DW+DW.T)*B)
disp = k**2*r**2+(2*m-n)**2-m**4
mu = m+k*r**2*f
zero(M*B-C, "background acceleration")
zero(Q+2*e2/r**5, "magnetic derivative of C")
zero(strain-f*(DW+DW.T)*e3, "strain variation")
zero(DW.trace()-I*disp/(k*r**2), "divergence along the tuned root")
zero(grad(V).trace()-I*mu*DW.trace()/r**2, "V solenoidal along the tuned root")
zero(B.dot(U), "U algebraic pairing")
zero(B.dot(V)+U[0]*radial(F, False)/2-strain.dot(B)/2, "V pairing residual")
zero(RU+strain.dot(B)*K/2, "U transport residual")
zero(grad(U).trace()-K.dot(V)-DW.trace()+strain.dot(K), "U divergence residual")
zero(B.dot(gs(u))-C.dot(V), "Du identity")
zero(R-vec([-(mu**2-m**2)*W[0]-2*I*(mu-m)*W[1],
            -(mu**2-m**2)*W[1]+2*I*(mu-m)*W[0],
            -(mu**2-m**2)*W[2]])/r**4, "force residual, all f prime terms cancel")
print("ok  pairings, divergence, first pressure derivative and transport defects", flush=True)

# Only the second jet of m is needed to differentiate the force residual twice.
zero(R.diff(mp), "no mprime in force defect")
zero(R.diff(fp), "no fprime in force defect")
base = {r: 1, f: 0, fp: 0, fpp: eps}
zero(R.subs(base), "vanishing force")
zero(grad(R).subs(base), "vanishing first derivative of force")
A = clean(R.applyfunc(lambda q: radial(radial(q))).subs(base))
zero(A[0]+2*I*eps*(m**3-2*m+n), "nonzero radial derivative of pressure trace")
print("radial derivative of (4):", sp.factor(A[0]), flush=True)

# At the cylinder the Hessian of each force component is A_i e1 tensor e1.
# Form every term explicitly using cylindrical derivatives before evaluating.
gR = clean(grad(R))
de = clean(gs(gR.trace()).subs(base))
dTR = clean(gs((M*gR).trace()).subs(base))
ddCR = clean(grad(gs(C.dot(R))).subs(base))
M0 = M.subs(base)
C0, Q0 = C.subs(base), Q.subs(base)
zero(de-A[0]*e1, "gradient of divergence defect")
zero(dTR-(M0*A)[0]*e1, "gradient of trace defect")
zero(ddCR-C0.dot(A)*e1*e1.T, "scalar Hessian correction")
zero(ddCR.trace()-C0.dot(de), "pressure (6) correction")
zero(Q0.dot(A-de)+2*C0.dot(dTR)-6*(M0*ddCR).trace(), "pressure (7) correction")
print("ok  both pressure cancellations with nonzero differentiated trace", flush=True)

# The analytic axisymmetric extension uses the following signs.
x, y = sp.symbols("x y", positive=True)
psi = sp.Function("Psi")(x, y)
B = vec([sp.diff(psi, y)/x, 1/x, -sp.diff(psi, x)/x])
M = vec.hstack(B.diff(x), e3.cross(B)/x, B.diff(y))
J = vec([M[2, 1]-M[1, 2], M[0, 2]-M[2, 0], M[1, 0]-M[0, 1]])
lp = sp.diff(psi, x, 2)+sp.diff(psi, y, 2)-sp.diff(psi, x)/x
dpsi = vec([sp.diff(psi, x), 0, sp.diff(psi, y)])
zero(M.trace(), "axisymmetric divergence")
zero(J-e2*lp/x, "axisymmetric curl")
zero(J.cross(B)+lp*dpsi/x**2, "Grad-Shafranov sign")
zero(B.cross(x*e2)-dpsi, "primitive sign")
zero(J.dot(B)-lp/x**2, "averaged current numerator")
print("ok  analytic shell equation and current")
print("PASS", total, "symbolic component checks")
