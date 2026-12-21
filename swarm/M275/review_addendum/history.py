"""Checks for the M275 referee addendum (selections.md, part 4, and the return-map corollary).

For three explicit fields with a field line through the base point, at that point:
  (a) rank of the history covectors d(B^i b), i = 0..3, and of d(Y^i F), Y = B/F, F = b^2, restricted to the
      plane normal to B (the span identity of the addendum: both spans agree at an axis point);
  (b) the scalar W_nb + B0*tau with W_nb = n.(grad_b B): the addendum claims rank one on a curved arc iff it vanishes;
  (c) for the Solov'ev field, the sign of the Frenet transport formula
      B0 v_n' = W_nn v_n + (W_nb + B0 tau) v_b  by direct integration of dV/dt = (grad B) V along the axis.
Fields: the screw Killing field (-w y, w x, 1) at (r,0,0) (helix line, rank one expected);
        B = F e_phi / R at (1,0,0) (circle, rank one expected);
        Solov'ev B = grad psi x grad phi + F grad phi, psi = (R^2-1)^2 + R^2 z^2, at (1,0,0) (rank two expected).
Exact rational arithmetic where possible (sympy); the transport check is numerical (scipy, rtol 1e-11).
"""
import sympy as sp
import numpy as np
from scipy.integrate import solve_ivp

x, y, z = sp.symbols('x y z', real=True)
X = sp.Matrix([x, y, z])


def frenet_data(B, pt):
    """t, n, b, kappa, tau at pt for the field line of B (fields t = B/|B| etc. near pt)."""
    b = sp.sqrt(B.dot(B))
    t = B / b
    deriv = lambda V, W: (V.jacobian(X)) * W  # (W . grad) V
    kvec = deriv(t, t)
    sub = dict(zip((x, y, z), pt))
    kv = sp.simplify(kvec.subs(sub))
    kap = sp.sqrt(sp.simplify(kv.dot(kv)))
    n = kvec / sp.sqrt(kvec.dot(kvec))
    bb = t.cross(n)
    dbb = deriv(bb, t)
    tau = sp.nsimplify(sp.simplify((-(n.dot(dbb))).subs(sub)))
    return (sp.simplify(t.subs(sub)), sp.simplify(n.subs(sub)), sp.simplify(bb.subs(sub)), kap, tau, b)


def history_rank(B, pt, imax=3):
    sub = dict(zip((x, y, z), pt))
    b = sp.sqrt(B.dot(B))
    F = B.dot(B)
    Bop = lambda f: (sp.Matrix([f]).jacobian(X) * B)[0]
    Y = B / F
    Yop = lambda f: (sp.Matrix([f]).jacobian(X) * Y)[0]
    hb, hF = [b], [F]
    for _ in range(imax):
        hb.append(Bop(hb[-1]))
        hF.append(Yop(hF[-1]))
    grad = lambda f: sp.Matrix([f]).jacobian(X).subs(sub)
    Mb = sp.Matrix.vstack(*[sp.simplify(grad(f)) for f in hb])
    MF = sp.Matrix.vstack(*[sp.simplify(grad(f)) for f in hF])
    Bp = sp.simplify(B.subs(sub))
    # all covectors annihilate B at an axis point (b constant along the line)
    ann_b = sp.simplify(Mb * Bp)
    ann_F = sp.simplify(MF * Bp)
    # spans agree iff rank of stacked = rank of each
    rb, rF, rboth = Mb.rank(), MF.rank(), sp.Matrix.vstack(Mb, MF).rank()
    return rb, rF, rboth, list(ann_b), list(ann_F)


def W_nb_plus(B, pt):
    t, n, bb, kap, tau, b = frenet_data(B, pt)
    sub = dict(zip((x, y, z), pt))
    gradB = B.jacobian(X).subs(sub)
    B0 = sp.simplify(b.subs(sub))
    Wnb = sp.simplify((n.T * gradB * bb)[0])
    Wnn = sp.simplify((n.T * gradB * n)[0])
    return sp.simplify(Wnb + B0 * tau), dict(kappa=kap, tau=tau, B0=B0, Wnb=Wnb, Wnn=Wnn)


cases = []
w, r = sp.Rational(3, 2), sp.Rational(2, 3)
cases.append(("screw Killing field, helix", sp.Matrix([-w * y, w * x, 1]), (r, 0, 0)))
Fc = sp.Integer(3)
Rr2 = x**2 + y**2
cases.append(("B = F e_phi/R, circle", Fc * sp.Matrix([-y, x, 0]) / Rr2, (1, 0, 0)))
psi = (Rr2 - 1)**2 + Rr2 * z**2
gphi = sp.Matrix([-y, x, 0]) / Rr2
gpsi = sp.Matrix([psi]).jacobian(X).T
Bsol = gpsi.cross(gphi) + Fc * gphi
cases.append(("Solov'ev, psi=(R^2-1)^2+R^2 z^2, F=3", Bsol, (1, 0, 0)))
# force balance check for the Solov'ev field: curl B x B = grad p with p = -10 psi
Jsol = sp.Matrix([sp.diff(Bsol[2], y) - sp.diff(Bsol[1], z), sp.diff(Bsol[0], z) - sp.diff(Bsol[2], x),
                  sp.diff(Bsol[1], x) - sp.diff(Bsol[0], y)])
fb = sp.simplify(Jsol.cross(Bsol) - sp.Matrix([-10 * psi]).jacobian(X).T)
divB = sp.simplify(sum(sp.diff(Bsol[i], X[i]) for i in range(3)))
print("Solov'ev: div B =", divB, "; J x B - grad(-10 psi) =", list(fb))

for name, B, pt in cases:
    rb, rF, rboth, annb, annF = history_rank(B, pt)
    val, data = W_nb_plus(B, pt)
    print(f"{name}: rank d(B^i b) = {rb}, rank d(Y^i F) = {rF}, rank of both = {rboth}; "
          f"annihilate B: {all(a == 0 for a in annb)} {all(a == 0 for a in annF)}")
    print(f"   kappa={data['kappa']} tau={data['tau']} B0={data['B0']} W_nb={data['Wnb']} W_nn={data['Wnn']} "
          f"W_nb + B0 tau = {val}")

# (c) transport sign check on the Solov'ev axis (tau = 0): integrate dV/dt = gradB(gamma(t)) V along the axis circle
Bf = sp.lambdify((x, y, z), Bsol, 'numpy')
JB = sp.lambdify((x, y, z), Bsol.jacobian(X), 'numpy')


def rhs(t, u):
    p, V = u[:3], u[3:]
    return np.concatenate([np.array(Bf(*p), dtype=float).ravel(), np.array(JB(*p), dtype=float) @ V])


u0 = np.array([1.0, 0, 0, 0, 0, 1.0])  # V(0) = b-hat = e_z at (1,0,0)
T = 2 * np.pi / float(Fc)
sol = solve_ivp(rhs, (0, T), u0, rtol=1e-12, atol=1e-13, dense_output=True)
ts = np.linspace(0, T, 7)
errs = []
for t_ in ts:
    u = sol.sol(t_)
    p, V = u[:3], u[3:]
    R = np.hypot(p[0], p[1])
    nhat = -np.array([p[0], p[1], 0]) / R
    bhat = np.array([0, 0, 1.0])
    # predicted: B0 dv_n/dl = W_nn v_n + (W_nb + B0 tau) v_b with constant coefficients here; with l = B0 t:
    # dv_n/dt = W_nn v_n + W_nb v_b  (B0 tau = 0), dv_b/dt = W_bn v_n + W_bb v_b
    errs.append((t_, float(nhat @ V), float(bhat @ V)))
gradB0 = np.array(JB(1.0, 0, 0), dtype=float)
n0, b0 = np.array([-1.0, 0, 0]), np.array([0, 0, 1.0])
Wm = np.array([[n0 @ gradB0 @ n0, n0 @ gradB0 @ b0], [b0 @ gradB0 @ n0, b0 @ gradB0 @ b0]])
from scipy.linalg import expm
maxdev = 0.0
for t_, vn, vb in errs:
    pred = expm(Wm * t_) @ np.array([0, 1.0])
    maxdev = max(maxdev, abs(pred[0] - vn), abs(pred[1] - vb))
print("Solov'ev normal block W (Frenet n,b) =", Wm.round(12).tolist())
print(f"transport: max |(v_n,v_b) - exp(W t)(0,1)| over 7 times = {maxdev:.2e}  (rotating Frenet frame, tau=0)")
P = expm(Wm * T)
print(f"return matrix trace = {np.trace(P):.12f}, predicted 2 cos(4 T) = {2*np.cos(4*T):.12f}")
